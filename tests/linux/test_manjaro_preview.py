import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("manjaro_check",
    Path(__file__).resolve().parents[2] / "linux/manjaro/check.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


class ManjaroPreviewTests(unittest.TestCase):
    def plan(self, **overrides):
        return {"formatId": "configureme/manjaro-preview", "schemaVersion": 1,
                "executable": False, "catalogRevision": "manjaro-preview-v1",
                "target": {"os": "manjaro", "architecture": "x86_64"},
                "packageIds": ["firefox", "git"], **overrides}

    def parse(self, value):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "preview.json"
            path.write_text(json.dumps(value), encoding="utf-8")
            return CHECK.read_preview(path)

    def test_valid(self):
        self.assertEqual(self.parse(self.plan()), ["firefox", "git"])

    def test_rejects_untrusted_inputs(self):
        for value in [self.plan(executable=True), self.plan(command="pacman"),
                      self.plan(packageIds=["unknown"]), self.plan(packageIds=["git", "git"]),
                      self.plan(packageIds=["git", "firefox"]), self.plan(schemaVersion=True),
                      self.plan(catalogRevision="other"), self.plan(packageIds=[])]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.parse(value)

    def test_wrong_platform_never_queries(self):
        def query():
            self.fail("must not query")
        with self.assertRaises(ValueError):
            CHECK.compare(["git"], "arch", "x86_64", query)
        with self.assertRaises(ValueError):
            CHECK.compare(["git"], "manjaro", "aarch64", query)

    def test_installed_missing_and_manual(self):
        result = CHECK.compare(["git", "node-24", "node-26", "npm", "tailscale", "vscode"],
            "manjaro", "x86_64", lambda: {"git": "2.0", "code": "1.0"}, lambda _: None)
        self.assertEqual([x["state"] for x in result],
            ["installed", "review-version-manager", "review-version-manager", "review-version-manager",
             "missing", "review-editor"])
        self.assertEqual(result[0]["matches"][0]["version"], "2.0")

    def test_profile_catalog_references(self):
        for profile in CHECK.CATALOG["profiles"]:
            self.assertTrue(set(profile["packageIds"]) <= set(CHECK.PACKAGES))
        developer = CHECK.CATALOG["profiles"][2]["packageIds"]
        self.assertTrue({"python", "node-24", "node-26", "npm", "tailscale", "vscode"} <= set(developer))
