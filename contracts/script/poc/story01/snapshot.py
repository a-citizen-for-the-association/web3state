"""Final balances, as anyone could read them from the chain (balances.json)."""

import json
import os
import subprocess
import sys

from chain import RPC

out = sys.argv[1]
dep = json.load(open(os.path.join(out, "deployment.json")))
jpy = dep["contracts"]["jpy"]
holders = {**dep["actors"], "treasuryIncomeTax": dep["contracts"]["treasuryIncomeTax"], "treasuryResidentTax": dep["contracts"]["treasuryResidentTax"], "treasuryPension": dep["contracts"]["treasuryPension"], "treasuryHealthInsurance": dep["contracts"]["treasuryHealthInsurance"]}
bal = {}
for name, addr in holders.items():
    raw = subprocess.run(["cast", "call", "--rpc-url", RPC, jpy, "balanceOf(address)(uint256)", addr], capture_output=True, text=True, check=True).stdout
    bal[name] = {"address": addr, "balance": int(raw.split()[0])}
json.dump(bal, open(os.path.join(out, "balances.json"), "w"), indent=2)
