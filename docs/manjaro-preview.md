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

## Local setup candidate (CM-047, review/target acceptance pending)

Use the source checkout from a reviewed commit, never an executable downloaded from the anonymous portal. On the Manjaro laptop as an ordinary user:

```bash
python3 linux/manjaro/local_setup.py --plan ~/Downloads/configureme-manjaro-preview.json
```

This dry-run only reads the local package database. Before applying, review Manjaro stable-update announcements, ensure a current backup and AC power. If the printed transaction is acceptable:

```bash
python3 linux/manjaro/local_setup.py --plan ~/Downloads/configureme-manjaro-preview.json --apply
```

Type APPLY and review Pacman's own interactive transaction prompts. The tool uses `sudo pacman -Syu --needed` only for missing catalog packages. This can update the whole system and prompt about replacements; decline unexpected changes. It never uses --noconfirm, adds repositories, changes signing policy, explicitly removes packages, activates services or changes Docker groups. Only standard configured repository names core/extra/(optional) multilib are accepted; their actual URLs, trust configuration and target branch must be reviewed by the operator. Availability may vary by branch. No missing Pacman packages means no transaction. A second dry-run should report no missing Pacman packages after success. No guarantee of rollback.

Node/npm and VS Code remain explicitly manual. If a trusted nvm installation is already available in your ordinary shell:

```bash
nvm install 24
nvm install 26
nvm alias default 24
nvm use 24
node --version
npm --version
nvm exec 26 node --version
nvm exec 26 npm --version
```

If nvm is absent, review the [official nvm documentation](https://github.com/nvm-sh/nvm) first. Do not use sudo for nvm/npm. Tailscale service activation and login remain separate operator actions.

No real target installation is verified yet. Public executable releases remain blocked by CM-001/CM-024. See [product roadmap](../ROADMAP.md).

## Owner pilot follow-up

See [Manjaro pilot](manjaro-pilot.md) for the current bundle, Node runner, verification and deployment instructions. Earlier manual-only notes above describe the previous candidate.
