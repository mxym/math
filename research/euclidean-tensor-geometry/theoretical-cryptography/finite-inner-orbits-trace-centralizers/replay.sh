#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
temp=$(mktemp)
trap 'rm -f "$temp"' EXIT
for f in verify_commutator_ranks.py verify_multiplier_strata.py verify_primitive_pbw.py verify_table_partitions.py; do
  printf '%s\n' "$f" >>"$temp"
  python3 -B "$f" >>"$temp"
done
diff -u RESULTS.txt "$temp"
cat "$temp"
