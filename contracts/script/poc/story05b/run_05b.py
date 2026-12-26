"""Story 05b: the cases story 05 left open: a stolen key, and heirs who disagree (driver).

Builds on story 05's setup (Fujiwara's estate: 300,000,000 yen, two parcels, 600 shares) and adds Sato.

  Key theft (2027-06): Sato's phone, with his key, is stolen. The thief sends what the rule lets
  him to an unregistered address, Sato reports in person, the city suspends the address, the Court
  confirms the suspension, the city registers Sato's new address and proposes the heavy path; the
  thief's veto is refused; after the waiting period everything moves to the new address.

  Heirs who disagree (2027-10 to 2028-05): Fujiwara dies. The city proposes the statutory shares;
  the younger child objects (off-chain), so the Court does not approve it. The family court's
  division decision (2028-04) gives the elder child both parcels and the younger child the shares,
  balancing with money; the city proposes that division by asset (ADR 0041), the Court approves it
  by judgment, and it is executed after the waiting period.

Usage: python3 run_05b.py <setup|year> <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story05"))
import run_wealth as s05  # noqa: E402
from run_shopping import Runner  # noqa: E402
from chain import keccak, ts_of  # noqa: E402

ROLES = s05.ROLES + ["sato", "satoNew", "thief", "thiefAbroad"]  # appended: story-05 addresses unchanged
DIVISION = {"jpyBps": [4667, 5333], "landBps": [10000, 0], "sharesBps": [0, 10000]}


class Actors:
    def __init__(self, cfg_path):
        cfg = json.load(open(cfg_path))
        self.addr = {r: cfg["available_accounts"][i] for i, r in enumerate(ROLES)}
        self.key = {r: cfg["private_keys"][i] for i, r in enumerate(ROLES)}


def cast(*args):
    return subprocess.run(["cast", *args], capture_output=True, text=True, check=True).stdout.strip()


def setup(run, a):
    s05.setup(run, a)
    dep = json.load(open(os.path.join(run.out, "deployment.json")))
    d = dep["contracts"]
    t = ts_of(2027, 1, 1, 13)
    for i, who in enumerate(["sato", "thief"]):
        run.send(t + i * 10, "city", d["residentLink"], "mint(address)", a.addr[who], note=f"Resident registration: {who}")
    run.send(t + 30, "issuer", d["jpy"], "mint(address,uint256)", a.addr["sato"], 2_000_000, note="mint: Sato exchanges money into digital yen")
    json.dump({"address": a.addr["satoNew"], "note": "Sato's new address, known to Sato (and the city once registered)"}, open(os.path.join(run.out, "sato_new.json"), "w"), indent=2)
    hidden = {"fujiwaraAbroad", "satoNew", "thiefAbroad"}
    json.dump({"contracts": d, "actors": {k: v for k, v in a.addr.items() if k not in hidden}}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)


def doc(out, name, obj):
    text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(out, name), "w").write(text)
    return keccak(text)


def key_theft(run, a, d):
    sato, new = a.addr["sato"], a.addr["satoNew"]
    t = ts_of(2027, 6, 1, 10)
    run.send(t, "sato", d["jpy"], "transfer(address,uint256)", a.addr["thiefAbroad"], 100_000, note="The thief, with Sato's stolen phone, sends 100,000 yen to an unregistered address (the cap allows this much)")
    s05.attempt(run, t + 600, "sato", d["jpy"], "transfer(address,uint256)", a.addr["thiefAbroad"], 1_000_000, note="The thief tries 1,000,000 yen more to the unregistered address")
    s05.attempt(run, t + 900, "sato", d["jpy"], "transfer(address,uint256)", a.addr["thief"], 1_000_000, note="The thief tries 1,000,000 yen to his own registered address")
    run.send(t + 3600, "city", d["registry"], "suspend(address)", sato, note="Sato reports the theft in person at the city office; the city suspends his address")
    s05.attempt(run, t + 5400, "sato", d["jpy"], "transfer(address,uint256)", a.addr["thief"], 500_000, note="The thief tries again after the suspension")
    run.send(ts_of(2027, 6, 2, 10), "city", d["residentLink"], "mint(address)", new, note="The city registers Sato's new address")
    run.send(ts_of(2027, 6, 3, 10), "city", d["migration"], "propose(address,address[],uint16[],bytes)", sato, f"[{new}]", "[10000]", "0x", note="The city proposes the heavy path: old address to Sato's new address")
    s05.attempt(run, ts_of(2027, 6, 5, 10), "sato", d["migration"], "veto(uint256)", 1, note="The thief tries to veto the heavy path with the stolen key")
    conf = cast("calldata", "confirmSuspension(address)", sato)
    judge_to(run, d, ts_of(2027, 6, 8, 10), d["registry"], "key theft: Sato", keccak(conf), conf, "confirm Sato's suspension")
    appr = cast("calldata", "approve(uint256)", "1")
    judge_to(run, d, ts_of(2027, 6, 8, 14), d["migration"], "key theft: Sato", keccak(appr), appr, "approve the heavy path to Sato's new address")
    run.send(ts_of(2027, 7, 9, 10), "satoNew", d["migration"], "execute(uint256)", 1, note="After 30 days, Sato executes from his new address: his money moves")
    run.send(ts_of(2027, 7, 9, 11), "city", d["residentLink"], "burn(address)", sato, note="The city ends the registration of the stolen address")


def judge_to(run, d, ts, target, case, judgment_hash, data, note):
    jid = int(cast("call", "--rpc-url", s05.RPC, d["court"], "judgmentCount()(uint256)")) + 1
    run.send(ts, "judge1", d["court"], "propose(bytes32,bytes32,address,bytes)", keccak(case), judgment_hash, target, data, note=f"Judge 1 proposes: {note}")
    run.send(ts + 1800, "judge2", d["court"], "approve(uint256)", jid, note="Judge 2 approves")
    run.send(ts + 3600, "judge3", d["court"], "execute(uint256)", jid, note=f"The judgment is carried out: {note}")


def disputed_estate(run, a, d):
    f, c1, c2, sc = a.addr["fujiwara"], a.addr["child1"], a.addr["child2"], a.addr["scrivener"]
    agents = cast("abi-encode", "f(address[][])", f"[[{sc}],[{sc}]]")
    run.send(ts_of(2027, 10, 1, 9), "city", d["residentLink"], "burn(address)", f, note="Fujiwara has died: the city ends his registration")
    run.send(ts_of(2027, 10, 5, 10), "city", d["migration"], "propose(address,address[],uint16[],bytes)", f, f"[{c1},{c2}]", "[5000,5000]", agents, note="The city proposes the statutory shares (half each)")
    doc(run.out, "objection.json", {"by": c2, "date": "2027-10-20", "to": "Family court", "text": "I object to the proposal: the estate should be divided by asset. I wish to continue my father's company and ask for the shares."})
    decision = {"court": "Family court", "date": "2028-04-14", "case": "Division of Fujiwara's estate",
                "valuation": {"home": 60_000_000, "rentalLot": 80_000_000, "shares600": 120_000_000, "digitalYen": 300_000_000},
                "division": {"elderChild": "both parcels (140,000,000) and 46.67% of the digital yen", "youngerChild": "the 600 shares (120,000,000) and 53.33% of the digital yen"},
                "reason": "Each heir receives half of the estate by value; the younger child continues the company."}
    h = doc(run.out, "division_decision.json", decision)
    flat = DIVISION["landBps"] + DIVISION["sharesBps"]  # assetContracts order: land, shares
    run.send(ts_of(2028, 4, 15, 10), "city", d["migration"], "proposeDivided(address,address[],uint16[],uint16[],bytes)", f, f"[{c1},{c2}]",
             "[" + ",".join(map(str, DIVISION["jpyBps"])) + "]", "[" + ",".join(map(str, flat)) + "]", agents, note="The city proposes the division by asset decided by the family court (ADR 0041)")
    appr = cast("calldata", "approve(uint256)", "3")
    judge_to(run, d, ts_of(2028, 4, 20, 10), d["migration"], "inheritance case: Fujiwara", h, appr, "approve the division by asset")
    run.send(ts_of(2028, 5, 22, 10), "child2", d["migration"], "execute(uint256)", 3, note="After 30 days, anyone executes the division")


def main():
    phase, out, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    a = Actors(cfg)
    run = Runner(out, a)
    if phase == "setup":
        setup(run, a)
        return
    d = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
    key_theft(run, a, d)
    disputed_estate(run, a, d)


if __name__ == "__main__":
    main()
