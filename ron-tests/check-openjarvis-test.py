import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("check_openjarvis", Path(__file__).resolve().parents[1] / "ron-tools" / "check-openjarvis.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class LiveCheckTests(unittest.TestCase):
    def simulate(self, argv, denied=401):
        calls = []
        def request(path, method="GET", headers=None, body=None, timeout=15):
            calls.append((path, method, headers or {}))
            if method == "OPTIONS":
                return 200, {"Access-Control-Allow-Origin": module.ORIGIN}, b""
            if not headers:
                return denied, {}, b""
            if method == "POST":
                return 200, {}, json.dumps({"choices":[{"message":{"content":"OK"}}]}).encode()
            return 200, {"Access-Control-Allow-Origin":module.ORIGIN}, b'{"data":[{"id":"local-model"}]}'
        out = io.StringIO()
        with patch.object(module, "request", request), patch.dict(os.environ, {"OPENJARVIS_API_KEY":"fixture-secret"}), patch("sys.argv", ["check"] + argv), contextlib.redirect_stdout(out):
            if denied != 401:
                with self.assertRaises(RuntimeError):
                    module.main()
            else:
                module.main()
        self.assertNotIn("fixture-secret", out.getvalue())
        return calls
    def test_preflight_has_no_generation(self):
        calls = self.simulate([])
        self.assertEqual(len(calls), 3)
        self.assertFalse(any(c[1] == "POST" for c in calls))
    def test_generation_is_opt_in(self):
        calls = self.simulate(["--generate", "--model", "local-model"])
        self.assertEqual(sum(c[1] == "POST" for c in calls), 1)
    def test_unauthenticated_endpoint_blocks(self):
        self.assertEqual(len(self.simulate([], denied=200)), 1)

if __name__ == "__main__":
    unittest.main()
