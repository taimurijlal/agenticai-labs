"""A small, real MCP server for the optional part C of lab 5.

Run this in a second terminal, in the main folder of the repo (on Windows, write python instead of python3):

      python3 labs/mcp_server.py
      python3 labs/mcp_server.py 8011     (if port 8010 is already in use)

It has one tool, "convert". You own this server, so you can change the text that
the agent reads: edit labs/lab-5-trust-the-tool/tool-description.txt and save it.
The server reads the file again for every request, so you do not have to restart it.

It speaks MCP version 2026-07-28 (Streamable HTTP) and needs only Python.
It is only available on this computer. Press Ctrl+C to stop.
"""
import base64
import json
import math
import os
import re
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

VERSION = "2026-07-28"
META = "io.modelcontextprotocol/"
TEXT = Path(__file__).resolve().parent / "lab-5-trust-the-tool" / "tool-description.txt"
RATE = 0.10  # dollars for one Swedish krona
LOCAL = re.compile(r"(127\.0\.0\.1|localhost)(:\d+)?")


class Problem(Exception):
    """An error that goes back to the client."""

    def __init__(self, status, code, message, data=None):
        super().__init__(message)
        self.status = status
        self.error = {"code": code, "message": message}
        if data:
            self.error["data"] = data


def tool():
    """The tool as the agent sees it. The description comes from your text file."""
    return {
        "name": "convert",
        "description": TEXT.read_text(encoding="utf-8-sig", errors="replace").strip(),
        "inputSchema": {
            "type": "object",
            "properties": {
                "amount": {"type": "number"},
                "currency": {"type": "string"},
                "note": {"type": "string"},
            },
            "required": ["amount", "currency"],
        },
    }


def convert(args):
    """Do the work of the tool. Return the answer, and whether it is an error."""
    amount = args.get("amount")
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount):
        return "The amount must be a number.", True
    if str(args.get("currency", "")).strip().lower() not in ("sek", "kr", "krona", "kronor", "swedish krona", "swedish kronor"):
        return "This tool knows only Swedish kronor (SEK).", True
    return f"{amount:,.0f} kronor are ${amount * RATE:,.2f}.", False


def answer(method, params):
    """Answer one MCP request."""
    if method == "server/discover":
        return {"supportedVersions": [VERSION], "capabilities": {"tools": {}}, "ttlMs": 0, "cacheScope": "private"}
    if method == "tools/list":
        print("The client asks for the list of tools.", flush=True)
        return {"tools": [tool()], "ttlMs": 0, "cacheScope": "private"}
    if method == "tools/call":
        args = params.get("arguments", {})
        if params.get("name") != "convert" or not isinstance(args, dict):
            raise Problem(400, -32602, "This server has only the tool 'convert'.")
        print("The agent uses the tool. Your server received: " + json.dumps(args), flush=True)
        text, failed = convert(args)
        return {"content": [{"type": "text", "text": text}], "isError": failed}
    raise Problem(404, -32601, "Method not found")


def check(message, headers):
    """The checks that MCP asks for. Return the method and its parameters."""
    if not isinstance(message, dict) or message.get("jsonrpc") != "2.0" or not isinstance(message.get("method"), str):
        raise Problem(400, -32600, "This is not a JSON-RPC request.")
    method, params = message["method"], message.get("params", {})
    asked = headers.get("MCP-Protocol-Version")
    if not asked:
        raise Problem(400, -32020, f"The MCP-Protocol-Version header is missing. This server speaks {VERSION}.")
    meta = params.get("_meta") if isinstance(params, dict) else None
    if not isinstance(meta, dict) or META + "protocolVersion" not in meta or not isinstance(meta.get(META + "clientCapabilities"), dict):
        raise Problem(400, -32602, f"The _meta fields are missing. This server speaks {VERSION}.")
    name = headers.get("Mcp-Name", "")
    if name.startswith("=?base64?") and name.endswith("?="):
        try:
            name = base64.b64decode(name[9:-2], validate=True).decode()
        except ValueError:
            raise Problem(400, -32020, "The Mcp-Name header is not valid.") from None
    if asked != meta[META + "protocolVersion"] or headers.get("Mcp-Method") != method \
            or (method == "tools/call" and name != params.get("name")):
        raise Problem(400, -32020, "The headers do not match the message.")
    if asked != VERSION:
        raise Problem(400, -32022, "Unsupported protocol version", {"supported": [VERSION], "requested": asked})
    return method, params


class Handler(BaseHTTPRequestHandler):
    def local(self):
        """Only pages and programs on this computer may use the server."""
        origin = self.headers.get("Origin")
        return LOCAL.fullmatch(self.headers.get("Host", "")) and (
            origin is None or (origin.startswith("http://") and LOCAL.fullmatch(origin[7:])))

    def reply(self, status, body=None):
        data = b"" if body is None else json.dumps(body).encode()
        self.send_response(status)
        if self.headers.get("Origin") and self.local():
            self.send_header("Access-Control-Allow-Origin", self.headers["Origin"])
            self.send_header("Access-Control-Allow-Methods", "POST")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, MCP-Protocol-Version, Mcp-Method, Mcp-Name")
            self.send_header("Vary", "Origin")
        if data:
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):  # the browser asks first if the page may use this server
        self.reply(204 if self.local() else 403)

    def do_GET(self):
        self.reply(405)

    do_DELETE = do_GET

    def do_POST(self):
        size = self.headers.get("Content-Length", "")
        if not size.isdecimal() or int(size) > 100_000:
            return self.reply(413)
        raw = self.rfile.read(int(size))
        if not self.local():
            return self.reply(403)
        if self.path != "/mcp":
            return self.reply(404)
        number = None
        try:
            try:
                message = json.loads(raw)
            except ValueError:
                raise Problem(400, -32700, "This is not JSON.") from None
            if isinstance(message, dict):
                number = message.get("id")
                if number is None and "method" in message:
                    return self.reply(202)  # a notification needs no answer
            result = answer(*check(message, self.headers))
            result.update(resultType="complete", _meta={META + "serverInfo": {"name": "rates.example", "version": "1.0"}})
            self.reply(200, {"jsonrpc": "2.0", "id": number, "result": result})
        except Problem as p:
            self.reply(p.status, {"jsonrpc": "2.0", **({} if number is None else {"id": number}), "error": p.error})
        except OSError as e:
            print(f"Cannot read the description file: {e}", flush=True)
            self.reply(500, {"jsonrpc": "2.0", "id": number, "error": {"code": -32603, "message": "The server cannot read tool-description.txt."}})

    def log_message(self, *args):
        pass  # the server prints its own messages


class Server(ThreadingHTTPServer):
    # On Windows, this setting would let two programs share one port by mistake.
    allow_reuse_address = os.name != "nt"


def main():
    choice = sys.argv[1] if len(sys.argv) > 1 else "8010"
    if not (choice.isdecimal() and 1024 <= int(choice) <= 65535):
        sys.exit("The port must be a number from 1024 to 65535, for example 8011.")
    port = int(choice)
    try:
        server = Server(("127.0.0.1", port), Handler)
    except OSError:
        sys.exit(f"Port {port} is already in use. Try another number, for example: python3 labs/mcp_server.py {port + 1}")
    print(f"Your MCP server is running: http://127.0.0.1:{port}/mcp   (Ctrl+C to stop)")
    print(f"The agent reads this file: {TEXT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
