"""Interactive Manjaro setup from a preview selection. No browser authority."""
import argparse
import json
import os
import platform
import subprocess
import sys
from pathlib import Path

from check import PACKAGES, compare, read_preview, hardware
import node_setup
from verify_manifest import verify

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
    for directive in ("IgnorePkg", "IgnoreGroup"):
        value = subprocess.run([PACMAN_CONF, directive], check=True,
                               capture_output=True, text=True, timeout=10).stdout.strip()
        if value:
            raise ValueError(f"{directive} is configured; review full update manually")


def show(report):
    for item in report:
        versions = ", ".join(x["package"] + "=" + x["version"] for x in item["matches"])
        print(f"{item['id']}: {item['state']}" + (f" ({versions})" if versions else ""))


def finish(before, after, failed=(), planned=(), cancelled=False):
    old = {item["id"]: item["state"] for item in before}
    result = {"existing": [], "installed": [], "failed": [], "manual": [], "planned": []}
    for item in after:
        key = item["id"]
        if item["state"] == "installed":
            result["existing" if old[key] == "installed" else "installed"].append(item)
        elif key in failed:
            result["failed"].append(item)
        elif key in planned:
            result["planned"].append(item)
        else:
            result["manual"].append(item)
    result["cancelled"] = cancelled
    if "tailscale" in old:
        print("Tailscale manual activation after package installation:")
        print("  sudo systemctl enable --now tailscaled")
        print("  sudo tailscale up")
    if any(key in old for key in ("node-24", "node-26")):
        print('For ConfigureMe-managed Node versions (if installed):')
        print('  export NVM_DIR="$HOME/.local/share/configureme/nvm"')
        print('  . "$NVM_DIR/nvm.sh" --no-use')
        print('  nvm use 24  # or: nvm use 26')
        print("Existing shell configuration is unchanged.")
    if "python" in old:
        print("Python project environments: python -m venv .venv")
    if "docker" in old:
        print("Docker service and user/group permissions remain manual.")
    print("REPORT_JSON=" + json.dumps(result, sort_keys=True))
    return result


def setup(ids, os_id, machine, query, verify_repos, run, confirm, apply=False,
          node_probe=None, node_install=None):
    def inspect():
        report = compare(ids, os_id, machine, query)
        if node_probe is not None:
            nodes = node_probe(ids)
            for item in report:
                if item["id"] in nodes:
                    item.update(nodes[item["id"]])
        return report

    def missing_nodes(report):
        return [int(item["id"].split("-")[1]) for item in report
                if node_install is not None and item["id"] in {"node-24", "node-26"}
                and item["state"] == "missing"]

    before = inspect()
    show(before)
    missing = missing_packages(before)
    nodes = missing_nodes(before)
    planned = [item["id"] for item in before
               if item["state"] == "missing" and item["id"] not in MANUAL]
    planned += [f"node-{major}" for major in nodes]
    if nodes and "npm" in ids:
        planned.append("npm")
    command = [SUDO, PACMAN, "-Syu", "--needed", "--", *missing]
    if missing:
        print("Proposed command: " + " ".join(command))
        print("This refreshes package databases and may upgrade the whole system.")
    if nodes:
        print("Proposed user-level Node majors: " + ", ".join(map(str, nodes)) +
              " (npm included; pinned bundled nvm; no shell profile changes)")
    if not missing and not nodes:
        print("No automatic changes planned.")
        finish(before, before)
        return 0
    if not apply:
        print("Dry-run only; no changes made.")
        finish(before, before, planned=planned)
        return 0
    if missing:
        try:
            verify_repos()
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            print(f"Repository check failed: {error}")
            finish(before, before, failed=planned)
            return 1
    if not confirm():
        finish(before, before, planned=planned, cancelled=True)
        return 2
    current = inspect()
    if missing_packages(current) != missing or missing_nodes(current) != nodes:
        print("Installed state changed; rerun the preview.")
        finish(before, current, planned=planned, cancelled=True)
        return 2
    failed = []
    if missing and run(command) != 0:
        print("Pacman failed or was cancelled; inspect output before retrying.")
        after = inspect()
        finish(before, after, failed=planned)
        return 1
    after = inspect() if missing else current
    if missing_packages(after):
        finish(before, after, failed=planned)
        return 1
    for major in nodes:
        try:
            if not node_install(major):
                failed.append(f"node-{major}")
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            print(f"Node {major} failed: {error}")
            failed.append(f"node-{major}")
    if nodes:
        after = inspect()
        failed.extend(f"node-{major}" for major in missing_nodes(after))
        if failed and "npm" in ids:
            failed.append("npm")
    show(after)
    result = finish(before, after, failed=failed)
    return 1 if result["failed"] else 0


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
        root = Path(__file__).resolve().parent
        vendor = root / "vendor/nvm.sh"
        bundled = (root / "MANIFEST.json").exists()
        if bundled or vendor.exists() or (root / "plan.json").exists():
            verify(root)
        ids = read_preview(args.plan)
        os_id, machine = platform.freedesktop_os_release().get("ID"), platform.machine()
        if os_id != "manjaro" or machine != "x86_64":
            raise ValueError("Only Manjaro x86_64 is supported")
        print("HARDWARE_JSON=" + json.dumps(hardware(), sort_keys=True))
        return setup(ids, os_id, machine, installed_packages, check_repositories,
                     lambda command: subprocess.run(command, check=False).returncode,
                     lambda: input("Review above changes, full system upgrade if applicable? Type APPLY: ") == "APPLY",
                     args.apply, node_probe=node_setup.probe,
                     node_install=(lambda major: node_setup.install(major, vendor)) if bundled else None)
    except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as error:
        print(f"Setup stopped: {error}", file=sys.stderr)
        return 1
    except (KeyboardInterrupt, EOFError):
        print("Cancelled.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
