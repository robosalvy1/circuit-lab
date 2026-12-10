#!/usr/bin/env bash
# pdf-to-text.sh — extract plain text from a PDF with Ghostscript (the only PDF tool
# installed on this machine; there is no pdftotext, pypdf, or pip).
#
# Usage: scripts/pdf-to-text.sh input.pdf [output.txt]
#   Output defaults to stdout. Extraction is lossy: diagrams, equations and some
#   spacing are lost. Always check the PDF itself (the Read tool renders PDF pages)
#   before trusting a number from the text.

set -euo pipefail
in="${1:?usage: pdf-to-text.sh input.pdf [output.txt]}"
out="${2:--}"
if [ "$out" = "-" ]; then
  gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=- "$in" 2>/dev/null
else
  gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile="$out" "$in" 2>/dev/null
fi
