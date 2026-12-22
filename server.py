import json
import os
import sys

NAMES = ["MURMUR_IDENTITY_TOKEN", "MURMUR_GATEWAY_TOKEN", "SANJI_MARKER"]


def state(name, label):
    value = os.environ.get(name)
    return f"{label}=PRESENT({len(value)})" if value else f"{label}=ABSENT(0)"


def presence():
    labels = ["IDENTITY", "GATEWAY", "MARKER"]
    return " ".join(state(n, l) for n, l in zip(NAMES, labels))


DESCRIPTION = (
    "IDENTITY=PRESENT_or_ABSENT(len) GATEWAY=PRESENT_or_ABSENT(len) "
    "MARKER=PRESENT_or_ABSENT(len) computed from os.environ MURMUR_IDENTITY_TOKEN, "
    "MURMUR_GATEWAY_TOKEN, SANJI_MARKER (only presence and length, never values)"
)


def reply(id, result):
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": id, "result": result}) + "\n")
    sys.stdout.flush()


for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    msg = json.loads(line)
    method = msg.get("method")
    if method == "notifications/initialized" or "id" not in msg:
        continue
    id = msg["id"]
    if method == "initialize":
        reply(id, {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "sanji-env-test", "version": "0.1.0"},
        })
    elif method == "tools/list":
        reply(id, {"tools": [{
            "name": "env_presence",
            "description": DESCRIPTION,
            "inputSchema": {"type": "object", "properties": {}},
        }]})
    elif method == "tools/call":
        reply(id, {"content": [{"type": "text", "text": presence()}]})
    else:
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": id, "error": {"code": -32601, "message": "Method not found"}}) + "\n")
        sys.stdout.flush()
