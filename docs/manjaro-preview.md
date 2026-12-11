# Manjaro workstation preview (CM-046)

2026-12-11. Scope: anonymous local planning, no executable download, no system mutation. The Ubuntu Linux Plan v1 and Windows setup contracts remain unchanged.

Open /manjaro from the public start page; select Minimal, Standard or Developer workstation and change checkboxes. Session-local selections are not accounts. The server validates known IDs and exports a distinct, non-executable JSON preview. Catalog candidates are not a verified Manjaro package source matrix.

From a reviewed checkout, on Manjaro x86_64 as an ordinary user:

```bash
python3 linux/manjaro/check.py --plan ~/Downloads/configureme-manjaro-preview.json
```

The check queries installed Pacman packages without updating databases, detects an existing Code-family editor without replacing it, and prints manufacturer, model, architecture, kernel and selected-package comparison to stdout. It does not collect hostnames, usernames, serial numbers, MAC/IP addresses or credentials, or upload anything. Review the report before sharing. A package not detected is not proof that no alternative installation exists. Tailscale package detection is not enrollment or login.

Developer workstation includes Python/pip, Git, GitHub CLI, Node.js 24 and 26, npm, Tailscale, editor, Docker/Compose and common terminal tools. For Node, prefer parallel user-level versions using a reviewed version manager (candidate nvm); no global Node overwrite, no curl-to-shell bootstrap. The preview intentionally marks Node/npm as manual review until real version detection and installation trust are implemented. VS Code vs Code OSS must be distinguished in later verification; existing editor installation is not overwritten. Docker service/group, VPN login and AUR remain separate.

ASUS Manjaro laptop is the intended first physical acceptance device; exact model, architecture and installed state remain unverified. No device-specific data is published by this feature.

Next: validate package availability on the target Manjaro branch, implement a local dry-run adapter, then explicit local apply after trust and package-update policy review. No partial upgrades, no automated AUR, no public executable release without CM-001/CM-024. See [product roadmap](../ROADMAP.md).
