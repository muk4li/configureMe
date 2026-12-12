import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("manjaro_manifest",
    Path(__file__).resolve().parents[2] / "linux/manjaro/verify_manifest.py")
MANIFEST = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MANIFEST)


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        files = {}
        for name in MANIFEST.FILES:
            path = self.root / name
            path.parent.mkdir(exist_ok=True, parents=True)
            data = name.encode()
            path.write_bytes(data)
            files[name] = hashlib.sha256(data).hexdigest()
        self.manifest = {"formatId": "configureme/manjaro-pilot-bundle",
                         "schemaVersion": 1, "sourceCommit": "a" * 40, "files": files}
        (self.root / "MANIFEST.json").write_text(json.dumps(self.manifest))

    def test_valid(self):
        self.assertEqual(MANIFEST.verify(self.root), "a" * 40)

    def test_modified_file(self):
        (self.root / "plan.json").write_text("different")
        with self.assertRaises(ValueError):
            MANIFEST.verify(self.root)

    def test_extra_file(self):
        (self.root / "extra.py").write_text("extra")
        with self.assertRaises(ValueError):
            MANIFEST.verify(self.root)

    def test_symlink(self):
        (self.root / "start.sh").unlink()
        (self.root / "start.sh").symlink_to(self.root / "check.py")
        with self.assertRaises(ValueError):
            MANIFEST.verify(self.root)

    def test_missing_manifest(self):
        (self.root / "MANIFEST.json").unlink()
        with self.assertRaises(ValueError):
            MANIFEST.verify(self.root)
