"""Story 02b: a maker and its long-time users build a relationship from public data.

Phases:
  find     - Kogane Foods finds the addresses that bought its products in at least 10 of the 12
             months of 2027, across every recording till (story 02's rule and code)
  request  - Kogane posts a notice to them (2028-01-10): it asks them to evaluate a sample of a
             new product before launch and to give advice. The sample goes by carrier, off-chain.
  replies  - each invited wallet checks the notice (registered corporation, text matches hash) and
             signs its evaluation and advice; one address that never bought Kogane products also
             sends feedback, unasked. Sato also signs a claim of being a long-time user. Off-chain.
  review   - Kogane checks each feedback: signature, and the sender's purchases recomputed from the
             chain. It can tell whose voice comes from its long-time users.
  respond  - Kogane posts its answer to the invited addresses (2028-02-15): what it heard and what
             it changes before launch.
  proof    - anyone checks Sato's claim and the answer's hash, and reads the relationship of Sato's
             address from public data and Sato's own signed messages.

Usage: python3 relationship.py <phase> <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story02"))
import maker as m02  # noqa: E402
from catalog2b import ALL_PRODUCTS, KOGANE_PREFIX, NEW_PRODUCT  # noqa: E402
from logs import maker_stats, notices_to, purchases  # noqa: E402
from run_2b import Actors  # noqa: E402
from run_shopping import RPC, Runner, jst, keccak, ts_of  # noqa: E402

YEAR = (ts_of(2027, 1, 1), ts_of(2028, 1, 1))
REQUEST_FILE, ANSWER_FILE = "request.json", "answer.json"
UNASKED = "customer13"  # never bought Kogane products in 2027

# What each wallet's owner writes. Sato's comment speaks from Sato's own standards; the chain
# never needed to know them.
FEEDBACK = {
    "residentA": (4, "Good balance of yuzu and soy. A little too sour for hot-pot use; I would buy it if the label shows where the yuzu is grown, as you do for the miso."),
    "customer01": (5, "Excellent. Please also make a smaller bottle; we are two at home."),
    "customer02": (3, "Too sour for me. Less vinegar, please."),
    UNASKED: (1, "Not interested in ponzu. Make it cheaper."),
}


def cast(*args):
    return subprocess.run(["cast", *args], capture_output=True, text=True, check=True).stdout.strip()


def canon(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def load(out, name):
    return json.load(open(os.path.join(out, name)))


def post(out, cfg, ts, to, doc, filename, note):
    text = canon(doc)
    open(os.path.join(out, filename), "w").write(text)
    d = load(out, "deployment.json")["contracts"]
    Runner(out, Actors(cfg)).send(ts, "kogane", d["noticeBoard"], "post(address[],bytes32,string)",
                                  "[" + ",".join(to) + "]", keccak(text), filename, note=note)


def request(out, cfg):
    invited = load(out, "loyal_customers.json")["loyal"]
    doc = {"from": "Kogane Foods Co., Ltd.", "to": "addresses that bought our products in at least 10 months of 2027",
           "request": f"Please evaluate a sample of our new product, {NEW_PRODUCT[0]} (JAN {NEW_PRODUCT[1]}), before it goes on sale, and give us your advice.",
           "howToReply": "Sign your evaluation (rating 1-5 and comment) with your wallet, citing this notice's content hash. Give your delivery address only to the carrier, off-chain.",
           "validUntil": "2028-02-10"}
    post(out, cfg, ts_of(2028, 1, 10, 10), invited, doc, REQUEST_FILE, "Kogane Foods asks its long-time users to evaluate a new-product sample")
    print("request posted to", len(invited), "addresses")


def check_notices(d, me, out):
    shown = []
    for n in notices_to(d["noticeBoard"], me):
        is_corp = cast("call", "--rpc-url", RPC, d["registry"], "isRegisteredAs(address,bytes32)(bool)", n["from"], keccak("Corporation")) == "true"
        matches = cast("keccak", open(os.path.join(out, n["uri"])).read()) == n["contentHash"]
        shown.append({**n, "senderIsRegisteredCorporation": is_corp, "contentMatchesHash": matches})
    return shown


def replies(out, cfg):
    d = load(out, "deployment.json")["contracts"]
    a = Actors(cfg)
    req_hash = keccak(open(os.path.join(out, REQUEST_FILE)).read())
    feedback, wallets = [], {}
    for who, (rating, comment) in FEEDBACK.items():
        me = a.addr[who]
        shown = check_notices(d, me, out)
        asked = any(n["contentHash"] == req_hash and n["senderIsRegisteredCorporation"] and n["contentMatchesHash"] for n in shown)
        msg = canon({"type": "web3state product feedback", "request": req_hash, "from": me, "rating": rating, "comment": comment})
        feedback.append({"message": msg, "signature": cast("wallet", "sign", "--private-key", a.key[who], msg)})
        wallets[who] = {"noticesShown": shown, "invited": asked}
    me = a.addr["residentA"]
    claim = f"web3state long-time user claim: {me} bought products of maker prefix {KOGANE_PREFIX} (Kogane Foods) in 2027"
    json.dump(feedback, open(os.path.join(out, "feedback.json"), "w"), indent=2, ensure_ascii=False)
    json.dump({"wallet": wallets["residentA"], "claim": {"address": me, "message": claim,
               "signature": cast("wallet", "sign", "--private-key", a.key["residentA"], claim)}},
              open(os.path.join(out, "sato_wallet.json"), "w"), indent=2)
    print("feedback signed:", len(feedback))


def verify(address, message, signature):
    return subprocess.run(["cast", "wallet", "verify", "--address", address, message, signature], capture_output=True, text=True).returncode == 0


def review(out, _cfg):
    d = load(out, "deployment.json")
    stats = maker_stats(d["contracts"]["checkoutFactory"], KOGANE_PREFIX, *YEAR)
    invited = {x.lower() for x in load(out, "loyal_customers.json")["loyal"]}
    rows = []
    for f in load(out, "feedback.json"):
        msg = json.loads(f["message"])
        s = stats.get(msg["from"].lower(), {"months": set(), "items": 0, "spend": 0})
        rows.append({"from": msg["from"], "signatureValid": verify(msg["from"], f["message"], f["signature"]),
                     "invited": msg["from"].lower() in invited, "monthsWithKogane": len(s["months"]), "koganeItems": s["items"],
                     "koganeSpend": s["spend"], "rating": msg["rating"], "comment": msg["comment"]})
    json.dump(rows, open(os.path.join(out, "feedback_review.json"), "w"), indent=2, ensure_ascii=False)
    names = {v.lower(): k for k, v in d["actors"].items()}  # for the evidence reader only
    lines = ["# Kogane Foods: feedback on the new-product sample, checked against public data", "",
             "Each feedback is a signed message. The maker checks the signature and recomputes the sender's 2027 Kogane purchases from the public till records. The right-hand column is for the reader of this evidence; the maker sees addresses only.", "",
             "| From | Signature | Invited | Months with Kogane | Items | Rating | Comment | (who) |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| `{r['from']}` | {'valid' if r['signatureValid'] else 'INVALID'} | {'yes' if r['invited'] else 'no'} | {r['monthsWithKogane']} | {r['koganeItems']} | {r['rating']} | {r['comment']} | {names.get(r['from'].lower(), '')} |")
    users = [r for r in rows if r["signatureValid"] and r["invited"]]
    lines += ["", f"Feedback from verified long-time users: {len(users)}, average rating {sum(r['rating'] for r in users) / len(users):.2f}. Feedback from addresses with no Kogane purchases on record: {sum(1 for r in rows if r['monthsWithKogane'] == 0)}."]
    open(os.path.join(out, "feedback_review.md"), "w").write("\n".join(lines) + "\n")
    print("reviewed", len(rows))


def respond(out, cfg):
    invited = load(out, "loyal_customers.json")["loyal"]
    users = [r for r in load(out, "feedback_review.json") if r["signatureValid"] and r["invited"]]
    doc = {"from": "Kogane Foods Co., Ltd.", "inReplyTo": keccak(open(os.path.join(out, REQUEST_FILE)).read()),
           "heard": f"{len(users)} evaluations from addresses that bought our products in at least 10 months of 2027; average rating {sum(r['rating'] for r in users) / len(users):.2f}.",
           "changes": ["Less vinegar in the recipe before launch.",
                       "The label will show where the yuzu is grown.",
                       "A 200 ml bottle will be sold alongside the 360 ml bottle."],
           "thanks": "The evaluators will be credited, by address, on the product page if they agree."}
    post(out, cfg, ts_of(2028, 2, 15, 10), invited, doc, ANSWER_FILE, "Kogane Foods tells its evaluators what it heard and what it changes")
    print("answer posted")


def proof(out, cfg):
    d = load(out, "deployment.json")
    w = load(out, "sato_wallet.json")
    me = w["claim"]["address"]
    factory = d["contracts"]["checkoutFactory"]
    s = maker_stats(factory, KOGANE_PREFIX, *YEAR)[me.lower()]
    answer_ok = [n for n in check_notices(d["contracts"], me, out) if n["uri"] == ANSWER_FILE]
    fb = next(r for r in load(out, "feedback_review.json") if r["from"].lower() == me.lower())
    result = {"address": me, "claimSignatureValid": verify(me, w["claim"]["message"], w["claim"]["signature"]),
              "alteredClaimAccepted": verify(me, w["claim"]["message"].replace("2027", "2026"), w["claim"]["signature"]),
              "fromChain": {"monthsWithKogane": len(s["months"]), "koganeItems": s["items"], "koganeSpend": s["spend"]},
              "answerFromRegisteredCorporationAndMatchesHash": bool(answer_ok) and all(n["senderIsRegisteredCorporation"] and n["contentMatchesHash"] for n in answer_ok)}
    json.dump(result, open(os.path.join(out, "relationship_proof.json"), "w"), indent=2)

    tills = {d["contracts"]["tillHimawari"].lower(): "Himawari Supermarket", d["contracts"]["tillKonbini"].lower(): "convenience store"}
    by_shop = {}
    for p in purchases(factory):
        if p["customer"] != me.lower() or not (YEAR[0] <= p["ts"] < YEAR[1]):
            continue
        for jan, qty, _ in p["items"]:
            if str(jan).startswith(KOGANE_PREFIX):
                key = (tills.get(p["till"].lower(), p["till"]), ALL_PRODUCTS[jan][0])
                by_shop[key] = by_shop.get(key, 0) + qty
    req, ans = load(out, REQUEST_FILE), load(out, ANSWER_FILE)
    lines = ["# The relationship of one address (Sato's) with Kogane Foods, from public data", "",
             f"Address `{me}`. No name is on the chain, and neither is the reason Sato chooses these products.", "",
             "## 1. Buying (public till records, 2027)", "",
             f"Kogane products in **{len(s['months'])} of 12 months**, {s['items']} items, {s['spend']:,} yen, at two shops:", "",
             "| Shop | Product | Quantity |", "|---|---|---|"]
    lines += [f"| {shop} | {prod} | {q} |" for (shop, prod), q in sorted(by_shop.items())]
    lines += ["", "## 2. Kogane Foods reaches the address (notice on the chain, 2028-01-10)", "", f"> {req['request']}", "",
              "## 3. Sato answers (signed, off-chain)", "", f"Rating {fb['rating']}: \"{fb['comment']}\" — signature {'valid' if fb['signatureValid'] else 'INVALID'}; the maker recomputed {fb['monthsWithKogane']} months of purchases for this address.", "",
              "## 4. Kogane Foods answers back (notice on the chain, 2028-02-15)", "", f"> {ans['heard']}", ""]
    lines += [f"> - {c}" for c in ans["changes"]]
    lines += ["", "## 5. Sato shows it to anyone", "",
              f"- Long-time user claim: signature valid **{result['claimSignatureValid']}**; the same signature on an altered claim accepted: {result['alteredClaimAccepted']}.",
              f"- Answer notice from a registered corporation and matching its hash: **{result['answerFromRegisteredCorporationAndMatchesHash']}**."]
    open(os.path.join(out, "relationship_sato.md"), "w").write("\n".join(lines) + "\n")
    print(json.dumps(result))


PHASES = {"request": request, "replies": replies, "review": review, "respond": respond, "proof": proof}

if __name__ == "__main__":
    phase, out_dir = sys.argv[1], sys.argv[2]
    if phase == "find":
        m02.find(out_dir)
    elif phase in PHASES:
        PHASES[phase](out_dir, sys.argv[3])
    else:
        raise SystemExit(f"unknown phase {phase}")
