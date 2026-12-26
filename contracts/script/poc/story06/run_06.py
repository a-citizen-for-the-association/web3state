"""Story 06: people across borders: 10,000 residents of country A support a community in country B.

Country A has web3state's mechanisms (in this run, the digital yen and its registry stand for A's).
Country B has none: its community runs a stand-in DAO (CommunityDAOStandIn, PoC only), the place
the user's next project, "community network", is meant to fill.

Phases:
  setup   - registry, residents' registration, digital yen, PledgeBook, the community's stand-in DAO;
            10,000 residents register, approve and pledge 1,000 yen a month to the community (bulk,
            each step signed by its own actor); the community's coordinators add 200 voters, four
            project leads, and, unknowingly, 20 addresses controlled by one person
  year    - on the 5th of each month a keeper collects every pledge (each gift is sent from the
            member's own address); in February and August the community votes on projects and pays
            the passed ones; project leads change part of their money at a local exchanger in B; in
            July 100 members cancel; the last 50 members run out of money after June

Usage: python3 run_06.py <setup|year> <out_dir> <anvil_config.json> [members]
"""

import hashlib
import json
import os
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story02"))
from run_shopping import CONTRACTS_DIR, RPC, Runner  # noqa: E402
from chain import keccak, rpc, ts_of  # noqa: E402

ZERO = "0x0000000000000000000000000000000000000000"
CAP, CAP_PERIOD, SUSPENSION_WINDOW = 100_000, 30 * 24 * 3600, 14 * 24 * 3600
ROLES = ["soumusho", "city", "bureau", "issuer", "keeper", "coordinatorB", "leadForest", "leadSolar", "leadWater", "leadSchool", "exchangerB", "hallLead"]
LEADS = ["leadForest", "leadSolar", "leadWater", "leadSchool", "hallLead"]
VOTERS, SYBILS, QUORUM, BATCH = 200, 20, 100, 400


def cancel_range(n):
    return int(n * 0.98), int(n * 0.99)  # 1% cancel in July (100 of 10,000)


def underfunded_from(n):
    return n - n // 200  # the last 0.5% (50 of 10,000) can afford six months only

# (lead, yen, yes, no) per round; voters [0, yes) vote yes, [yes, yes+no) vote no.
ROUNDS = {2: [("leadForest", 6_000_000, 150, 30), ("leadSolar", 6_000_000, 120, 60), ("leadWater", 4_000_000, 140, 20), ("leadSchool", 3_000_000, 90, 70)],
          8: [("leadForest", 15_000_000, 160, 20), ("leadSolar", 18_000_000, 130, 50), ("leadWater", 10_000_000, 150, 10), ("hallLead", 12_000_000, 95, 105)]}
SYBIL_VOTES_ON = (8, "hallLead")  # the 20 addresses vote yes on this one
EXCHANGE = {2: [("leadForest", 3_000_000), ("leadWater", 2_000_000)], 8: [("leadSolar", 10_000_000), ("leadForest", 8_000_000)]}


class Actors:
    def __init__(self, cfg_path):
        cfg = json.load(open(cfg_path))
        self.addr = {r: cfg["available_accounts"][i] for i, r in enumerate(ROLES)}
        self.key = {r: cfg["private_keys"][i] for i, r in enumerate(ROLES)}


def sig(text):
    return subprocess.run(["cast", "sig", text], capture_output=True, text=True, check=True).stdout.strip()


SEL = {}


def word(x):
    if isinstance(x, bool):
        x = int(x)
    if isinstance(x, str):
        return x.lower().replace("0x", "").rjust(64, "0")
    return format(x, "064x")


def calldata(signature, *args):
    if signature not in SEL:
        SEL[signature] = sig(signature)[2:]
    return SEL[signature] + "".join(word(a) for a in args)


def batch(calls):
    """JSON-RPC batch to the test node, 500 at a time."""
    out = []
    for i in range(0, len(calls), 500):
        body = [{"jsonrpc": "2.0", "id": j, "method": m, "params": p} for j, (m, p) in enumerate(calls[i:i + 500])]
        req = urllib.request.Request(RPC, json.dumps(body).encode(), {"Content-Type": "application/json"})
        res = json.loads(urllib.request.urlopen(req).read())
        errors = [r["error"] for r in res if "error" in r]
        if errors:
            raise RuntimeError(errors[:3])
        out += [r["result"] for r in sorted(res, key=lambda r: r["id"])]
    return out


