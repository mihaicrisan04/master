#!/usr/bin/env python3
"""Call msteams-mcp tools without an MCP client.

usage: teams.py <tool> '<json args>' [<tool> '<json args>' ...]
Prints one JSON document per call, in order.
"""
import json
import subprocess
import sys

SERVER = ["npx", "-y", "msteams-mcp@0.28.0"]


def main(argv):
    if not argv or len(argv) % 2:
        sys.exit(__doc__)

    server = subprocess.Popen(SERVER, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, text=True)

    def send(message):
        server.stdin.write(json.dumps({"jsonrpc": "2.0", **message}) + "\n")
        server.stdin.flush()

    def request(request_id, method, params):
        send({"id": request_id, "method": method, "params": params})
        while True:
            response = json.loads(server.stdout.readline())
            if response.get("id") == request_id:
                return response

    request(0, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                              "clientInfo": {"name": "teams.py", "version": "1"}})
    send({"method": "notifications/initialized"})

    for n in range(0, len(argv), 2):
        response = request(n + 1, "tools/call", {"name": argv[n], "arguments": json.loads(argv[n + 1])})
        if "error" in response:
            print(json.dumps(response["error"]))
            continue
        text = response["result"]["content"][0]["text"]
        print(text if text.lstrip().startswith(("{", "[")) else json.dumps({"text": text}))

    server.terminate()


if __name__ == "__main__":
    main(sys.argv[1:])
