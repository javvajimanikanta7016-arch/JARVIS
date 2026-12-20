"""Regression checks for the development server's security defaults.

These checks inspect the entry point without importing app.py, which initializes
JARVIS and its external dependencies at import time.
"""
import ast
from pathlib import Path
import unittest


class ApiSecurityDefaultsTest(unittest.TestCase):
    def test_development_server_is_loopback_only_and_debug_is_disabled(self):
        source = (Path(__file__).resolve().parents[1] / "app.py").read_text(
            encoding="utf-8"
        )
        tree = ast.parse(source)
        run_calls = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "app"
            and node.func.attr == "run"
        ]
        self.assertEqual(len(run_calls), 1)
        options = {item.arg: ast.literal_eval(item.value) for item in run_calls[0].keywords}
        self.assertEqual(options.get("host"), "127.0.0.1")
        self.assertIs(options.get("debug"), False)


if __name__ == "__main__":
    unittest.main()
