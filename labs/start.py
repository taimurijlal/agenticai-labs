"""Start the lab with a real AI model (for the real model parts of all labs).

Run this in the main folder of the repo (on Windows, write python instead of python3):

      python3 labs/start.py
      python3 labs/start.py 8001     (if port 8000 is already in use)

The page is only available on this computer. Press Ctrl+C to stop.
"""
import json
import os
import sys
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MODELS = {"qwen3.5:4b": "standard", "llama3.2": "for small computers"}
PAGE = Path(__file__).resolve().parent / "omnitech-lab.html"


def check_ollama():
    """Say what is missing, but start the page anyway: it can connect later."""
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3) as reply:
            names = [m["name"] for m in json.load(reply)["models"]]
    except (OSError, ValueError, KeyError):
        print("Ollama is not running. Open the Ollama app, then choose 'Real model' on the page.")
        return
    found = [m for m in MODELS if m in names or m + ":latest" in names]
    if found:
        print("Ollama is running. Installed for this lab: " + ", ".join(f"{m} ({MODELS[m]})" for m in found))
    else:
        print("The model is missing. Run this command:  ollama pull " + next(iter(MODELS)))


class Handler(BaseHTTPRequestHandler):
    """Serves one file only: the lab page."""

    def do_GET(self):
        if self.path.split("?")[0] not in ("/", "/omnitech-lab.html"):
            return self.send_error(404)
        data = PAGE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass  # keep the terminal quiet


class Server(ThreadingHTTPServer):
    # On Windows, this setting would let two programs share one port by mistake.
    allow_reuse_address = os.name != "nt"


def main():
    choice = sys.argv[1] if len(sys.argv) > 1 else "8000"
    if not (choice.isdecimal() and 1024 <= int(choice) <= 65535):
        sys.exit("The port must be a number from 1024 to 65535, for example 8001.")
    port = int(choice)
    try:
        server = Server(("127.0.0.1", port), Handler)
    except OSError:
        sys.exit(f"Port {port} is already in use. Try another number, for example: python3 labs/start.py {port + 1}")
    check_ollama()
    url = f"http://127.0.0.1:{port}/"
    print(f"Open {url}   (Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
