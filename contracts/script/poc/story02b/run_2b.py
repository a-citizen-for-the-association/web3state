"""Story 02b: the same year of shopping as story 02, plus a convenience store (driver for the actors).

Sato chooses products by their own standards (for example natural ingredients, fair margins,
climate action) and keeps buying from the same makers. That reason is Sato's own and is not on the
chain; what is on the chain is the buying. Story 02b adds a convenience store whose till also
records items, where Sato buys a Kogane cup soup twice a month, so Sato's Kogane purchases span two
shops.

Phases:
  setup - story 02's setup, then the convenience store registers and opens a recording till
  year  - story 02's year, plus Sato at the convenience store on the 8th and 22nd of every month

Usage: python3 run_2b.py <phase> <out_dir> <anvil_config.json>
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story02"))
import run_shopping as s02  # noqa: E402
from catalog2b import KONBINI_BASKET, konbini_basket  # noqa: E402
from run_shopping import Runner, ts_of  # noqa: E402

ROLES = s02.ROLES + ["konbini"]  # appended, so every story-02 address stays the same


class Actors:
    def __init__(self, cfg_path):
        cfg = json.load(open(cfg_path))
        self.addr = {r: cfg["available_accounts"][i] for i, r in enumerate(ROLES)}
        self.key = {r: cfg["private_keys"][i] for i, r in enumerate(ROLES)}


def setup(run, a):
    d = s02.setup(run, a)
    t = ts_of(2027, 1, 1, 13)
    rec = "mint(address,(string,string,string,uint256,string[],string[],bool))"
    run.send(t, "bureau", d["corporateRegistration"], rec, a.addr["konbini"],
             '("Sample Convenience Store Co., Ltd.","Sample City","Retail (convenience store)",10000000,["Officer"],["Owner"],false)',
             note="Corporate registration: konbini")
    run.send(t + 10, "konbini", d["checkoutFactory"], "create(bool)", "true", note="The convenience store opens a till that records item codes")
    d["tillKonbini"] = run.call(d["checkoutFactory"], "checkoutOf(address)(address)", a.addr["konbini"])
    run.send(t + 20, "residentA", d["jpy"], "approve(address,uint256)", d["tillKonbini"], 10**12, note="Sato lets the convenience store's till draw payments")
    json.dump({"contracts": d, "actors": a.addr}, open(os.path.join(run.out, "deployment.json"), "w"), indent=2)


def schedule():
    ev = list(s02.schedule())
    for m in range(1, 13):
        for k, day in enumerate((8, 22)):
            ev.append((ts_of(2027, m, day, 7, 30), "konbini", "residentA", konbini_basket(f"{m}-{k}"), KONBINI_BASKET, f"Sato at the convenience store {m}/{day}"))
    return sorted(ev, key=lambda e: e[0])


def year(run, d):
    till = {"himawari": d["tillHimawari"], "drugstore": d["tillDrugstore"], "konbini": d["tillKonbini"]}
    bill_no = dict.fromkeys(till, 0)
    for ts, shop, who, items, amount, note in schedule():
        arg = "[" + ",".join(f"({j},{q},{p})" for j, q, p in items) + "]" if items else "[]"
        run.send(ts, shop, till[shop], "openBill(uint256,(uint64,uint32,uint128)[])", amount, arg, note=f"bill: {note}")
        bill_no[shop] += 1
        run.send(ts + 60, who, till[shop], "pay(uint256)", bill_no[shop], note=f"pay: {note}")


def main():
    phase, out, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
    a = Actors(cfg)
    run = Runner(out, a)
    if phase == "setup":
        setup(run, a)
    elif phase == "year":
        year(run, json.load(open(os.path.join(out, "deployment.json")))["contracts"])
    else:
        raise SystemExit(f"unknown phase {phase}")


if __name__ == "__main__":
    main()
