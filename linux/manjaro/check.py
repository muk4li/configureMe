"""Read-only, offline comparison of a Manjaro preview. Never installs packages."""
import argparse
import json
import platform
import shutil
import subprocess
from pathlib import Path

CATALOG = json.loads(Path(__file__).with_name("catalog.json").read_text(encoding="utf-8"))
PACKAGES = {item["id"]: item["pacmanNames"] for item in CATALOG["packages"]}
TARGET = {"os": "manjaro", "architecture": "x86_64"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def read_preview(path):
    with open(path, "rb") as source:
        raw = source.read(2049)
    if len(raw) > 2048:
        raise ValueError("Preview too large")
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object)
    if not isinstance(data, dict) or set(data) != {
        "formatId", "schemaVersion", "executable", "catalogRevision", "target", "packageIds"
    }:
        raise ValueError("Unexpected preview fields")
    if (data["formatId"] != "configureme/manjaro-preview"
            or type(data["schemaVersion"]) is not int or data["schemaVersion"] != 1
            or data["executable"] is not False
            or data["catalogRevision"] != CATALOG["revision"]
            or data["target"] != TARGET):
        raise ValueError("Incompatible preview")
    ids = data["packageIds"]
    if (not isinstance(ids, list) or not ids or len(ids) > len(PACKAGES)
            or any(not isinstance(item, str) or item not in PACKAGES for item in ids)
            or ids != sorted(set(ids))):
        raise ValueError("Invalid package selection")
    return ids


def compare(ids, os_id, machine, query, which=shutil.which):
    if os_id != "manjaro" or machine != "x86_64":
        raise ValueError("Only Manjaro x86_64 is supported")
    installed = query()
    report = []
    for item in ids:
        matches = [{"package": name, "version": installed[name]}
                   for name in PACKAGES[item] if name in installed]
        if item == "vscode":
            state = "review-editor" if matches or which("code") else "not-detected"
        elif not PACKAGES[item]:
            state = "review-version-manager"
        else:
            state = "installed" if matches else "missing"
        report.append({"id": item, "state": state, "matches": matches})
    return report


def query_installed():
    result = subprocess.run(["pacman", "-Q"], check=True, capture_output=True,
                            text=True, timeout=30)
    packages = {}
    for line in result.stdout.splitlines():
        name, version = line.split(maxsplit=1)
        packages[name] = version
    return packages


def hardware():
    def read_label(name):
        try:
            return Path("/sys/class/dmi/id", name).read_text(encoding="utf-8").strip()[:120]
        except OSError:
            return None
    return {"manufacturer": read_label("sys_vendor"), "model": read_label("product_name"),
            "architecture": platform.machine(), "kernel": platform.release()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    args = parser.parse_args()
    try:
        ids = read_preview(args.plan)
        report = compare(ids, platform.freedesktop_os_release().get("ID"),
                         platform.machine(), query_installed)
        print(json.dumps({"mode": "read-only", "hardware": hardware(),
                          "packages": report}, indent=2))
    except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Preview check failed: {error.__class__.__name__}\n")


if __name__ == "__main__":
    main()
