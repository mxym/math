#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
python3 -B check.py >run.txt
cmp run.txt expected.txt
cat run.txt
