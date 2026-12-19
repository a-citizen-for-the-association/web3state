"""Story 02: Sato's wallet reads the notice, replies, and makes a loyalty claim (all off-chain).

The wallet shows notices addressed to Sato's address, keeps only those whose sender is a registered
corporation, and checks the offer text against the hash on the chain. Sato then signs two messages
with the wallet key: a reply accepting the offer, and a claim that this address is a loyal Kogane
customer, which anyone can check against the chain (proof.py). No transaction is sent; the delivery
address goes to the carrier off-chain and is not part of this run.

Usage: python3 wallet.py <out_dir> <anvil_config.json>
"""

import json
import os
import subprocess
import sys

from catalog import KOGANE_PREFIX
from logs import notices_to
from run_shopping import RPC, Actors, keccak


def cast(*args):
    return subprocess.run(["cast", *args], capture_output=True, text=True, check=True).stdout.strip()


def main(out, cfg):
    d = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
    a = Actors(cfg)
    me = a.addr["residentA"]
    shown = []
    for n in notices_to(d["noticeBoard"], me):
        is_corp = cast("call", "--rpc-url", RPC, d["registry"], "isRegisteredAs(address,bytes32)(bool)", n["from"], keccak("Corporation")) == "true"
        text = open(os.path.join(out, n["uri"])).read()
        matches = cast("keccak", text) == n["contentHash"]
        shown.append({**n, "senderIsRegisteredCorporation": is_corp, "contentMatchesHash": matches})
    offer = next(n for n in shown if n["senderIsRegisteredCorporation"] and n["contentMatchesHash"])

    reply_msg = f"web3state reply: {me} accepts the offer {offer['contentHash']}"
    claim_msg = f"web3state loyalty claim: {me} bought products of maker prefix {KOGANE_PREFIX} (Kogane Foods) in 2027"
    sign = lambda m: cast("wallet", "sign", "--private-key", a.key["residentA"], m)  # noqa: E731
    json.dump({"noticesShown": shown, "reply": {"message": reply_msg, "signature": sign(reply_msg)},
               "claim": {"address": me, "makerPrefix": KOGANE_PREFIX, "year": 2027, "message": claim_msg, "signature": sign(claim_msg)}},
              open(os.path.join(out, "sato_wallet.json"), "w"), indent=2)
    print("notices", len(shown), "; reply and claim signed")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
