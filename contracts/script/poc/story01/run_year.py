"""Story 01: an ordinary employee's year on the chain (driver for the actors).

Phases:
  setup  - deploy the provisional contracts and register the actors (2027-01-01 JST)
  year   - run one year of ordinary life: salary, rent, shopping, one refund through the
           supermarket's refund contract (2027)
  pay    - Ms./Mr. A pays the assessed taxes after the year (2028-01)

Every action is a real transaction on a local anvil chain. The driver logs what each actor
did (actions.jsonl); the tax office never reads this file, only the public chain.

Usage: python3 run_year.py <phase> <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

from chain import RPC, jst, keccak, rpc, ts_of

CONTRACTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

# Story parameters (yen). Gross salary, no withholding (user decision, 2026-12-05).
# Social insurance (user decision, 2026-12-05; pension spec Issue 3(a)): the employer's former half
# of the premiums is part of pay, and A pays the whole premium monthly from A's own address.
_SI = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tax_rules.json")))["socialInsurance"]
BASE = _SI["standardMonthlyRemuneration"]
PENSION_PREMIUM = BASE * _SI["pensionPermyriad"] // 10000  # whole premium, paid by A
HEALTH_PREMIUM = BASE * _SI["healthPermyriad"] // 10000
EMPLOYER_HALF = PENSION_PREMIUM // 2 + HEALTH_PREMIUM // 2
SALARY = BASE + EMPLOYER_HALF  # gross pay including the employer's former half
RENT = 80_000
SHOPPING = 25_000
REFUND = 5_000
A_OPENING_CASH = 300_000  # A exchanges cash on hand for digital yen (via a bank or exchanger) before the year
X_REVENUE = 5_000_000  # the company's customer receipts, simplified as one mint
CAP = 100_000  # ADR 0031: registered -> unregistered cap per period
CAP_PERIOD = 30 * 24 * 3600
SUSPENSION_WINDOW = 14 * 24 * 3600

ROLES = ["soumusho", "city", "bureau", "issuer", "companyX", "residentA", "landlordB", "supermarketY", "ntaController", "cityTreasurer", "pensionController", "healthInsurer"]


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
    d["registry"] = run.deploy(t, "src/core/OfficialContractRegistry.sol:OfficialContractRegistry", a.addr["soumusho"], "0x0000000000000000000000000000000000000000", "0x0000000000000000000000000000000000000000", CAP, CAP_PERIOD, SUSPENSION_WINDOW)  # no Court/Diet in story 01
    d["residentLink"] = run.deploy(t + 10, "src/core/ResidentLink.sol:ResidentLink", "Sample City", a.addr["city"], d["registry"])
    d["corporateRegistration"] = run.deploy(t + 20, "src/corporate/CorporateRegistration.sol:CorporateRegistration", "Legal Affairs Bureau", a.addr["bureau"], d["registry"])
    d["jpy"] = run.deploy(t + 30, "src/core/RegisteredJPY.sol:RegisteredJPY", a.addr["issuer"], "0x0000000000000000000000000000000000000000", d["registry"])  # no migration in story 01
    d["treasuryIncomeTax"] = run.deploy(t + 40, "src/public/PublicTreasury.sol:PublicTreasury", d["registry"], d["jpy"], a.addr["ntaController"])
    d["treasuryResidentTax"] = run.deploy(t + 50, "src/public/PublicTreasury.sol:PublicTreasury", d["registry"], d["jpy"], a.addr["cityTreasurer"])
    d["treasuryPension"] = run.deploy(t + 60, "src/public/PublicTreasury.sol:PublicTreasury", d["registry"], d["jpy"], a.addr["pensionController"])
    d["treasuryHealthInsurance"] = run.deploy(t + 70, "src/public/PublicTreasury.sol:PublicTreasury", d["registry"], d["jpy"], a.addr["healthInsurer"])
    d["refundFactory"] = run.deploy(t + 80, "src/commerce/RefundContract.sol:RefundContractFactory", d["registry"], d["jpy"])

    reg = d["registry"]
    t += 100
    run.send(t, "soumusho", reg, "setRegistrar(address,bytes32)", d["residentLink"], keccak("Resident"), note="ResidentLink writes the Resident flag")
    run.send(t + 10, "soumusho", reg, "setRegistrar(address,bytes32)", d["corporateRegistration"], keccak("Corporation"), note="CorporateRegistration writes the Corporation flag")
    run.send(t + 20, "soumusho", reg, "setRegistrar(address,bytes32)", a.addr["soumusho"], keccak("PublicContract"), note="Soumusho registers public contracts")
    run.send(t + 30, "soumusho", reg, "register(address)", d["treasuryIncomeTax"], note="National income-tax treasury registered")
    run.send(t + 40, "soumusho", reg, "register(address)", d["treasuryResidentTax"], note="City resident-tax treasury registered")
    run.send(t + 50, "soumusho", reg, "register(address)", d["treasuryPension"], note="Employees' Pension treasury registered")
    run.send(t + 60, "soumusho", reg, "register(address)", d["treasuryHealthInsurance"], note="Health-insurance treasury registered")
    run.send(t + 70, "soumusho", reg, "setRegistrar(address,bytes32)", d["refundFactory"], keccak("FactoryDeployed"), note="The refund-contract factory registers the refund contracts it deploys")

    t += 200
    for i, who in enumerate(["residentA", "landlordB"]):
        run.send(t + i * 10, "city", d["residentLink"], "mint(address)", a.addr[who], note=f"Resident registration: {who}")
    rec = "mint(address,(string,string,string,uint256,string[],string[],bool))"
    run.send(t + 30, "bureau", d["corporateRegistration"], rec, a.addr["companyX"], '("X Co., Ltd.","Sample City","Software development",10000000,["Officer X1"],["Owner X1"],false)', note="Corporate registration: employer X")
    run.send(t + 40, "bureau", d["corporateRegistration"], rec, a.addr["supermarketY"], '("Y Supermarket Co., Ltd.","Sample City","Retail",30000000,["Officer Y1"],["Owner Y1"],false)', note="Corporate registration: supermarket Y")
    # Y opens its refund desk (story 01, user 2026-12-19) and lets it draw refunds from Y's address.
    run.send(t + 50, "supermarketY", d["refundFactory"], "create()", note="Supermarket Y creates its refund contract")
    d["refundY"] = run.call(d["refundFactory"], "refundContractOf(address)(address)", a.addr["supermarketY"])
    run.send(t + 60, "supermarketY", d["jpy"], "approve(address,uint256)", d["refundY"], 10**12, note="Y lets its refund contract draw accepted refunds")

    json.dump({"contracts": d, "actors": a.addr}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)
    return d


def schedule():
    """One ordinary year (2027, JST). Returns (ts, actor, to_role, amount, note) sorted by time."""
    ev = [(ts_of(2027, 1, 4, 10), "issuer", "residentA", A_OPENING_CASH, "mint: A exchanges cash on hand"),
          (ts_of(2027, 1, 4, 11), "issuer", "companyX", X_REVENUE, "mint: X's customer receipts (simplified)")]
    for m in range(1, 13):
        for day in (5, 12, 19, 26):
            ev.append((ts_of(2027, m, day, 18), "residentA", "supermarketY", SHOPPING, f"shopping {m}/{day}"))
        ev.append((ts_of(2027, m, 25, 10), "companyX", "residentA", SALARY, f"salary for {m}月"))
        ev.append((ts_of(2027, m, 25, 12), "residentA", "treasuryPension", PENSION_PREMIUM, f"pension premium for {m}月"))
        ev.append((ts_of(2027, m, 25, 12, 5), "residentA", "treasuryHealthInsurance", HEALTH_PREMIUM, f"health-insurance premium for {m}月"))
        ev.append((ts_of(2027, m, 27, 9), "residentA", "landlordB", RENT, f"rent for {m % 12 + 1}月"))
    ev.append((ts_of(2027, 7, 13, 15), "refund", "residentA", REFUND, "refund: returned item bought 7/12"))
    return sorted(ev)


def year(run, a, d):
    purchase_tx = {}
    for ts, who, to, amount, note in schedule():
        if who == "issuer":
            run.send(ts, "issuer", d["jpy"], "mint(address,uint256)", a.addr[to], amount, note=note)
        elif who == "refund":
            # A asks Y's refund contract for a refund, citing the purchase; Y accepts; the refund
            # is paid from the refund contract. No statement to the tax office is needed.
            run.send(ts, "residentA", d["refundY"], "request(bytes32,uint256)", purchase_tx["shopping 7/12"], amount, note="refund request: returned item bought 7/12")
            run.send(ts + 600, "supermarketY", d["refundY"], "accept(uint256)", 1, note=note)
        else:
            r = run.send(ts, who, d["jpy"], "transfer(address,uint256)", d.get(to) or a.addr[to], amount, note=note)
            purchase_tx[note] = r["transactionHash"]


def pay(run, a, d):
    notice = json.load(open(os.path.join(run.out, "assessment.json")))
    mine = notice["assessments"][a.addr["residentA"].lower()]["final"]
    run.send(ts_of(2028, 1, 15, 12), "residentA", d["jpy"], "transfer(address,uint256)", d["treasuryIncomeTax"], mine["incomeTax"]["total"], note="pay 2027 income tax")
    run.send(ts_of(2028, 1, 15, 12, 5), "residentA", d["jpy"], "transfer(address,uint256)", d["treasuryResidentTax"], mine["residentTax"]["total"], note="pay resident tax on 2027 income")


def main():
    phase, out_dir, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out_dir, exist_ok=True)
    actors = Actors(cfg)
    run = Runner(out_dir, actors)
    if phase == "setup":
        setup(run, actors)
        return
    d = json.load(open(os.path.join(out_dir, "deployment.json")))["contracts"]
    {"year": year, "pay": pay}[phase](run, actors, d)


if __name__ == "__main__":
    main()
