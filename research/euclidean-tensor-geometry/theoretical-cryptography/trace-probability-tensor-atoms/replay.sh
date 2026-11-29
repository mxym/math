#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 -B check_cut_lattice.py
python3 -B check_parity_and_levi.py
