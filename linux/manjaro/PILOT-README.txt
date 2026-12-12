ConfigureMe Manjaro x86_64 owner pilot
Before extraction, verify the detached archive signature using the owner's public
key received independently of the website, and compare the approved SHA-256.
Do not run an unsigned or unverified archive. MANIFEST.json checks consistency,
not authenticity. Use a new private directory. Do not edit bundled files.

Default Developer plan: bash start.sh
Custom plan: bash start.sh --plan /absolute/path/to/configureme-manjaro-preview.json
Dry-run by default; to apply append --apply and type APPLY after review.
Run as ordinary user; sudo is used only for the interactive Pacman transaction.
Pacman can upgrade the whole system. Review stable update notices, backup and AC
power first. Never approve unexpected replacements or partial upgrades.
Node versions are installed in an isolated user-level nvm directory only if absent.
No shell rc files, Docker groups, AUR or credentials are changed.
VS Code if missing remains manual. See output REPORT_JSON for remaining work.
Tailscale: manually run sudo systemctl enable --now tailscaled
then sudo tailscale up. No enrollment credentials are bundled.
