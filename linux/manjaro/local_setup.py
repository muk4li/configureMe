"""Local, interactive Manjaro setup from a preview selection. No browser authority."""
import argparse
import json
import os
import platform
import subprocess
import sys
from pathlib import Path

from check import PACKAGES, compare, read_preview

PACMAN = "/usr/bin/pacman"
SUDO = "/usr/bin/sudo"
PACMAN_CONF = "/usr/bin/pacman-conf"
MANUAL = {"vscode", "node-24", "node-26", "npm"}
KNOWN_REPOS = {"core", "extra", "multilib"}


def installed_packages():
    result = subprocess.run([PACMAN, "-Q"], check=True, capture_output=True,
                            text=True, timeout=30)
    return dict(line.split(maxsplit=1) for line in result.stdout.splitlines())


def missing_packages(report):
    result = []
    for item in report:
        if item["id"] not in MANUAL and item["state"] == "missing":
            names = PACKAGES[item["id"]]
            if len(names) != 1:
                raise ValueError("Ambiguous package mapping")
            result.append(names[0])
    return sorted(set(result))


def check_repositories():
    result = subprocess.run([PACMAN_CONF, "--repo-list"], check=True,
                            capture_output=True, text=True, timeout=10)
    repos = set(result.stdout.split())
    if not {"core", "extra"} <= repos or not repos <= KNOWN_REPOS:
        raise ValueError("Unexpected configured repositories; review manually")


def show(report):
    for item in report:
        versions = ", ".join(x["package"] + "=" + x["version"] for x in item["matches"])
        print(f"{item['id']}: {item['state']}" + (f" ({versions})" if versions else ""))
    manual = [item["id"] for item in report if item["id"] in MANUAL]
    if manual:
        print("Manual review required: " + ", ".join(manual))


def setup(ids, os_id, machine, query, verify_repos, run, confirm, apply=False):
    report = compare(ids, os_id, machine, query)
    show(report)
    missing = missing_packages(report)
    if not missing:
        print("No missing Pacman packages; no changes made.")
        return 0
    command = [SUDO, PACMAN, "-Syu", "--needed", "--", *missing]
    print("Proposed command: " + " ".join(command))
    print("This refreshes package databases and may upgrade the whole system.")
    if not apply:
        print("Dry-run only; no changes made.")
        return 0
    verify_repos()
    if not confirm():
        print("Cancelled; no changes made.")
        return 2
    # Recheck after the user's review; do not silently apply a changed selection.
    current = compare(ids, os_id, machine, query)
    if missing_packages(current) != missing:
        print("Installed state changed; rerun the preview.")
        return 2
    if run(command) != 0:
        print("Pacman failed or was cancelled; inspect output before retrying.")
        return 1
    after = compare(ids, os_id, machine, query)
    show(after)
    if missing_packages(after):
        print("Verification failed: selected Pacman packages still missing.")
        return 1
    print("Selected Pacman packages verified. Manual items remain separate.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if os.geteuid() == 0:
        parser.exit(2, "Run this tool as your ordinary user, not sudo/root.\n")
    if args.apply and not (sys.stdin.isatty() and sys.stdout.isatty()):
        parser.exit(2, "Apply requires an interactive terminal.\n")
    try:
        ids = read_preview(args.plan)
        return setup(ids, platform.freedesktop_os_release().get("ID"), platform.machine(),
                     installed_packages, check_repositories,
                     lambda command: subprocess.run(command, check=False).returncode,
                     lambda: input("Review full system upgrade and install? Type APPLY: ") == "APPLY",
                     args.apply)
    except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as error:
        print(f"Setup stopped: {error}", file=sys.stderr)
        return 1
    except (KeyboardInterrupt, EOFError):
        print("Cancelled.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
