#!/usr/bin/env bash
# resource-manifest.sh — regenerate resources/MANIFEST.tsv (path, bytes, sha256) for every
# file under resources/, including git-ignored large files if present. Run after adding or
# replacing any resource so changes to source files are detectable.
#
# Usage: scripts/resource-manifest.sh

set -euo pipefail
REPO_ROOT="$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
cd "$REPO_ROOT"
{
  printf 'path\tbytes\tsha256\n'
  find resources -type f ! -name MANIFEST.tsv ! -name '*.part' -print0 | sort -z |
    while IFS= read -r -d '' f; do
      printf '%s\t%s\t%s\n' "$f" "$(stat -c %s -- "$f")" "$(sha256sum -- "$f" | cut -d' ' -f1)"
    done
} >resources/MANIFEST.tsv
echo "wrote resources/MANIFEST.tsv ($(($(wc -l <resources/MANIFEST.tsv) - 1)) files)"
