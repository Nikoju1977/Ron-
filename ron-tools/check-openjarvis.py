#!/usr/bin/env python3
"""Verify a local OpenJarvis API without printing credentials or model output."""
import argparse
import getpass
import json
import os
import sys
import urllib.request
import urllib.error

BASE = "http://127.0.0.1:8765"
ORIGIN = "https://nikoju1977.github.io"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def request(path, method="GET", headers=None, body=None, timeout=15):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    req = urllib.request.Request(BASE + path, method=method, headers=headers or {}, data=body)
    try:
        with opener.open(req, timeout=timeout) as response:
            return response.status, response.headers, response.read(1048577)
    except urllib.error.HTTPError as error:
        return error.code, error.headers, b""

def check(ok, label):
    print(("OK" if ok else "FAIL") + " " + label)
    if not ok:
        raise RuntimeError(label)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true", help="Run one real local completion only after checking that no cloud provider is enabled.")
    parser.add_argument("--model", default="")
    args = parser.parse_args()
    key = os.environ.get("OPENJARVIS_API_KEY") or getpass.getpass("OpenJarvis local API key: ")
    check(bool(key.strip()), "Local key supplied")
    status, _, _ = request("/v1/models")
    check(status in (401, 403), "Unauthenticated model catalogue denied")
    status, headers, _ = request("/v1/chat/completions", "OPTIONS", {
        "Origin": ORIGIN, "Access-Control-Request-Method": "POST",
        "Access-Control-Request-Headers": "authorization,content-type"
    })
    check(status in (200, 204) and headers.get("Access-Control-Allow-Origin") == ORIGIN,
          "RON CORS origin explicitly allowed")
    auth = {"Authorization": "Bearer " + key, "Origin": ORIGIN}
    status, headers, raw = request("/v1/models", headers=auth)
    check(status == 200 and headers.get("Access-Control-Allow-Origin") == ORIGIN,
          "Authenticated model catalogue accessible")
    models = json.loads(raw).get("data", [])
    ids = [m["id"] for m in models if isinstance(m, dict) and isinstance(m.get("id"), str)]
    check(bool(ids), "At least one model advertised")
    if not args.generate:
        print("Generation not attempted. Verify the local-only engine configuration before using --generate.")
        return
    check(bool(args.model) and args.model in ids, "Explicit installed model selected")
    body = json.dumps({"model": args.model, "messages": [{"role":"user","content":"Reply with the single word OK."}],
                       "stream":False,"max_tokens":32,"temperature":0}).encode()
    status, headers, raw = request("/v1/chat/completions", "POST",
        {**auth, "Content-Type":"application/json"}, body, timeout=120)
    check(status == 200, "Real completion HTTP response")
    result = json.loads(raw)
    content = result["choices"][0]["message"]["content"]
    check(isinstance(content, str) and bool(content.strip()), "Nonempty generated text")
    print("Completion received; semantic quality and local-only execution are not proven by this check.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("Validation stopped:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
