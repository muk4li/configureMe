# Manjaro owner deployment pilot (CM-046/047/048)

Owner order 2026-12-12. This is a private trust pilot with public anonymous planning, not general public executable release. CM-001/024 remain open. No VPS/DNS/other repository changes here. Real signing, deployment and laptop acceptance are separate from synthetic CI.

## Build and independent owner verification

On a trusted owner workstation use a clean reviewed checkout of the exact approved ConfigureMe commit. Fetch upstream nvm from its official repository separately. The signed tag v0.41.0 resolves to commit 4e8758a801eea9479b32a904f31093e410ddaba4 (GitHub tag object 43d410caa64ba7928cef750e31fccbf5790c210c, GitHub verification valid). Independently verify the tag against the approved upstream key before production signing. The builder checks immutable commit and blob IDs for nvm.sh/LICENSE.md; no runtime remote manager bootstrap.

```bash
git clone https://github.com/nvm-sh/nvm.git /tmp/configureme-nvm-upstream
git -C /tmp/configureme-nvm-upstream verify-tag v0.41.0
git -C /tmp/configureme-nvm-upstream rev-list -n 1 v0.41.0
python3 scripts/build-manjaro-pilot.py --source-commit "$(git rev-parse HEAD)" \
  --nvm-checkout /tmp/configureme-nvm-upstream --output /tmp/configureme-pilot
```

Sign the entire compressed archive on the trusted workstation with an owner-controlled SSH signing key, never the web server or PR CI:

```bash
cd /tmp/configureme-pilot
ssh-keygen -Y sign -f /path/to/owner-signing-key -n configureme-manjaro-pilot configureme-manjaro-pilot-v1.tar.gz
sha256sum configureme-manjaro-pilot-v1.tar.gz
```

Owner supplies the trusted public key (allowed_signers line: configureme-owner ssh-ed25519 ...) and approved archive SHA-256 / source commit to the laptop by an independent trusted channel. The site cannot supply its own trust anchor. Signatures from CI use ephemeral synthetic keys only and are never published. Keep executable files outside the public webroot until CM-001/024 and owner approval; transfer the archive/signature to the owner via the verified separate pilot channel first. Archive contains signed default Developer plan; custom JSON is intentionally untrusted, strictly validated and reviewed locally. There is no signing of arbitrary browser choices.

## Laptop (ordinary user)

Obtain both files via the owner-approved channel (public links only after release approval). Before extracting, compare SHA-256 with the independently approved value, then verify using the independently received allowed_signers file:

```bash
cd ~/Downloads
sha256sum configureme-manjaro-pilot-v1.tar.gz
ssh-keygen -Y verify -f /path/to/independent-allowed-signers \
  -I configureme-owner -n configureme-manjaro-pilot \
  -s configureme-manjaro-pilot-v1.tar.gz.sig < configureme-manjaro-pilot-v1.tar.gz
```

Only after both match, extract in a new private directory, check MANIFEST.json sourceCommit against the approved commit, then dry-run:

```bash
workdir=$(mktemp -d)
tar -xzf configureme-manjaro-pilot-v1.tar.gz -C "$workdir"
cd "$workdir/configureme-manjaro"
bash start.sh
# Or with individually selected JSON downloaded from /manjaro:
bash start.sh --plan "$HOME/Downloads/configureme-manjaro-preview.json"
```

After reviewing full system upgrade if required, backup and Manjaro update notices, repeat the same command with --apply (default plan: bash start.sh --plan plan.json --apply). Type APPLY then review Pacman's own prompts. Never sudo the start script. A second dry-run should plan no additional automatic changes. Save REPORT_JSON locally; manual items remain separate. Tailscale login manual: sudo systemctl enable --now tailscaled; sudo tailscale up.

Node: existing active or standard nvm-managed major versions with functional sibling npm are preserved. Missing majors install under ~/.local/share/configureme/nvm using bundled nvm v0.41.0 and fixed official nodejs.org mirror; nvm validates upstream checksums. No automatic shell rc editing, no AUR, no npm global changes. Independent Node release signature verification is not implemented; review vendor trust before public release. Python project isolation uses python -m venv .venv, plus pipx candidate. VS Code missing is manual, found Code-family editor retained. Docker daemon/group changes manual. Manjaro branch package availability and real installation still need target test; repo names/IgnorePkg checked but operator must review actual mirrors/signature policy. Full upgrade may update existing packages, not guaranteed rollback.

## Deployment handoff (myCloud-Lab agent)

Build on trusted clean exact commit, no private profiles in context. Default image has no downloadable executable artifacts. **Only after release-gate approval** stage exact signed archive and signature into manjaro-downloads/ before Docker build. Never stage signing keys, allowed_signers or real inventory. Only the two fixed artifact names can be served; the app returns 404 unless the explicit publish flag is 1 and both files exist. Never stage unapproved artifacts. The flag is not an authenticity check.

```bash
docker build --label org.opencontainers.image.revision="$(git rev-parse HEAD)" -t configureme:$(git rev-parse HEAD) .
# Use the reviewed image digest (or immutable local image ID) as CONFIGUREME_IMAGE.
CONFIGUREME_IMAGE=sha256:<approved-image-id> docker compose -f compose.pilot.yaml config
CONFIGUREME_IMAGE=sha256:<approved-image-id> docker compose -f compose.pilot.yaml up -d --no-build
```

No exposed host port, external pre-created dnet_rproxy_configureme shared solely with Caddy, service configureme:3000, HOSTNAME=0.0.0.0, APP_URL=https://configureme.htbui.de. Non-root image, read-only, tmpfs, no-new-privileges. No OAuth, DB, token or mounted profile directory. Optional CONFIGUREME_MANJARO_PILOT_PUBLISHED=1 only for approved signed artifact image; default 0. /api/health internal. Caddy redirect / to /manjaro or allow only /manjaro, /api/public/manjaro, /_next/static/*, /icon.svg and (after release) the two exact /downloads/manjaro/configureme-manjaro-pilot-v1.tar.gz[.sig] paths. For /manjaro Next.js navigation/RSC uses same path and query; preserve request headers. Keep /api/health private if possible, otherwise explicit exact route. Deny /api/auth/*, /api/profiles, /api/bootstrap, /api/local/*, /linux, /dashboard, /api/public/plan, all other paths; the Windows link may be omitted by proxy or redirects / to Manjaro. TLS and resource limits at proxy; validate actual routing/negative paths externally. No secret env required.

## Acceptance

Web/Python/Windows CI; Compose smoke; new signed-fixture workflow tests deterministic archives, correct/wrong key, altered archive, tampered manifest and real container download with test-only keys. New CI pending at implementation time. Prior 90bd89e: Linux/Windows/container passed; Windows web test timed out (existing cross-language test; targeted timeout raised), npm reported 8 vulnerabilities incl. 1 critical (runtime impact not established; audit before public exposure). CM-001/024 not closed. No actual VPS changes, owner signature, Manjaro apply or hardware acceptance yet.
