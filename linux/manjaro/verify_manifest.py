"""Internal consistency only. Authenticate the archive externally BEFORE extraction."""
import hashlib
import json
import re
from pathlib import Path

FILES = {"check.py", "local_setup.py", "node_setup.py", "verify_manifest.py",
         "catalog.json", "plan.json", "start.sh", "README.txt",
         "vendor/nvm.sh", "vendor/LICENSE.md"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate manifest key")
        result[key] = value
    return result


def verify(root):
    root = Path(root)
    manifest_path = root / "MANIFEST.json"
    if manifest_path.is_symlink() or not manifest_path.is_file() or manifest_path.stat().st_size > 8192:
        raise ValueError("Missing or invalid manifest")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if (not isinstance(manifest, dict) or set(manifest) != {"formatId", "schemaVersion", "sourceCommit", "files"}
            or manifest["formatId"] != "configureme/manjaro-pilot-bundle"
            or type(manifest["schemaVersion"]) is not int or manifest["schemaVersion"] != 1
            or not isinstance(manifest["sourceCommit"], str)
            or not re.fullmatch("[0-9a-f]{40}", manifest["sourceCommit"])
            or not isinstance(manifest["files"], dict) or set(manifest["files"]) != FILES):
        raise ValueError("Invalid manifest")
    vendor = root / "vendor"
    if vendor.is_symlink() or not vendor.is_dir():
        raise ValueError("Invalid vendor directory")
    for name in FILES:
        path = root / name
        digest = manifest["files"][name]
        if (path.is_symlink() or not path.is_file() or path.stat().st_size > 2_000_000
                or not isinstance(digest, str)
                or hashlib.sha256(path.read_bytes()).hexdigest() != digest):
            raise ValueError("Bundle file mismatch: " + name)
    allowed = FILES | {"MANIFEST.json", "vendor"}
    for path in root.rglob("*"):
        name = path.relative_to(root).as_posix()
        if path.is_symlink() or name not in allowed:
            raise ValueError("Unexpected bundle entry: " + name)
    return manifest["sourceCommit"]


if __name__ == "__main__":
    import sys
    try:
        print("Manifest verified: " + verify(Path(__file__).resolve().parent))
    except (OSError, ValueError, RecursionError) as error:
        sys.exit("Manifest rejected: " + str(error))
