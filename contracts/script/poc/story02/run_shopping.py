"""Story 02: a year of shopping with item records (driver for the actors).

Phases:
  setup  - deploy the contracts; register residents, the two shops and the maker; the shops open
           their tills (Himawari records items, the drugstore does not) (2027-01-01 JST)
  year   - Sato shops at Himawari every week and at the drugstore every month; fourteen other
           customers shop at Himawari once a month (2027)

Every action is a real transaction on a local anvil chain, logged to actions.jsonl. The maker's
analysis (maker.py) and the proof check (proof.py) read only the public chain.

Usage: python3 run_shopping.py <phase> <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story01"))
from chain import RPC, jst, keccak, rpc, ts_of  # noqa: E402
from catalog import OTHERS, SATO_BASKET, SATO_KOGANE_P, basket  # noqa: E402

CONTRACTS_DIR = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
ZERO = "0x0000000000000000000000000000000000000000"
CAP, CAP_PERIOD, SUSPENSION_WINDOW = 100_000, 30 * 24 * 3600, 14 * 24 * 3600
DRUGSTORE_BASKET = 3_000
OPENING = {"residentA": 1_500_000}  # simplified exchange into digital yen before the year
OTHER_OPENING = 200_000

ROLES = ["soumusho", "city", "bureau", "issuer", "himawari", "drugstore", "kogane", "residentA"] + [n for n, _, _ in OTHERS]


class Actors:
    def __init__(self, cfg_path):
        cfg = json.load(open(cfg_path))
        self.addr = {r: cfg["available_accounts"][i] for i, r in enumerate(ROLES)}
        self.key = {r: cfg["private_keys"][i] for i, r in enumerate(ROLES)}


class Runner:
    def __init__(self, out_dir, actors):
        self.out = out_dir
        self.a = actors
        self.log = open(os.path.join(out_dir, "actions.jsonl"), "a")

    def at(self, ts):
        rpc("evm_setNextBlockTimestamp", [ts])

    def send(self, ts, who, to, sig, *args, note=""):
        self.at(ts)
        cmd = ["cast", "send", "--json", "--rpc-url", RPC, "--private-key", self.a.key[who], to, sig, *map(str, args)]
        r = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
        if r["status"] != "0x1":
            raise RuntimeError(f"tx failed: {note}")
        entry = {"time": jst(ts), "actor": who, "call": sig, "args": [str(x) for x in args], "note": note, "tx": r["transactionHash"], "block": int(r["blockNumber"], 16), "gasUsed": int(r["gasUsed"], 16)}
        self.log.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return r

    def deploy(self, ts, path, *args):
        self.at(ts)
        cmd = ["forge", "create", "--json", "--broadcast", "--rpc-url", RPC, "--private-key", self.a.key["soumusho"], path]
        if args:
            cmd += ["--constructor-args", *map(str, args)]
        r = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True, cwd=CONTRACTS_DIR).stdout)
        self.log.write(json.dumps({"time": jst(ts), "actor": "soumusho", "call": "deploy", "args": [path, *map(str, args)], "tx": r["transactionHash"], "address": r["deployedTo"]}, ensure_ascii=False) + "\n")
        return r["deployedTo"]

    def call(self, to, sig, *args):
        cmd = ["cast", "call", "--rpc-url", RPC, to, sig, *map(str, args)]
        return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip()


def setup(run, a):
    t = ts_of(2027, 1, 1, 9)
    d = {}
    d["registry"] = run.deploy(t, "src/core/OfficialContractRegistry.sol:OfficialContractRegistry", a.addr["soumusho"], ZERO, ZERO, CAP, CAP_PERIOD, SUSPENSION_WINDOW)
    d["residentLink"] = run.deploy(t + 10, "src/core/ResidentLink.sol:ResidentLink", "Sample City", a.addr["city"], d["registry"])
    d["corporateRegistration"] = run.deploy(t + 20, "src/corporate/CorporateRegistration.sol:CorporateRegistration", "Legal Affairs Bureau", a.addr["bureau"], d["registry"])
    d["jpy"] = run.deploy(t + 30, "src/core/RegisteredJPY.sol:RegisteredJPY", a.addr["issuer"], ZERO, d["registry"])
    d["checkoutFactory"] = run.deploy(t + 40, "src/commerce/CheckoutContract.sol:CheckoutContractFactory", d["registry"], d["jpy"])
    d["noticeBoard"] = run.deploy(t + 50, "src/commerce/NoticeBoard.sol:NoticeBoard")

    reg = d["registry"]
    t += 100
    run.send(t, "soumusho", reg, "setRegistrar(address,bytes32)", d["residentLink"], keccak("Resident"), note="ResidentLink writes the Resident flag")
    run.send(t + 10, "soumusho", reg, "setRegistrar(address,bytes32)", d["corporateRegistration"], keccak("Corporation"), note="CorporateRegistration writes the Corporation flag")
    run.send(t + 20, "soumusho", reg, "setRegistrar(address,bytes32)", d["checkoutFactory"], keccak("FactoryDeployed"), note="The checkout factory registers the tills it deploys")

    t += 200
    residents = ["residentA"] + [n for n, _, _ in OTHERS]
    for i, who in enumerate(residents):
        run.send(t + i * 10, "city", d["residentLink"], "mint(address)", a.addr[who], note=f"Resident registration: {who}")
    t += 400
    rec = "mint(address,(string,string,string,uint256,string[],string[],bool))"
    corps = [("himawari", "Himawari Supermarket Co., Ltd.", "Retail"), ("drugstore", "Sample Drugstore Co., Ltd.", "Retail (drugs)"), ("kogane", "Kogane Foods Co., Ltd.", "Food manufacturing")]
    for i, (who, name, business) in enumerate(corps):
        run.send(t + i * 10, "bureau", d["corporateRegistration"], rec, a.addr[who], f'("{name}","Sample City","{business}",30000000,["Officer"],["Owner"],false)', note=f"Corporate registration: {who}")

    # The shops open their tills. Whether items are recorded is fixed at creation (user, 2026-12-20).
    t += 100
    run.send(t, "himawari", d["checkoutFactory"], "create(bool)", "true", note="Himawari opens a till that records item codes")
    run.send(t + 10, "drugstore", d["checkoutFactory"], "create(bool)", "false", note="The drugstore opens a till that does not record items")
    d["tillHimawari"] = run.call(d["checkoutFactory"], "checkoutOf(address)(address)", a.addr["himawari"])
    d["tillDrugstore"] = run.call(d["checkoutFactory"], "checkoutOf(address)(address)", a.addr["drugstore"])

    # Customers exchange money into digital yen (simplified as mints) and approve the tills once.
    t = ts_of(2027, 1, 1, 12)
    for i, who in enumerate(residents):
        run.send(t + i * 10, "issuer", d["jpy"], "mint(address,uint256)", a.addr[who], OPENING.get(who, OTHER_OPENING), note=f"mint: {who} exchanges money into digital yen")
    t += 400
    for i, who in enumerate(residents):
        run.send(t + i * 10, who, d["jpy"], "approve(address,uint256)", d["tillHimawari"], 10**12, note=f"{who} lets Himawari's till draw payments")
    run.send(t + 300, "residentA", d["jpy"], "approve(address,uint256)", d["tillDrugstore"], 10**12, note="Sato lets the drugstore's till draw payments")

    json.dump({"contracts": d, "actors": a.addr}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)
    return d


def schedule():
    """(ts, shop, customer, items or None, amount, note), sorted by time."""
    ev = []
    for m in range(1, 13):
        for k, day in enumerate((5, 12, 19, 26)):
            ev.append((ts_of(2027, m, day, 18), "himawari", "residentA", basket("residentA", f"{m}-{k}", SATO_KOGANE_P, SATO_BASKET), SATO_BASKET, f"Sato shopping {m}/{day}"))
        ev.append((ts_of(2027, m, 20, 19), "drugstore", "residentA", None, DRUGSTORE_BASKET, f"Sato at the drugstore {m}/20"))
        for i, (who, p, total) in enumerate(OTHERS):
            day = 2 + i * 2  # spread over the month
            ev.append((ts_of(2027, m, day, 17), "himawari", who, basket(who, str(m), p, total), total, f"{who} shopping {m}/{day}"))
    return sorted(ev, key=lambda e: e[0])


def year(run, a, d):
    till = {"himawari": d["tillHimawari"], "drugstore": d["tillDrugstore"]}
    bill_no = {"himawari": 0, "drugstore": 0}
    for ts, shop, who, items, amount, note in schedule():
        arg = "[" + ",".join(f"({j},{q},{p})" for j, q, p in items) + "]" if items else "[]"
        run.send(ts, shop, till[shop], "openBill(uint256,(uint64,uint32,uint128)[])", amount, arg, note=f"bill: {note}")
        bill_no[shop] += 1
        run.send(ts + 60, who, till[shop], "pay(uint256)", bill_no[shop], note=f"pay: {note}")


def main():
    phase, out, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    a = Actors(cfg)
    run = Runner(out, a)
    if phase == "setup":
        setup(run, a)
    elif phase == "year":
        d = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
        year(run, a, d)
    else:
        raise SystemExit(f"unknown phase {phase}")


if __name__ == "__main__":
    main()
