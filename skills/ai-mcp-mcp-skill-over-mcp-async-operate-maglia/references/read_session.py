#!/usr/bin/env python3
"""Read-only maglia-mcp session — the executable form of the skill's
documented read path. Run ON HATCH (or anywhere primo-ssh works).

Performs exactly four calls against the live mesh, in order:
  server/discover, tools/list, maglia_netmap, maglia_audit_dump
and prints what the coordinator served. No record tool and no enrol
call exists in this file by construction. The wrapper is spawned on
primo over the primo-ssh channel, so the enrol/data listeners stay on
primo's own addresses; the wrapper holds no CA key and neither does
this driver.

Exit 0 only if discover answers maglia-mcp and both reads return
isError=False.
"""
import json
import os
import subprocess
import sys

REMOTE = (
    "env MAGLIA_ENROL_ADDR=127.0.0.1:7741 "
    "MAGLIA_DATA_ADDR=100.107.128.71:7742 "
    "MAGLIA_VALKEY_ADDR=127.0.0.1:6399 "
    "MAGLIA_MCP_STATE_DIR=/home/phaedrus/.local/share/maglia/ceremony "
    "/opt/maglia/bin/maglia-mcp"
)
META = {
    "io.modelcontextprotocol/protocolVersion": "2026-07-28",
    "io.modelcontextprotocol/clientInfo": {"name": "maglia-read-session", "version": "0"},
    "io.modelcontextprotocol/clientCapabilities": {},
}


def main() -> int:
    cmd = [
        os.path.expanduser("~/workspace/bin/primo-ssh"),
        "-o", "BatchMode=yes",
        "-o", "ControlMaster=no",
        "-o", "ControlPath=none",
        REMOTE,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True)
    counter = [0]

    def request(method, params=None):
        counter[0] += 1
        rid = counter[0]
        params = dict(params or {})
        params["_meta"] = META
        proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": rid,
                                     "method": method, "params": params}) + "\n")
        proc.stdin.flush()
        while True:
            line = proc.stdout.readline()
            if not line:
                err = proc.stderr.read() if proc.stderr else ""
                raise SystemExit(f"wrapper closed stdout waiting for id {rid}; stderr: {err[:500]}")
            msg = json.loads(line)
            if msg.get("id") == rid:
                return msg

    def call(name):
        resp = request("tools/call", {"name": name, "arguments": {}})
        res = resp.get("result", {})
        text = "".join(b.get("text", "") for b in res.get("content", [])
                       if b.get("type") == "text")
        print(f"CALL {name} isError={res.get('isError')}")
        return res.get("isError"), text

    discover = request("server/discover", {})
    info = discover.get("result", {}).get("_meta", {}).get(
        "io.modelcontextprotocol/serverInfo", {})
    print("DISCOVER:", info.get("name"), info.get("version"))
    if info.get("name") != "maglia-mcp":
        proc.terminate()
        print("FAIL: serverInfo name is not maglia-mcp")
        return 1

    tools = request("tools/list", {})
    names = sorted(t["name"] for t in tools.get("result", {}).get("tools", []))
    print(f"TOOLS count={len(names)}: {', '.join(names)}")

    ok = True
    err, netmap_text = call("maglia_netmap")
    ok = ok and not err
    netmap = json.loads(netmap_text)["netmap"]
    print("NETMAP generated_from_commit:", netmap["generated_from_commit"])
    print("NETMAP policy_hash:", netmap["policy_hash"])
    for peer in sorted(netmap["peers"], key=lambda p: p["host_id"]):
        cert = peer["cert"]["cert"]
        print(f"PEER {peer['host_id']}: {peer['addr4']} {peer['addr6']} "
              f"tags={cert['tags']} cert issued={cert['issued']} expires={cert['expires']}")

    err, audit_text = call("maglia_audit_dump")
    ok = ok and not err
    entries = json.loads(audit_text)
    enrol = sorted(e["detail"] for e in entries if e.get("event") == "enrol")
    print(f"AUDIT entries={len(entries)} enrol events for: {enrol}")

    proc.stdin.close()
    proc.terminate()
    print("READ SESSION", "ok" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
