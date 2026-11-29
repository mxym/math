#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 -B verify_heap.py
python3 -B verify_gcd.py
