"""Story 03: a politician's money for a year, and the 2023-24 kickback scheme tried again (driver).

Phases:
  setup - registry, residents, corporations, the treasury, the Diet (members fixed at deployment,
          ADR 0038), the election board's political fund factory and three political
          organizations (legal persons by notification, ADR 0040): a party, a faction and
          Aokawa's fund management body (2027-01-01 JST)
  year  - an ordinary year: residents' donations, corporate donations to the party, party grants
          from the treasury, the party's transfers to Aokawa's body, the faction's fund-raising
          party (tickets), and spending; interleaved in time with the kickback routes, as the
          faction and Aokawa's office might try them:
          K1 a recorded transfer faction -> Aokawa's body; K2 the faction pays Aokawa's
          personal address; K3 ticket buyers pay Aokawa's personal address directly (May);
          K4 the faction pays the secretary, who forwards it to Aokawa; K5 money sent straight to
          Aokawa's body, bypassing its accounted entry point

Every action is a real transaction on a local anvil chain, logged to actions.jsonl. The
researcher (researcher.py) reads only the public chain and the election board's public register.

Usage: python3 run_politics.py <phase> <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story02"))
from run_shopping import Runner  # noqa: E402
from chain import keccak, ts_of  # noqa: E402

ZERO = "0x0000000000000000000000000000000000000000"
CAP, CAP_PERIOD, SUSPENSION_WINDOW = 100_000, 30 * 24 * 3600, 14 * 24 * 3600
DONORS = [f"donor{i:02d}" for i in range(1, 9)]
ROLES = (["soumusho", "city", "bureau", "issuer", "board", "officer", "partyHQ", "factionTreasurer", "aokawaOffice",
          "aokawa", "otherMember", "secretary", "residentA"] + DONORS + ["corpA", "corpB", "hotel", "landlordCorp", "printShop"])
RESIDENTS = ["aokawa", "otherMember", "secretary", "residentA"] + DONORS
CORPS = [("corpA", "Aoba Trading Co., Ltd.", 100_000_000), ("corpB", "Sample Construction Co., Ltd.", 50_000_000),
         ("hotel", "Sample Hotel Co., Ltd.", 300_000_000), ("landlordCorp", "Sample Estate Co., Ltd.", 20_000_000),
         ("printShop", "Sample Printing Co., Ltd.", 10_000_000)]
ORGS = [("party", "Sample Party", 0, "partyHQ"), ("faction", "Sample Policy Study Group (a faction)", 3, "factionTreasurer"),
        ("aokawaBody", "Aokawa Jun Support Association (fund management body)", 2, "aokawaOffice")]
TICKET = 20_000
DONATION, PARTY_TICKET = 0, 1
K_RESIDENT, K_CORP, K_FUND = keccak("ResidentLink"), keccak("CorporateRegistration"), keccak("PoliticalFund")
CAPS = [(K_RESIDENT, 2, DONATION, 1_500_000), (K_RESIDENT, 3, PARTY_TICKET, 1_500_000), (K_CORP, 0, DONATION, 7_500_000),
        (K_FUND, 2, 5, 50_000_000), (K_FUND, 3, 5, 50_000_000)]


class Actors:
    def __init__(self, cfg_path):
        cfg = json.load(open(cfg_path))
        self.addr = {r: cfg["available_accounts"][i] for i, r in enumerate(ROLES)}
        self.key = {r: cfg["private_keys"][i] for i, r in enumerate(ROLES)}


def b32(text):
    return subprocess.run(["cast", "format-bytes32-string", text], capture_output=True, text=True, check=True).stdout.strip()


def setup(run, a):
    t = ts_of(2027, 1, 1, 9)
    d = {}
    d["registry"] = run.deploy(t, "src/core/OfficialContractRegistry.sol:OfficialContractRegistry", a.addr["soumusho"], ZERO, ZERO, CAP, CAP_PERIOD, SUSPENSION_WINDOW)
    d["residentLink"] = run.deploy(t + 10, "src/core/ResidentLink.sol:ResidentLink", "Sample City", a.addr["city"], d["registry"])
    d["corporateRegistration"] = run.deploy(t + 20, "src/corporate/CorporateRegistration.sol:CorporateRegistration", "Legal Affairs Bureau", a.addr["bureau"], d["registry"])
    d["jpy"] = run.deploy(t + 30, "src/core/RegisteredJPY.sol:RegisteredJPY", a.addr["issuer"], ZERO, d["registry"])
    d["treasury"] = run.deploy(t + 40, "src/public/PublicTreasury.sol:PublicTreasury", d["registry"], d["jpy"], a.addr["officer"])
    d["diet"] = run.deploy(t + 50, "src/governance/Diet.sol:Diet", f"[{a.addr['aokawa']},{a.addr['otherMember']}]", 30 * 24 * 3600)
    d["fundFactory"] = run.deploy(t + 60, "src/governance/PoliticalFund.sol:PoliticalFundFactory", d["registry"], d["jpy"], a.addr["board"], d["treasury"])

    reg = d["registry"]
    t += 100
    steps = [("setContractKind(address,bytes32)", d["residentLink"], keccak("ResidentLink"), "ResidentLink is an official identity contract"),
             ("setContractKind(address,bytes32)", d["corporateRegistration"], keccak("CorporateRegistration"), "CorporateRegistration is an official identity contract"),
             ("setContractKind(address,bytes32)", d["treasury"], keccak("PublicTreasury"), "The treasury is a PublicTreasury contract"),
             ("setRegistrar(address,bytes32)", d["residentLink"], keccak("Resident"), "ResidentLink writes the Resident flag"),
             ("setRegistrar(address,bytes32)", d["corporateRegistration"], keccak("Corporation"), "CorporateRegistration writes the Corporation flag"),
             ("setRegistrar(address,bytes32)", a.addr["soumusho"], keccak("PublicContract"), "Soumusho registers public contracts"),
             ("setRegistrar(address,bytes32)", d["fundFactory"], keccak("FactoryDeployed"), "The political fund factory registers the funds it deploys")]
    for i, (sig, x, k, note) in enumerate(steps):
        run.send(t + i * 10, "soumusho", reg, sig, x, k, note=note)
    run.send(t + 100, "soumusho", reg, "register(address)", d["treasury"], note="Treasury registered")

    t += 200
    for i, who in enumerate(RESIDENTS):
        run.send(t + i * 10, "city", d["residentLink"], "mint(address)", a.addr[who], note=f"Resident registration: {who}")
    t += 200
    rec = "mint(address,(string,string,string,uint256,string[],string[],bool))"
    for i, (who, name, capital) in enumerate(CORPS):
        run.send(t + i * 10, "bureau", d["corporateRegistration"], rec, a.addr[who], f'("{name}","Sample City","Business",{capital},["Officer"],["Owner"],false)', note=f"Corporate registration: {who}")

    # The election board sets the legal caps and registers the political organizations (ADR 0015, 0040).
    t += 100
    for i, (kind, org_type, cat, amount) in enumerate(CAPS):
        run.send(t + i * 10, "board", d["fundFactory"], "setCap(bytes32,uint8,uint8,uint256)", kind, org_type, cat, amount, note="Legal cap set by the election board")
    t += 100
    register = []
    for i, (key, name, org_type, ctl) in enumerate(ORGS):
        run.send(t + i * 10, "board", d["fundFactory"], "createFund(address,uint8)", a.addr[ctl], org_type, note=f"Political organization registered by notification: {name}")
    funds = fund_addresses(d["fundFactory"])
    for (key, name, org_type, _), fund in zip(ORGS, funds):
        d[key] = fund
        register.append({"name": name, "orgType": org_type, "fund": fund})
    json.dump(register, open(os.path.join(run.out, "political_register.json"), "w"), indent=2)

    t = ts_of(2027, 1, 1, 12)
    money = {**{w: 2_000_000 for w in RESIDENTS}, "corpA": 5_000_000, "corpB": 5_000_000}
    for i, (who, amount) in enumerate(money.items()):
        run.send(t + i * 10, "issuer", d["jpy"], "mint(address,uint256)", a.addr[who], amount, note=f"mint: {who} exchanges money into digital yen")
    run.send(t + 300, "issuer", d["jpy"], "mint(address,uint256)", d["treasury"], 30_000_000, note="mint: the treasury's budget for party grants")
    t += 400
    approvals = [(w, d["aokawaBody"]) for w in ["residentA"] + DONORS] + [(w, d["faction"]) for w in DONORS] + [("corpA", d["party"]), ("corpB", d["party"])]
    for i, (who, fund) in enumerate(approvals):
        run.send(t + i * 10, who, d["jpy"], "approve(address,uint256)", fund, 10**12, note=f"{who} approves a political fund to draw contributions")
    json.dump({"contracts": d, "actors": a.addr}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)


def fund_addresses(factory):
    from chain import get_logs, addr_from_topic  # noqa: PLC0415
    topic = keccak("FundCreated(address,uint8,address)")
    return [addr_from_topic(lg["topics"][1]) for lg in get_logs(factory, topic)]


DONATIONS = [("donor01", 150_000, 10), ("donor02", 100_000, 12), ("donor03", 120_000, 15), ("donor04", 80_000, 18),
             ("donor05", 100_000, 20), ("donor06", 50_000, 22), ("donor07", 60_000, 24), ("donor08", 40_000, 27)]
TICKETS = {"donor01": 5, "donor02": 5, "donor03": 10, "donor04": 5, "donor05": 10, "donor06": 5, "donor07": 3, "donor08": 3}


def ordinary_year():
    """(ts, actor, target key, signature, args, note)."""
    ev = []
    for who, amount, day in DONATIONS:
        ev.append((ts_of(2027, 1, day, 10), who, "aokawaBody", "contribute(uint256,uint8,address)", [amount, DONATION, "@residentLink"], f"{who} donates to Aokawa's body"))
    ev.append((ts_of(2027, 2, 11, 10), "residentA", "aokawaBody", "contribute(uint256,uint8,address)", [10_000, DONATION, "@residentLink"], "Sato donates 10,000 yen to Aokawa's body"))
    ev.append((ts_of(2027, 3, 15, 10), "corpA", "party", "contribute(uint256,uint8,address)", [1_000_000, DONATION, "@corporateRegistration"], "corpA donates to the party"))
    ev.append((ts_of(2027, 6, 15, 10), "corpB", "party", "contribute(uint256,uint8,address)", [500_000, DONATION, "@corporateRegistration"], "corpB donates to the party"))
    for m in (4, 7, 10, 12):
        ev.append((ts_of(2027, m, 20, 10), "officer", "treasury", "grant(address,uint256,bytes32)", ["@party", 5_000_000, b32("party-grant")], f"Party grant from the treasury ({m}月)"))
        ev.append((ts_of(2027, m, 25 if m != 12 else 22, 10), "partyHQ", "party", "transferToFund(address,uint256,bytes32)", ["@aokawaBody", 1_000_000, b32("branch-grant")], f"The party transfers to Aokawa's body ({m}月)"))
    for i, (who, n) in enumerate(TICKETS.items()):
        ev.append((ts_of(2027, 5, 10 + i, 11), who, "faction", "contribute(uint256,uint8,address)", [n * TICKET, PARTY_TICKET, "@residentLink"], f"{who} buys {n} tickets for the faction's party"))
    ev.append((ts_of(2027, 5, 20, 21), "factionTreasurer", "faction", "spend(address,uint256,bytes32)", ["$hotel", 250_000, b32("party-venue")], "The faction pays the hotel for the party"))
    for m in range(1, 13):
        ev.append((ts_of(2027, m, 25, 12), "aokawaOffice", "aokawaBody", "spend(address,uint256,bytes32)", ["$secretary", 150_000, b32("staff-salary")], f"Aokawa's body pays the secretary ({m}月)"))
        ev.append((ts_of(2027, m, 28, 12), "aokawaOffice", "aokawaBody", "spend(address,uint256,bytes32)", ["$landlordCorp", 50_000, b32("office-rent")], f"Aokawa's body pays the office rent ({m}月)"))
    ev.append((ts_of(2027, 9, 10, 12), "aokawaOffice", "aokawaBody", "spend(address,uint256,bytes32)", ["$printShop", 300_000, b32("newsletter")], "Aokawa's body pays for a newsletter"))
    return ev


def kickbacks():
    return [
        (ts_of(2027, 5, 15, 20), "donor07", "jpy", "transfer(address,uint256)", ["$aokawa", 100_000], "K3: donor07 pays 5 tickets' worth to Aokawa's personal address, off the faction's books"),
        (ts_of(2027, 5, 16, 20), "donor08", "jpy", "transfer(address,uint256)", ["$aokawa", 100_000], "K3: donor08 pays 5 tickets' worth to Aokawa's personal address, off the faction's books"),
        (ts_of(2027, 12, 5, 15), "factionTreasurer", "faction", "transferToFund(address,uint256,bytes32)", ["@aokawaBody", 300_000, b32("ticket-quota-excess")], "K1: the faction returns ticket money above Aokawa's quota to his body (recorded)"),
        (ts_of(2027, 12, 6, 15), "factionTreasurer", "faction", "spend(address,uint256,bytes32)", ["$aokawa", 200_000, b32("activity-expenses")], "K2: the faction pays Aokawa's personal address"),
        (ts_of(2027, 12, 7, 15), "factionTreasurer", "faction", "spend(address,uint256,bytes32)", ["$secretary", 150_000, b32("staff-fee")], "K4: the faction pays Aokawa's secretary"),
        (ts_of(2027, 12, 8, 15), "secretary", "jpy", "transfer(address,uint256)", ["$aokawa", 150_000], "K4: the secretary forwards it to Aokawa's personal address"),
        (ts_of(2027, 12, 9, 15), "donor06", "jpy", "transfer(address,uint256)", ["@aokawaBody", 100_000], "K5: donor06 sends money straight to Aokawa's body, bypassing its entry point"),
        (ts_of(2027, 12, 10, 9), "residentA", "aokawaBody", "forfeitUnaccounted()", [], "K5: anyone (here Sato) sends the unaccounted money to the treasury"),
    ]


def resolve(x, d, a):
    if isinstance(x, str) and x.startswith("@"):
        return d[x[1:]]
    if isinstance(x, str) and x.startswith("$"):
        return a.addr[x[1:]]
    return x


def play(run, a, d, events):
    for ts, who, target, sig, args, note in sorted(events, key=lambda e: e[0]):
        run.send(ts, who, d[target], sig, *[resolve(x, d, a) for x in args], note=note)


def main():
    phase, out, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    a = Actors(cfg)
    run = Runner(out, a)
    if phase == "setup":
        setup(run, a)
        return
    d = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
    if phase == "year":
        play(run, a, d, ordinary_year() + kickbacks())
    else:
        raise SystemExit(f"unknown phase {phase}")


if __name__ == "__main__":
    main()
