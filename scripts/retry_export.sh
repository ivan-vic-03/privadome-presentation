#!/usr/bin/env bash
# Run a PDF export until scripts/check_pdf.py accepts the file, at most 3 times.
# Usage: scripts/retry_export.sh FILE.pdf COMMAND [ARG...]
set -euo pipefail
pdf=$1
shift
for attempt in 1 2 3; do
  "$@"
  if python3 scripts/check_pdf.py "$pdf"; then
    exit 0
  fi
  echo "attempt $attempt: $pdf looks blank" >&2
done
exit 1
