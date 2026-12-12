"""Build the owner pilot from immutable Git objects; no signing keys or network."""
import argparse
import gzip
import hashlib
import io
import json
import re
import subprocess
import tarfile
from pathlib import Path

NVM_COMMIT = "4e8758a801eea9479b32a904f31093e410ddaba4"
NVM_BLOBS = {"nvm.sh": "ffc1941eb2469fba510c69e3d4317161a078d45b",
             "LICENSE.md": "54a112f38dbad066c5558e51d0c3014403f46da7"}
NAME = "configureme-manjaro-pilot-v1.tar.gz"
SOURCE_FILES = ("check.py", "local_setup.py", "node_setup.py", "verify_manifest.py",
                "catalog.json", "start.sh")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], timeout=30)


def json_bytes(data):
    return (json.dumps(data, sort_keys=True, indent=2) + "\n").encode()


def archive_bytes(source, commit, nvm):
    if not re.fullmatch("[0-9a-f]{40}", commit) or git(source, "rev-parse", commit).decode().strip() != commit:
        raise ValueError("An exact source commit is required")
    if git(nvm, "rev-parse", NVM_COMMIT).decode().strip() != NVM_COMMIT:
        raise ValueError("Pinned nvm commit unavailable")
    files = {name: git(source, "show", f"{commit}:linux/manjaro/{name}") for name in SOURCE_FILES}
    files["README.txt"] = git(source, "show", f"{commit}:linux/manjaro/PILOT-README.txt")
    for name, blob in NVM_BLOBS.items():
        actual = git(nvm, "rev-parse", f"{NVM_COMMIT}:{name}").decode().strip()
        if actual != blob:
            raise ValueError("Unexpected nvm blob")
        files["vendor/" + name] = git(nvm, "cat-file", "blob", blob)
    catalog = json.loads(files["catalog.json"])
    developer = next(profile for profile in catalog["profiles"] if profile["id"] == "developer")
    files["plan.json"] = json_bytes({
        "formatId": "configureme/manjaro-preview", "schemaVersion": 1, "executable": False,
        "catalogRevision": catalog["revision"], "target": {"os": "manjaro", "architecture": "x86_64"},
        "packageIds": sorted(developer["packageIds"]),
    })
    files["MANIFEST.json"] = json_bytes({
        "formatId": "configureme/manjaro-pilot-bundle", "schemaVersion": 1, "sourceCommit": commit,
        "files": {name: hashlib.sha256(data).hexdigest() for name, data in files.items()},
    })
    raw = io.BytesIO()
    with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0, filename="") as zipped:
        with tarfile.open(fileobj=zipped, mode="w", format=tarfile.USTAR_FORMAT) as tar:
            for name, data in sorted(files.items()):
                entry = tarfile.TarInfo("configureme-manjaro/" + name)
                entry.size = len(data)
                entry.mode = 0o700 if name == "start.sh" else 0o600
                entry.mtime = 0
                tar.addfile(entry, io.BytesIO(data))
    return raw.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--nvm-checkout", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1]
    result = archive_bytes(source, args.source_commit, args.nvm_checkout)
    args.output.mkdir(parents=True, exist_ok=True)
    path = args.output / NAME
    with path.open("xb") as output:
        output.write(result)
    print(hashlib.sha256(result).hexdigest() + "  " + str(path))


if __name__ == "__main__":
    main()
