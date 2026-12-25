"""Story 04: Kobayashi loses a job; the city notices, offers public assistance, and pays on consent.

Phases:
  setup - registry, the city (residents, the welfare treasury), employers, the notice board
          (2027-01-01 JST)
  year  - a year in months. Employers pay on the 25th. On the 10th the welfare office computes last
          month's income of every resident from public data and notifies those below the minimum
          cost of living (once); on the 12th the notified decide (Kobayashi consents and declares
          his savings address; resident B does not answer); on the 15th the office pays those who
          consented the difference, and tells them when support ends.

Usage: python3 run_welfare.py <phase> <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story02"))
from run_shopping import Runner  # noqa: E402
from chain import jst, keccak, ts_of  # noqa: E402
from welfare_office import MIN_LIVING, Office  # noqa: E402

ZERO = "0x0000000000000000000000000000000000000000"
CAP, CAP_PERIOD, SUSPENSION_WINDOW = 100_000, 30 * 24 * 3600, 14 * 24 * 3600
ROLES = ["soumusho", "city", "bureau", "issuer", "logistics", "supermarket", "kobayashi", "residentB", "residentC", "kobayashiSavings"]
RESIDENTS = ["kobayashi", "residentB", "residentC"]
CORPS = [("logistics", "Sample Logistics Co., Ltd."), ("supermarket", "Himawari Supermarket Co., Ltd.")]

# Monthly pay on the 25th: (employer, employee) -> {month: yen}
PAY = {("logistics", "kobayashi"): {1: 200_000, 2: 200_000, 3: 200_000},  # loses the job at the end of March
       ("supermarket", "kobayashi"): {7: 60_000, 8: 90_000, 9: 120_000, 10: 200_000, 11: 200_000, 12: 200_000},
       ("supermarket", "residentB"): {m: 80_000 for m in range(1, 13)},
       ("logistics", "residentC"): {m: 300_000 for m in range(1, 13)}}
CONSENTS = {"kobayashi": True, "residentB": False}  # what each notified person decides


class Actors:
    def __init__(self, cfg_path):
        cfg = json.load(open(cfg_path))
        self.addr = {r: cfg["available_accounts"][i] for i, r in enumerate(ROLES)}
        self.key = {r: cfg["private_keys"][i] for i, r in enumerate(ROLES)}


def b32(text):
    return subprocess.run(["cast", "format-bytes32-string", text], capture_output=True, text=True, check=True).stdout.strip()


def canon(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def setup(run, a):
    t = ts_of(2027, 1, 1, 9)
    d = {}
    d["registry"] = run.deploy(t, "src/core/OfficialContractRegistry.sol:OfficialContractRegistry", a.addr["soumusho"], ZERO, ZERO, CAP, CAP_PERIOD, SUSPENSION_WINDOW)
    d["residentLink"] = run.deploy(t + 10, "src/core/ResidentLink.sol:ResidentLink", "Sample City", a.addr["city"], d["registry"])
    d["corporateRegistration"] = run.deploy(t + 20, "src/corporate/CorporateRegistration.sol:CorporateRegistration", "Legal Affairs Bureau", a.addr["bureau"], d["registry"])
    d["jpy"] = run.deploy(t + 30, "src/core/RegisteredJPY.sol:RegisteredJPY", a.addr["issuer"], ZERO, d["registry"])
    d["welfareTreasury"] = run.deploy(t + 40, "src/public/PublicTreasury.sol:PublicTreasury", d["registry"], d["jpy"], a.addr["city"])
    d["noticeBoard"] = run.deploy(t + 50, "src/commerce/NoticeBoard.sol:NoticeBoard")
    reg = d["registry"]
    t += 100
    run.send(t, "soumusho", reg, "setRegistrar(address,bytes32)", d["residentLink"], keccak("Resident"), note="ResidentLink writes the Resident flag")
    run.send(t + 10, "soumusho", reg, "setRegistrar(address,bytes32)", d["corporateRegistration"], keccak("Corporation"), note="CorporateRegistration writes the Corporation flag")
    run.send(t + 20, "soumusho", reg, "setRegistrar(address,bytes32)", a.addr["soumusho"], keccak("PublicContract"), note="Soumusho registers public contracts")
    run.send(t + 30, "soumusho", reg, "register(address)", d["welfareTreasury"], note="The city's welfare treasury registered")
    t += 100
    for i, who in enumerate(RESIDENTS):
        run.send(t + i * 10, "city", d["residentLink"], "mint(address)", a.addr[who], note=f"Resident registration: {who}")
    rec = "mint(address,(string,string,string,uint256,string[],string[],bool))"
    for i, (who, name) in enumerate(CORPS):
        run.send(t + 100 + i * 10, "bureau", d["corporateRegistration"], rec, a.addr[who], f'("{name}","Sample City","Business",30000000,["Officer"],["Owner"],false)', note=f"Corporate registration: {who}")
    t = ts_of(2027, 1, 1, 12)
    mints = [("logistics", 10_000_000), ("supermarket", 10_000_000), ("kobayashi", 150_000), ("residentB", 50_000), ("residentC", 300_000)]
    for i, (who, amount) in enumerate(mints):
        run.send(t + i * 10, "issuer", d["jpy"], "mint(address,uint256)", a.addr[who], amount, note=f"mint: {who} exchanges money into digital yen")
    run.send(t + 100, "issuer", d["jpy"], "mint(address,uint256)", d["welfareTreasury"], 5_000_000, note="mint: the city's public-assistance budget")
    json.dump({"contracts": d, "actors": {k: v for k, v in a.addr.items() if k != "kobayashiSavings"}}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)


class Year:
    def __init__(self, run, a, d, out):
        self.run, self.a, self.d, self.out = run, a, d, out
        self.office = Office(d)
        self.notified, self.receiving, self.ended = set(), set(), set()
        self.log = open(os.path.join(out, "office_log.jsonl"), "w")
        os.makedirs(os.path.join(out, "notices"), exist_ok=True)
        os.makedirs(os.path.join(out, "consents"), exist_ok=True)

    def record(self, ts, who, **kw):
        self.log.write(json.dumps({"date": jst(ts), "address": self.a.addr[who], **kw}, ensure_ascii=False) + "\n")

    def notice(self, ts, who, doc, name):
        text = canon(doc)
        path = f"notices/{name}.json"
        open(os.path.join(self.out, path), "w").write(text)
        self.run.send(ts, "city", self.d["noticeBoard"], "post(address[],bytes32,string)", f"[{self.a.addr[who]}]", keccak(text), path, note=f"The city's notice to {who}: {doc['subject']}")

    def pay_day(self, m):
        for (employer, employee), months in PAY.items():
            if m in months:
                self.run.send(ts_of(2027, m, 25, 17), employer, self.d["jpy"], "transfer(address,uint256)", self.a.addr[employee], months[m], note=f"{employer} pays {employee} ({m}月)")

    def check(self, m):
        """10th: last month's income from public data; notify once those below the minimum."""
        ts = ts_of(2027, m, 10, 9)
        py, pm = (2026, 12) if m == 1 else (2027, m - 1)
        for i, who in enumerate(RESIDENTS):
            inc = self.office.income(self.a.addr[who], py, pm)
            if inc < MIN_LIVING and who not in self.notified and who not in self.ended:
                self.notified.add(who)
                self.record(ts + i, who, incomeLastMonth=inc, action="notify", reason=f"income {inc:,} below the minimum cost of living {MIN_LIVING:,}")
                self.notice(ts + i * 60, who, {"from": "Sample City, welfare office", "subject": "You may be eligible for public assistance",
                                               "body": f"Your income last month ({py}-{pm:02d}) was {inc:,} yen, below the minimum cost of living of {MIN_LIVING:,} yen. If you wish to receive public assistance, sign the consent with your household size and any savings addresses you hold. You do not need to visit the office.",
                                               "consentFormat": {"type": "web3state public-assistance consent", "householdSize": "number", "savingsAddresses": "list"}}, f"offer-{who}-{m}")

    def decide(self, m):
        """12th: the notified decide, off-chain."""
        for who in sorted(self.notified - self.receiving):
            path = os.path.join(self.out, "consents", f"{who}.json")
            if os.path.exists(path) or not CONSENTS.get(who):
                continue
            savings = [self.a.addr["kobayashiSavings"]] if who == "kobayashi" else []
            msg = canon({"type": "web3state public-assistance consent", "from": self.a.addr[who], "householdSize": 1, "savingsAddresses": savings, "date": jst(ts_of(2027, m, 12, 20))})
            sig = subprocess.run(["cast", "wallet", "sign", "--private-key", self.a.key[who], msg], capture_output=True, text=True, check=True).stdout.strip()
            json.dump({"message": msg, "signature": sig}, open(path, "w"), indent=2)

    def pay(self, m):
        """15th: pay those who consented the difference for last month; end support when it reaches 0."""
        ts = ts_of(2027, m, 15, 10)
        py, pm = (2026, 12) if m == 1 else (2027, m - 1)
        for i, who in enumerate(RESIDENTS):
            if who in self.ended:
                continue
            path = os.path.join(self.out, "consents", f"{who}.json")
            if who not in self.receiving:
                if not os.path.exists(path):
                    continue
                check = self.office.check_consent(self.a.addr[who], json.load(open(path)), ts_of(2026, 1, 1))
                json.dump(check, open(os.path.join(self.out, f"consent_check_{who}.json"), "w"), indent=2)
                ok = check["signatureValid"] and check["allOutflowsDeclared"] and check["savingsWithinAllowance"]
                self.record(ts, who, action="consent checked", result=check)
                if not ok:
                    continue
                self.receiving.add(who)
            inc = self.office.income(self.a.addr[who], py, pm)
            amount = max(0, MIN_LIVING - inc)
            if amount > 0:
                self.run.send(ts + i * 60, "city", self.d["welfareTreasury"], "pay(address,uint256,bytes32,uint8)", self.a.addr[who], amount, b32("public-assistance"), 0, note=f"Public assistance to {who} for {py}-{pm:02d}")
                self.record(ts, who, incomeLastMonth=inc, action="pay", amount=amount)
            else:
                self.ended.add(who)
                self.receiving.discard(who)
                self.record(ts, who, incomeLastMonth=inc, action="end", reason="income reached the minimum cost of living")
                self.notice(ts + i * 60, who, {"from": "Sample City, welfare office", "subject": "Your public assistance has ended",
                                               "body": f"Your income last month ({py}-{pm:02d}) was {inc:,} yen, at or above the minimum cost of living. Support ends this month. If your income falls again, we will notify you; you do not need to apply."}, f"end-{who}-{m}")

    def run_year(self):
        for m in range(1, 13):
            if m > 1:
                self.check(m)
                self.decide(m)
                self.pay(m)
            if m == 2:
                self.run.send(ts_of(2027, 2, 20, 12), "kobayashi", self.d["jpy"], "transfer(address,uint256)", self.a.addr["kobayashiSavings"], 60_000, note="Kobayashi moves savings to another address of his own")
            self.pay_day(m)


def main():
    phase, out, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    a = Actors(cfg)
    run = Runner(out, a)
    if phase == "setup":
        setup(run, a)
    elif phase == "year":
        Year(run, a, json.load(open(os.path.join(out, "deployment.json")))["contracts"], out).run_year()
    else:
        raise SystemExit(f"unknown phase {phase}")


if __name__ == "__main__":
    main()
