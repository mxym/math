from hashlib import sha256
from pathlib import Path
import subprocess
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
assert __debug__
for line in (HERE/'SOURCE-SHA256SUMS.txt').read_text().splitlines():
 h,n=line.split(maxsplit=1)
 actual=sha256((ROOT/n).read_bytes()).hexdigest()
 assert actual==h,(n,actual,h)
D=[
 ('sidon12-size77-m45-nonradical-r4R-no-A-rank2-repro','verify.py'),
 ('sidon12-size77-m45-nonradical-r4R-no-A-rank2-repro','A-WEIGHT-verify.py'),
 ('sidon12-size77-m45-nonradical-r4R-no-A4E-repro','verify.py'),
 ('sidon12-size77-m45-nonradical-double-r4R-coarse-repro','coverage.py'),
 ('sidon12-size77-m45-nonradical-r4R-no-disjoint-A6E-repro','verify.py'),
 ('sidon12-size77-m45-nonradical-r4R-no-disjoint-A6R-repro','verify.py'),
]
for directory,script in D:
 print('REPLAY',directory,script,flush=True)
 subprocess.run([sys.executable,script],cwd=ROOT/directory,check=True)
print('M45_NONRADICAL_B4R_INNER_RANK_CHAIN_EXACT',len(D),flush=True)
