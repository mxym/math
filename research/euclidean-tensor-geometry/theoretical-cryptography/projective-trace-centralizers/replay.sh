#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 -B check_projective_cuts.py
python3 -B check_centralizers.py
