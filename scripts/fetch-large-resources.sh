#!/usr/bin/env bash
# fetch-large-resources.sh — download the official files that are too large for GitHub
# (>45 MB) and are therefore listed in .gitignore. Run once after cloning.
#
# Usage: scripts/fetch-large-resources.sh

set -euo pipefail

REPO_ROOT="$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
DEST="$REPO_ROOT/resources/official/training-slides"
BASE="https://www.soinc.org/sites/default/files/uploaded_files"

# local-name  remote-name
FILES=(
  "01-introduction-terms-ohms-law.ppt 1_CircuitLabSlides.Practice01.v3.ppt"
  "02-static-electricity-conductors-measurements.ppt 2_CircuitLabSlides.Practice02.v2.ppt"
)

for entry in "${FILES[@]}"; do
  read -r local remote <<<"$entry"
  if [ -s "$DEST/$local" ]; then
    echo "have   $local"
    continue
  fi
  echo "fetch  $local"
  curl -fsSL -A "Mozilla/5.0" -H "Cache-Control: no-cache" -o "$DEST/$local.part" "$BASE/$remote"
  mv "$DEST/$local.part" "$DEST/$local"
done
