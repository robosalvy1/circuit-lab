#!/usr/bin/env bash
# install-autosave-timer.sh — install a systemd *user* timer that runs scripts/autosave.sh
# every 10 minutes. This is the backstop that saves work from agents that do not run
# Claude Code hooks (e.g. Codex) and from humans editing files directly.
#
# Install:    scripts/install-autosave-timer.sh
# Status:     systemctl --user list-timers circuit-lab-autosave.timer
# Uninstall:  systemctl --user disable --now circuit-lab-autosave.timer
#             rm ~/.config/systemd/user/circuit-lab-autosave.{service,timer}

set -euo pipefail

REPO_ROOT="$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
mkdir -p "$UNIT_DIR"

cat >"$UNIT_DIR/circuit-lab-autosave.service" <<EOF
[Unit]
Description=Circuit Lab repo: commit and push all changes to GitHub

[Service]
Type=oneshot
ExecStart=$REPO_ROOT/scripts/autosave.sh timer
EOF

cat >"$UNIT_DIR/circuit-lab-autosave.timer" <<EOF
[Unit]
Description=Run Circuit Lab autosave every 10 minutes

[Timer]
OnBootSec=5min
OnUnitActiveSec=10min
Persistent=true

[Install]
WantedBy=timers.target
EOF

systemctl --user daemon-reload
systemctl --user enable --now circuit-lab-autosave.timer
systemctl --user list-timers circuit-lab-autosave.timer --no-pager