def people(tag, n):
    """Deterministic addresses for a crowd (no keys: the test node sends their transactions)."""
    return ["0x" + hashlib.sha256(f"{tag}-{i}".encode()).hexdigest()[:40] for i in range(n)]


def crowd(txs, ts):
    """Each (from, to, data) is a real transaction whose sender is `from`, sent through the test
    node's impersonation (the node does not hold the crowd's keys) and mined in blocks from `ts`,
    one second apart, in the order given. Returns the number of blocks."""
    rpc("evm_setAutomine", [False])
    senders = sorted({f for f, _, _ in txs})
    nonce = dict(zip(senders, (int(x, 16) for x in batch([("eth_getTransactionCount", [f, "latest"]) for f in senders]))))
    calls = []
    for f, to, data in txs:
        calls.append(("eth_sendTransaction", [{"from": f, "to": to, "data": "0x" + data, "gas": hex(400_000), "nonce": hex(nonce[f])}]))
        nonce[f] += 1
    blocks = 0
    for i in range(0, len(calls), 1000):  # keep the node's pool small; mine each slice in order
        batch(calls[i:i + 1000])
        while True:
            st = rpc("txpool_status", [])
            if int(st["pending"], 16) + int(st["queued"], 16) == 0:
                break
            if int(st["pending"], 16) == 0:
                raise RuntimeError(f"{int(st['queued'], 16)} transactions stuck in the queue")
            rpc("evm_mine", [ts + blocks])
            blocks += 1
    rpc("evm_setAutomine", [True])
    return blocks


def setup(run, a, n):
    t = ts_of(2027, 1, 1, 9)
    d = {}
    d["registry"] = run.deploy(t, "src/core/OfficialContractRegistry.sol:OfficialContractRegistry", a.addr["soumusho"], ZERO, ZERO, CAP, CAP_PERIOD, SUSPENSION_WINDOW)
    d["residentLink"] = run.deploy(t + 10, "src/core/ResidentLink.sol:ResidentLink", "Sample City (country A)", a.addr["city"], d["registry"])
    d["jpy"] = run.deploy(t + 20, "src/core/RegisteredJPY.sol:RegisteredJPY", a.addr["issuer"], ZERO, d["registry"])
    d["pledgeBook"] = run.deploy(t + 30, "src/commerce/PledgeBook.sol:PledgeBook", d["jpy"], d["registry"])
    d["communityDao"] = run.deploy(t + 40, "script/poc/story06/CommunityDAOStandIn.sol:CommunityDAOStandIn", d["jpy"], a.addr["coordinatorB"], QUORUM)
    run.send(t + 100, "soumusho", d["registry"], "setRegistrar(address,bytes32)", d["residentLink"], keccak("Resident"), note="ResidentLink writes the Resident flag")

    members, voters, sybils = people("story06-member", n), people("story06-voter", VOTERS), people("story06-sybil", SYBILS)
    batch([("anvil_setBalance", [x, hex(10**18)]) for x in members + voters + sybils])  # test-node gas only
    rpc("anvil_autoImpersonateAccount", [True])
    city, issuer, uf = a.addr["city"], a.addr["issuer"], underfunded_from(n)
    ts = t + 200
    ts += crowd([(city, d["residentLink"], calldata("mint(address)", m)) for m in members], ts)
    ts += crowd([(issuer, d["jpy"], calldata("mint(address,uint256)", m, 6_000 if k >= uf else 20_000)) for k, m in enumerate(members)], ts)
    ts += crowd([(m, d["jpy"], calldata("approve(address,uint256)", d["pledgeBook"], 2**256 - 1)) for m in members], ts)
    ts += crowd([(m, d["pledgeBook"], calldata("pledge(address,uint128)", d["communityDao"], 1_000)) for m in members], ts)
    rpc("anvil_autoImpersonateAccount", [False])
    count = int(run.call(d["pledgeBook"], "pledgeCount()(uint256)").split()[0])
    assert count == n, f"only {count} of {n} pledges"
    run.log.write(json.dumps({"time": "2027-01-01", "actor": "crowd", "call": "members", "note": f"{n} residents: registration by the city, money by the issuer, then approval and a 1,000-yen monthly pledge sent from each resident's own address ({4 * n} transactions, mined in {ts - t - 200} blocks)"}) + "\n")

    t2 = ts_of(2027, 1, 2, 9)
    pool = voters + sybils + [a.addr[x] for x in LEADS]
    for i in range(0, len(pool), 120):
        run.send(t2 + i, "coordinatorB", d["communityDao"], "addMembers(address[])", "[" + ",".join(pool[i:i + 120]) + "]", note="The community's coordinators add members they cannot verify")
    json.dump({"contracts": d, "actors": a.addr, "members": n}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)
    json.dump({"note": "For the evidence reader only: the 20 addresses one person controls. The community's stand-in cannot know this.", "sybils": sybils},
              open(os.path.join(run.out, "sybil_addresses.json"), "w"), indent=2)


