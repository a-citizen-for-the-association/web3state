"""Story 05: Fujiwara, a wealthy founder: a land sale, money moved abroad, and inheritance (driver).

Phases:
  setup - Diet and Court (ADR 0038), registry, residents, corporations, the digital yen with its
          fixed successor-migration contract, the land and share registries, the national tax
          treasury; Fujiwara's land (two parcels), shares (600 of 1,000 in his company) and money
          (2027-01-01 JST)
  year  - 2027-03: Fujiwara sells one parcel to a property company, money and title at once.
          2027-06: his company pays a dividend.
          2027-08: he moves money abroad: 5,000,000 straight to his own unregistered address (refused
          above the cap), 100,000 within the cap, and 30,000,000 through a licensed exchanger,
          with a declaration (off-chain).
          2027-10-01: Fujiwara dies; the city ends his registration. Nobody holds his key, so all his
          assets wait for the heavy path: the city proposes the heirs and shares (two children,
          half each), the Court approves by judgment, and after the public waiting period anyone
          executes it (2027-11).
          2027-12: the heirs pay inheritance tax computed by the tax office (tax_office.py).

Usage: python3 run_wealth.py <phase> <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story02"))
from run_shopping import RPC, Runner  # noqa: E402
from chain import jst, keccak, rpc, ts_of  # noqa: E402

ZERO = "0x0000000000000000000000000000000000000000"
CAP, CAP_PERIOD, SUSPENSION_WINDOW = 100_000, 30 * 24 * 3600, 14 * 24 * 3600
WAITING = 30 * 24 * 3600
ROLES = ["soumusho", "city", "bureau", "issuer", "nta", "dietA", "dietB", "judge1", "judge2", "judge3",
         "fujiwara", "child1", "child2", "scrivener", "manager", "fujiwaraShoji", "estateCorp", "exchanger", "fujiwaraAbroad"]
RESIDENTS = ["fujiwara", "child1", "child2", "scrivener", "manager"]
CORPS = [("fujiwaraShoji", "Fujiwara Shoji Co., Ltd."), ("estateCorp", "Sample Property Co., Ltd."), ("exchanger", "Sample Exchange Co., Ltd. (licensed exchanger)")]
SALE_PRICE = 80_000_000
DIVIDEND_PER_SHARE = 10_000
TO_EXCHANGER = 30_000_000


class Actors:
    def __init__(self, cfg_path):
        cfg = json.load(open(cfg_path))
        self.addr = {r: cfg["available_accounts"][i] for i, r in enumerate(ROLES)}
        self.key = {r: cfg["private_keys"][i] for i, r in enumerate(ROLES)}


def cast(*args):
    return subprocess.run(["cast", *args], capture_output=True, text=True, check=True).stdout.strip()


def attempt(run, ts, who, to, sig, *args, note=""):
    """A transaction that may be refused: record the refusal instead of failing the run."""
    run.at(ts)
    r = subprocess.run(["cast", "send", "--json", "--rpc-url", RPC, "--private-key", run.a.key[who], to, sig, *map(str, args)], capture_output=True, text=True)
    if r.returncode == 0:
        out = json.loads(r.stdout)
        run.log.write(json.dumps({"time": jst(ts), "actor": who, "call": sig, "args": [str(x) for x in args], "note": note, "tx": out["transactionHash"], "gasUsed": int(out["gasUsed"], 16)}) + "\n")
        return True
    text = r.stdout + r.stderr
    errors = ["UnregisteredCapExceeded(uint256,uint256,uint256)", "SenderSuspended()", "HolderInactive()", "AgentApprovalMissing()", "SuspendedCannotVeto()"]
    reason = next((e.split("(")[0] for e in errors if e.split("(")[0] in text or cast("sig", e) in text), (text.strip().splitlines() or ["refused"])[-1][:160])
    run.log.write(json.dumps({"time": jst(ts), "actor": who, "call": sig, "args": [str(x) for x in args], "note": note, "refused": reason}) + "\n")
    rpc("evm_mine", [ts])  # keep the clock moving past the refused attempt
    return False


def setup(run, a):
    t = ts_of(2027, 1, 1, 9)
    d = {}
    d["diet"] = run.deploy(t, "src/governance/Diet.sol:Diet", f"[{a.addr['dietA']},{a.addr['dietB']}]", 7 * 24 * 3600)
    d["court"] = run.deploy(t + 10, "src/governance/Court.sol:Court", d["diet"], f"[{a.addr['judge1']},{a.addr['judge2']},{a.addr['judge3']}]", 2)
    d["registry"] = run.deploy(t + 20, "src/core/OfficialContractRegistry.sol:OfficialContractRegistry", a.addr["soumusho"], d["court"], d["diet"], CAP, CAP_PERIOD, SUSPENSION_WINDOW)
    d["residentLink"] = run.deploy(t + 30, "src/core/ResidentLink.sol:ResidentLink", "Sample City", a.addr["city"], d["registry"])
    d["corporateRegistration"] = run.deploy(t + 40, "src/corporate/CorporateRegistration.sol:CorporateRegistration", "Legal Affairs Bureau", a.addr["bureau"], d["registry"])
    nonce = int(cast("nonce", "--rpc-url", RPC, a.addr["soumusho"]))
    predicted = cast("compute-address", a.addr["soumusho"], "--nonce", str(nonce + 1)).split()[-1]
    d["jpy"] = run.deploy(t + 50, "src/core/RegisteredJPY.sol:RegisteredJPY", a.addr["issuer"], predicted, d["registry"])
    d["migration"] = run.deploy(t + 60, "src/core/SuccessorMigration.sol:SuccessorMigration", a.addr["soumusho"], d["registry"], d["jpy"], WAITING)
    assert d["migration"].lower() == predicted.lower(), "migration address must match the one fixed in the digital yen"
    d["land"] = run.deploy(t + 70, "src/assets/RealEstateToken.sol:RealEstateToken", a.addr["bureau"], d["migration"], d["registry"], d["jpy"])
    d["shares"] = run.deploy(t + 80, "src/assets/ShareToken.sol:ShareToken", a.addr["bureau"], d["migration"], d["registry"])
    d["taxTreasury"] = run.deploy(t + 90, "src/public/PublicTreasury.sol:PublicTreasury", d["registry"], d["jpy"], a.addr["nta"])

    reg = d["registry"]
    t += 200
    steps = [("setRegistrar(address,bytes32)", d["residentLink"], keccak("Resident"), "ResidentLink writes the Resident flag"),
             ("setRegistrar(address,bytes32)", a.addr["city"], keccak("Resident"), "The city is the registrar of residents (proposes heavy paths)"),
             ("setRegistrar(address,bytes32)", d["corporateRegistration"], keccak("Corporation"), "CorporateRegistration writes the Corporation flag"),
             ("setRegistrar(address,bytes32)", a.addr["soumusho"], keccak("PublicContract"), "Soumusho registers public contracts")]
    for i, (sig, x, k, note) in enumerate(steps):
        run.send(t + i * 10, "soumusho", reg, sig, x, k, note=note)
    for i, (c, note) in enumerate([(d["land"], "The land registry"), (d["taxTreasury"], "The national tax treasury")]):
        run.send(t + 50 + i * 10, "soumusho", reg, "register(address)", c, note=f"{note} registered")
    for i, c in enumerate([d["land"], d["shares"]]):
        run.send(t + 80 + i * 10, "soumusho", d["migration"], "addAssetContract(address)", c, note="Asset registry joins the successor-migration contract")

    t += 200
    for i, who in enumerate(RESIDENTS):
        run.send(t + i * 10, "city", d["residentLink"], "mint(address)", a.addr[who], note=f"Resident registration: {who}")
    rec = "mint(address,(string,string,string,uint256,string[],string[],bool))"
    for i, (who, name) in enumerate(CORPS):
        run.send(t + 100 + i * 10, "bureau", d["corporateRegistration"], rec, a.addr[who], f'("{name}","Sample City","Business",100000000,["Officer"],["Owner"],false)', note=f"Corporate registration: {who}")

    run.send(t + 140, "soumusho", reg, "grantRole(bytes32,address)", keccak("EXEMPT_MARKER_ROLE"), a.addr["soumusho"], note="Soumusho marks licensed exchangers")
    run.send(t + 150, "soumusho", reg, "setExempt(address,bool)", a.addr["exchanger"], "true", note="The licensed exchanger is exempt from the cap (it pays out foreign currency under licence law)")

    # Fujiwara's estate before the year: two parcels (lot numbers never on-chain, only salted hashes), shares, money.
    t += 200
    parcel = "(bytes32,uint32,uint32,bool,address,bytes32)"
    for i, (label, salt) in enumerate([("home", "salt-home"), ("rental lot", "salt-lot")]):
        h = keccak(f"Sample City 1-2-{i + 3}:{salt}")
        run.send(t + i * 10, "bureau", d["land"], f"mint(address,{parcel},address[])", a.addr["fujiwara"], f"({h},1,1,false,{ZERO},{'0x' + '0' * 64})", f"[{a.addr['scrivener']}]", note=f"Land registered to Fujiwara: {label} (agent: his judicial scrivener)")
    run.send(t + 30, "bureau", d["shares"], "createClass(address,bool)", a.addr["fujiwaraShoji"], "false", note="Share class of Fujiwara Shoji")
    run.send(t + 40, "fujiwaraShoji", d["shares"], "issue(uint256,address,uint256,bytes32)", 1, a.addr["fujiwara"], 600, keccak("founding resolution"), note="600 shares to Fujiwara")
    run.send(t + 50, "fujiwaraShoji", d["shares"], "issue(uint256,address,uint256,bytes32)", 1, a.addr["manager"], 400, keccak("founding resolution"), note="400 shares to the manager")
    t = ts_of(2027, 1, 1, 12)
    for i, (who, amount) in enumerate([("fujiwara", 300_000_000), ("estateCorp", 200_000_000), ("fujiwaraShoji", 50_000_000), ("child1", 1_000_000), ("child2", 1_000_000)]):
        run.send(t + i * 10, "issuer", d["jpy"], "mint(address,uint256)", a.addr[who], amount, note=f"mint: {who} exchanges money into digital yen")
    json.dump({"contracts": d, "actors": {k: v for k, v in a.addr.items() if k != "fujiwaraAbroad"}}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)


def year(run, a, d):
    f = a.addr["fujiwara"]
    # March: the land sale, money and title in one step (ADR 0029).
    t = ts_of(2027, 3, 10, 10)
    run.send(t, "scrivener", d["land"], "approveAsAgent(uint256,address)", 2, a.addr["estateCorp"], note="Fujiwara's agent approves the sale of the rental lot to the property company")
    run.send(t + 60, "estateCorp", d["jpy"], "approve(address,uint256)", d["land"], SALE_PRICE, note="The buyer lets the land registry hold the price")
    run.send(t + 120, "estateCorp", d["land"], "openSettlement(address,uint256[],uint256,uint64)", f, "[2]", SALE_PRICE, t + 7 * 86400, note="The buyer deposits 80,000,000 yen for the rental lot")
    run.send(t + 180, "fujiwara", d["land"], "settle(uint256)", 1, note="Fujiwara closes: title and money move at once")
    # June: dividend.
    for i, who in enumerate(["fujiwara", "manager"]):
        n = 600 if who == "fujiwara" else 400
        run.send(ts_of(2027, 6, 28, 10) + i * 60, "fujiwaraShoji", d["jpy"], "transfer(address,uint256)", a.addr[who], n * DIVIDEND_PER_SHARE, note=f"Dividend to {who}")
    # August: money abroad.
    attempt(run, ts_of(2027, 8, 5, 10), "fujiwara", d["jpy"], "transfer(address,uint256)", a.addr["fujiwaraAbroad"], 5_000_000, note="Fujiwara tries to send 5,000,000 yen to his own unregistered address abroad")
    run.send(ts_of(2027, 8, 5, 11), "fujiwara", d["jpy"], "transfer(address,uint256)", a.addr["fujiwaraAbroad"], 100_000, note="Fujiwara sends 100,000 yen to his own unregistered address (within the cap)")
    run.send(ts_of(2027, 8, 6, 10), "fujiwara", d["jpy"], "transfer(address,uint256)", a.addr["exchanger"], TO_EXCHANGER, note="Fujiwara sends 30,000,000 yen to a licensed exchanger for foreign currency abroad")
    declaration = {"exchanger": "Sample Exchange Co., Ltd.", "customer": f, "identified": True, "yen": TO_EXCHANGER, "purpose": "Purchase of a residence abroad",
                   "source": "Proceeds of a land sale on 2027-03-10", "reportedToAuthorities": True, "date": "2027-08-06"}
    json.dump(declaration, open(os.path.join(run.out, "exchanger_declaration.json"), "w"), indent=2)
    # October: death. The city ends the registration; nobody holds the key.
    run.send(ts_of(2027, 10, 1, 9), "city", d["residentLink"], "burn(address)", f, note="Fujiwara has died: the city ends his registration (the reason is never recorded on-chain)")
    # The heavy path: city proposes, Court approves by judgment, waiting period, execution.
    agents = cast("abi-encode", "f(address[][])", f"[[{a.addr['scrivener']}],[{a.addr['scrivener']}]]")
    run.send(ts_of(2027, 10, 5, 10), "city", d["migration"], "propose(address,address[],uint16[],bytes)", f, f"[{a.addr['child1']},{a.addr['child2']}]", "[5000,5000]", agents, note="The city proposes the heirs and shares (two children, half each), from its family register")
    data = cast("calldata", "approve(uint256)", "1")
    run.send(ts_of(2027, 10, 12, 10), "judge1", d["court"], "propose(bytes32,bytes32,address,bytes)", keccak("inheritance case: Fujiwara"), keccak(data), d["migration"], data, note="Judge 1 proposes the judgment approving the heavy path")
    run.send(ts_of(2027, 10, 12, 14), "judge2", d["court"], "approve(uint256)", 1, note="Judge 2 approves")
    run.send(ts_of(2027, 10, 12, 15), "judge3", d["court"], "execute(uint256)", 1, note="The judgment is carried out: the heavy path is approved; the public waiting period starts")
    run.send(ts_of(2027, 11, 12, 10), "child1", d["migration"], "execute(uint256)", 1, note="After 30 days without a veto, anyone executes: money, land and shares move to the heirs")


def pay_tax(run, a, d, out):
    tax = json.load(open(os.path.join(out, "inheritance_tax.json")))
    for i, h in enumerate(tax["heirs"]):
        who = "child1" if h["address"].lower() == a.addr["child1"].lower() else "child2"
        run.send(ts_of(2027, 12, 10, 10) + i * 60, who, d["jpy"], "transfer(address,uint256)", d["taxTreasury"], h["tax"], note=f"{who} pays inheritance tax")


def main():
    phase, out, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    a = Actors(cfg)
    run = Runner(out, a)
    if phase == "setup":
        setup(run, a)
        return
    d = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
    if phase == "year":
        year(run, a, d)
    elif phase == "pay":
        pay_tax(run, a, d, out)
    else:
        raise SystemExit(f"unknown phase {phase}")


if __name__ == "__main__":
    main()
