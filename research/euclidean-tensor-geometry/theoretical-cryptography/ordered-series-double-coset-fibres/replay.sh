#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
for f in verify_nonprimitive_strata.py verify_ordered_cosets.py verify_trace_support.py; do
  printf '%s\n' "$f" >>"$tmp"
  python3 -B "$f" >>"$tmp"
done
diff -u RESULTS.txt "$tmp"
cat "$tmp"
