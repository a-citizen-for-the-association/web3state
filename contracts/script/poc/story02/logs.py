"""Story 02: read tills, purchases and notices from public chain logs only."""

import os
import subprocess
import sys
from collections import defaultdict
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story01"))
from chain import JST, addr_from_topic, block_ts, get_logs  # noqa: E402


def topic(sig):
    return subprocess.run(["cast", "keccak", sig], capture_output=True, text=True, check=True).stdout.strip()


T_CREATED = topic("CheckoutCreated(address,address,bool)")
T_OPENED = topic("BillOpened(uint256,uint256,(uint64,uint32,uint128)[])")
T_PAID = topic("BillPaid(uint256,address,uint256)")
T_NOTICE = topic("Notice(address,address,bytes32,string)")


def words(data):
    h = data[2:]
    return [int(h[i:i + 64], 16) for i in range(0, len(h), 64)]


def tills(factory):
    """{till: {"shop": address, "recordsItems": bool}} from the factory's public events."""
    out = {}
    for lg in get_logs(factory, T_CREATED):
        out[addr_from_topic(lg["topics"][2])] = {"shop": addr_from_topic(lg["topics"][1]), "recordsItems": words(lg["data"])[0] == 1}
    return out


def purchases(factory):
    """Paid bills from every till: list of dicts with till, shop, customer, amount, items, ts."""
    result = []
    for till, info in tills(factory).items():
        items_of = {}
        for lg in get_logs(till, T_OPENED):
            w = words(lg["data"])
            n = w[2]
            items_of[int(lg["topics"][1], 16)] = [(w[3 + 3 * k], w[4 + 3 * k], w[5 + 3 * k]) for k in range(n)]
        for lg in get_logs(till, T_PAID):
            bid = int(lg["topics"][1], 16)
            result.append({"till": till, "shop": info["shop"], "recordsItems": info["recordsItems"], "bill": bid,
                           "customer": addr_from_topic(lg["topics"][2]).lower(), "amount": words(lg["data"])[0],
                           "items": items_of.get(bid, []), "ts": block_ts(lg["blockNumber"]), "tx": lg["transactionHash"]})
    return sorted(result, key=lambda p: (p["ts"], p["tx"]))


def maker_stats(factory, prefix, year_start, year_end):
    """Per address: months with the maker's items, item count, spend, from recorded tills."""
    stats = defaultdict(lambda: {"months": set(), "items": 0, "spend": 0})
    for p in purchases(factory):
        if not (year_start <= p["ts"] < year_end):
            continue
        for jan, qty, price in p["items"]:
            if str(jan).startswith(prefix):
                s = stats[p["customer"]]
                s["months"].add(datetime.fromtimestamp(p["ts"], JST).month)
                s["items"] += qty
                s["spend"] += qty * price
    return stats


def notices_to(board, address):
    out = []
    for lg in get_logs(board, T_NOTICE):
        if addr_from_topic(lg["topics"][2]).lower() != address.lower():
            continue
        w = lg["data"][2:]
        length = int(w[64:128], 16)
        uri = bytes.fromhex(w[128:128 + 2 * length]).decode()
        out.append({"from": addr_from_topic(lg["topics"][1]), "contentHash": lg["topics"][3], "uri": uri, "tx": lg["transactionHash"]})
    return out