def collect(run, d, m, n):
    t = ts_of(2027, m, 5, 10)
    for k, start in enumerate(range(0, n, BATCH)):
        ids = "[" + ",".join(str(i) for i in range(start, min(n, start + BATCH))) + "]"
        run.send(t + k * 10, "keeper", d["pledgeBook"], "collect(uint256[])", ids, note=f"Monthly collection {m}月, pledges {start}-{min(n, start + BATCH) - 1}")


def vote_round(run, a, d, m, first_id, n):
    t = ts_of(2027, m, 10, 10)
    for i, (lead, yen, _, _) in enumerate(ROUNDS[m]):
        yen = yen * n // 10_000  # amounts are for 10,000 members; scaled only in trial runs
        doc = keccak(f"Project proposal {m}月 by {lead}: {yen} yen")
        run.send(t + i * 60, lead, d["communityDao"], "propose(address,uint256,bytes32,uint64)", a.addr[lead], yen, doc, ts_of(2027, m, 17, 23), note=f"{lead} proposes {yen:,} yen")
    voters, sybils, dao = people("story06-voter", VOTERS), people("story06-sybil", SYBILS), d["communityDao"]
    txs = []
    for i, (lead, _, yes, no) in enumerate(ROUNDS[m]):
        pid = first_id + i
        txs += [(v, dao, calldata("vote(uint256,bool)", pid, k < yes)) for k, v in enumerate(voters[:yes + no])]
        if (m, lead) == SYBIL_VOTES_ON:
            txs += [(v, dao, calldata("vote(uint256,bool)", pid, True)) for v in sybils]
    rpc("anvil_autoImpersonateAccount", [True])
    crowd(txs, ts_of(2027, m, 11, 9))
    rpc("anvil_autoImpersonateAccount", [False])
    run.log.write(json.dumps({"time": f"2027-{m:02d}-11", "actor": "bulk", "call": "votes", "note": f"Community votes on proposals {first_id}-{first_id + 3}"}) + "\n")
    for i in range(len(ROUNDS[m])):
        run.send(ts_of(2027, m, 18, 10) + i * 60, "keeper", d["communityDao"], "execute(uint256)", first_id + i, note=f"Proposal {first_id + i} closed")
    for i, (lead, yen) in enumerate(EXCHANGE[m]):
        yen = yen * n // 10_000
        run.send(ts_of(2027, m, 20, 10) + i * 60, lead, d["jpy"], "transfer(address,uint256)", a.addr["exchangerB"], yen, note=f"{lead} changes {yen:,} yen into local currency at an exchanger in B (paid off-chain)")


def year(run, a, d, n):
    first = 0
    for m in range(1, 13):
        if m == 7:
            c = cancel_range(n)
            leaving = people("story06-member", n)[c[0]:c[1]]
            ids = batch([("eth_call", [{"to": d["pledgeBook"], "data": "0x" + calldata("pledgeOf(address,address)", x, d["communityDao"])}, "latest"]) for x in leaving])
            rpc("anvil_autoImpersonateAccount", [True])
            crowd([(x, d["pledgeBook"], calldata("cancel(uint256)", int(r, 16) - 1)) for x, r in zip(leaving, ids)], ts_of(2027, 7, 1, 9))
            rpc("anvil_autoImpersonateAccount", [False])
            run.log.write(json.dumps({"time": "2027-07-01", "actor": "bulk", "call": "cancels", "note": f"{c[1] - c[0]} members cancel their pledge"}) + "\n")
        collect(run, d, m, n)
        if m in ROUNDS:
            vote_round(run, a, d, m, first, n)
            first += len(ROUNDS[m])


def main():
    phase, out, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    a = Actors(cfg)
    run = Runner(out, a)
    if phase == "setup":
        setup(run, a, int(sys.argv[4]) if len(sys.argv) > 4 else 10_000)
        return
    dep = json.load(open(os.path.join(out, "deployment.json")))
    year(run, a, dep["contracts"], dep["members"])


if __name__ == "__main__":
    main()
