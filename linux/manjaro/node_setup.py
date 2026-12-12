"""Read-only Node/npm detection and isolated user-level installation."""
import os
import re
import shutil
import stat
import subprocess
from pathlib import Path

MAJORS = (24, 26)
NVM_VERSION = "0.41.0"


def manager_dir(home):
    return home / ".local/share/configureme/nvm"


def clean_env(home, path="/usr/bin:/bin"):
    return {"HOME": str(home), "PATH": path, "LANG": "C", "LC_ALL": "C"}


def version_pair(node, home):
    try:
        env = clean_env(home, str(node.parent) + ":/usr/bin:/bin")
        version = subprocess.run([str(node), "--version"], env=env, cwd=home,
                                 capture_output=True, text=True, timeout=10, check=True).stdout.strip()
        npm = subprocess.run([str(node.parent / "npm"), "--version"], env=env, cwd=home,
                             capture_output=True, text=True, timeout=10, check=True).stdout.strip()
        if re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", version) and re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:[-+][\w.-]+)?", npm):
            return {"package": "node/npm", "version": version + " / npm " + npm}
    except (OSError, subprocess.SubprocessError):
        pass
    return None


def candidates(home):
    current = shutil.which("node")
    if current:
        yield Path(current).absolute()
    for root in (home / ".nvm", home / ".config/nvm", manager_dir(home)):
        for path in sorted(root.glob("versions/node/v*/bin/node")):
            if re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", path.parents[1].name):
                yield path


def probe(ids, home=None, check=version_pair, paths=None):
    home = home or Path.home()
    found = {}
    for path in dict.fromkeys(candidates(home) if paths is None else paths):
        pair = check(path, home)
        if pair:
            major = int(pair["version"].split(".")[0][1:])
            found.setdefault(major, pair)
    result = {}
    wanted = [major for major in MAJORS if f"node-{major}" in ids]
    for major in wanted:
        pair = found.get(major)
        result[f"node-{major}"] = {"state": "installed" if pair else "missing",
                                  "matches": [pair] if pair else []}
    if "npm" in ids:
        matches = [found[m] for m in wanted if m in found] if wanted else list(found.values())
        ok = bool(matches) and (not wanted or len(matches) == len(wanted))
        result["npm"] = {"state": "installed" if ok else "review-version-manager",
                         "matches": matches}
    return result


def ensure_manager(vendor, home):
    root = manager_dir(home)
    if not vendor.is_file() or vendor.is_symlink():
        raise ValueError("Verified bundled nvm source unavailable")
    for folder in (home / ".local", home / ".local/share", root.parent, root):
        if folder.is_symlink():
            raise ValueError("Managed nvm path contains a symlink")
        folder.mkdir(mode=0o700, exist_ok=True)
        info = folder.stat()
        if info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) & 0o022:
            raise ValueError("Managed nvm path is not private to this user")
    target = root / "nvm.sh"
    data = vendor.read_bytes()
    if target.exists() or target.is_symlink():
        if target.is_symlink() or not target.is_file() or target.read_bytes() != data:
            raise ValueError("Existing managed nvm differs; manual review required")
    else:
        with target.open("xb") as output:
            output.write(data)
        target.chmod(0o600)
    if (root / "default-packages").exists() or (root / "default-packages").is_symlink():
        raise ValueError("Managed nvm contains custom default packages")
    if (root / ".cache").is_symlink():
        raise ValueError("Managed nvm cache is a symlink")
    return root


def install(major, vendor, home=None):
    if major not in MAJORS or os.geteuid() == 0:
        raise ValueError("Unsupported Node major or root user")
    home = home or Path.home()
    if probe([f"node-{major}"], home)[f"node-{major}"]["state"] == "installed":
        return True
    root = ensure_manager(vendor, home)
    if list((root / "versions/node").glob(f"v{major}.*")):
        raise ValueError("Existing incomplete managed Node version; manual review required")
    env = clean_env(home)
    env.update(NVM_DIR=str(root), NVM_NODEJS_ORG_MIRROR="https://nodejs.org/dist")
    script = 'source "$NVM_DIR/nvm.sh" --no-use || exit 1; ' \
             'test "$(nvm --version)" = "$1" || exit 1; ' \
             'nvm install -b "$2" --skip-default-packages --no-progress'
    result = subprocess.run(["/usr/bin/bash", "--noprofile", "--norc", "-c",
                             script, "configureme-nvm", NVM_VERSION, str(major)],
                            cwd=home, env=env, check=False)
    return result.returncode == 0 and probe([f"node-{major}"], home)[f"node-{major}"]["state"] == "installed"
