"""Small helpers shared by the story-01 PoC scripts (stdlib only).

Talks to a local anvil node through JSON-RPC and the Foundry `cast`/`forge` CLIs.
"""

import json
import subprocess
import urllib.request
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))
RPC = "http://127.0.0.1:8545"

TRANSFER_TOPIC = "0x" + subprocess.run(
    ["cast", "keccak", "Transfer(address,address,uint256)"], capture_output=True, text=True, check=True
).stdout.strip()[2:]
REGISTERED_TOPIC = "0x" + subprocess.run(
    ["cast", "keccak", "Registered(address,address,bytes32)"], capture_output=True, text=True, check=True
).stdout.strip()[2:]


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(RPC, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as res:
        out = json.loads(res.read())
    if "error" in out:
        raise RuntimeError(f"{method}: {out['error']}")
    return out["result"]


def keccak(text):
    return subprocess.run(["cast", "keccak", text], capture_output=True, text=True, check=True).stdout.strip()


def jst(ts):
    return datetime.fromtimestamp(ts, JST).strftime("%Y-%m-%d %H:%M JST")


def ts_of(y, m, d, hh=0, mm=0):
    return int(datetime(y, m, d, hh, mm, tzinfo=JST).timestamp())


def addr_from_topic(topic):
    return "0x" + topic[-40:]


def get_logs(address, topic0, from_block=0):
    return rpc("eth_getLogs", [{"address": address, "fromBlock": hex(from_block), "toBlock": "latest", "topics": [topic0]}])


def block_ts(block_hex, _cache={}):
    if block_hex not in _cache:
        _cache[block_hex] = int(rpc("eth_getBlockByNumber", [block_hex, False])["timestamp"], 16)
    return _cache[block_hex]
