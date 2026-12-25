"""Story 04: the city's welfare office, reading public data (and the consents people sign).

The office knows which addresses are residents (the city issued their ResidentLink). Each month
it computes every resident's income for the previous month from public transfers by registered
corporations (pay), notices those below the minimum cost of living, and, for those who consented,
pays the difference from the welfare treasury. It never needs an application.

Rules used here (illustrative; the real public-assistance rules have more parts, such as an
earnings deduction, rent and household size):
  - MIN_LIVING yen a month for a single person;
  - savings allowed up to half of MIN_LIVING, on addresses the person declares;
  - payment = MIN_LIVING - last month's income, if positive.
"""

import json
import os
import subprocess
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story01"))
from chain import JST, RPC, TRANSFER_TOPIC, addr_from_topic, block_ts, get_logs, keccak  # noqa: E402

MIN_LIVING = 130_000
SAVINGS_ALLOWED = MIN_LIVING // 2
ZERO = "0x" + "0" * 40


def call(to, sig, *args):
    return subprocess.run(["cast", "call", "--rpc-url", RPC, to, sig, *args], capture_output=True, text=True, check=True).stdout.strip()


def verify(address, message, signature):
    return subprocess.run(["cast", "wallet", "verify", "--address", address, message, signature], capture_output=True, text=True).returncode == 0


class Office:
    def __init__(self, d):
        self.d = d
        self._kind = {}

    def kind(self, a):
        a = a.lower()
        if a not in self._kind:
            reg = self.d["registry"]
            if call(reg, "isRegisteredAs(address,bytes32)(bool)", a, keccak("Corporation")) == "true":
                self._kind[a] = "corporation"
            elif call(reg, "isRegisteredAs(address,bytes32)(bool)", a, keccak("Resident")) == "true":
                self._kind[a] = "resident"
            elif a == ZERO:
                self._kind[a] = "mint"
            else:
                self._kind[a] = "registered" if call(reg, "isRegistered(address)(bool)", a) == "true" else "unregistered"
        return self._kind[a]

    def transfers(self):
        return [{"ts": block_ts(lg["blockNumber"]), "from": addr_from_topic(lg["topics"][1]).lower(), "to": addr_from_topic(lg["topics"][2]).lower(),
                 "amount": int(lg["data"], 16)} for lg in get_logs(self.d["jpy"], TRANSFER_TOPIC)]

    def income(self, resident, year, month):
        """Pay received in a month: transfers from registered corporations (public data)."""
        r = resident.lower()
        total = 0
        for t in self.transfers():
            dt = datetime.fromtimestamp(t["ts"], JST)
            if t["to"] == r and (dt.year, dt.month) == (year, month) and self.kind(t["from"]) == "corporation":
                total += t["amount"]
        return total

    def check_consent(self, resident, consent, since_ts):
        """Signature, and the declared savings addresses against the public trail."""
        r = resident.lower()
        msg = json.loads(consent["message"])
        declared = {x.lower() for x in msg["savingsAddresses"]}
        outflows = {}
        for t in self.transfers():
            if t["from"] == r and t["ts"] >= since_ts and self.kind(t["to"]) == "unregistered":
                outflows[t["to"]] = outflows.get(t["to"], 0) + t["amount"]
        savings = sum(int(call(self.d["jpy"], "balanceOf(address)(uint256)", a).split()[0]) for a in declared)
        return {"signatureValid": verify(resident, consent["message"], consent["signature"]),
                "householdSize": msg["householdSize"],
                "outflowsToUnregisteredAddresses": outflows,
                "allOutflowsDeclared": set(outflows) <= declared,
                "declaredSavings": savings, "savingsWithinAllowance": savings <= SAVINGS_ALLOWED}
