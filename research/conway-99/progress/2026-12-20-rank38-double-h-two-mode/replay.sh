#!/bin/sh
set -eu
# Run in a writable copy of this directory. Argument points to the earlier 18-site
# inventory with export.py, det.py and the already-regenerated inventory.tsv.
wing18=${1:?provide the absolute path to the 18-site inventory}
: "${CXX:=c++}"
export OPENBLAS_NUM_THREADS=1
python3 prepare.py "$wing18"
"$CXX" -O3 -std=c++17 moments.cpp -o moments
./moments moment.bin < instance.txt
"$CXX" -O3 -std=c++17 orbits.cpp -o orbits
./orbits > orbits.txt
"$CXX" -O3 -std=c++17 prices.cpp -o prices
./prices orbits.txt 2048 0 1 76829 < instance.txt > prices.txt
python3 root_codes.py unpack
"$CXX" -O3 -std=c++17 links.cpp -o links
python3 census.py
python3 replay_certificates.py
