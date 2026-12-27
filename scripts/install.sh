#!/usr/bin/env sh
# Install the HiTechCloud power and the read-only reviewer agent into Kiro CLI.
# Usage: sh scripts/install.sh   (run from a checkout of hitechcloud-kiro)
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
if ! command -v kiro-cli >/dev/null 2>&1; then
  echo "Kiro CLI not found. Install it first: https://kiro.dev/docs/cli/installation/" >&2
  exit 1
fi
kiro-cli powers install "$root/power"
mkdir -p "$HOME/.kiro/agents"
cp "$root/kiro-cli/agents/hitechcloud-reviewer.json" "$HOME/.kiro/agents/"
echo
echo "Done. In Kiro run /mcp, select hitechcloud and sign in with HiTechCloud ID."
echo "Read-only review: kiro-cli chat --agent hitechcloud-reviewer"
