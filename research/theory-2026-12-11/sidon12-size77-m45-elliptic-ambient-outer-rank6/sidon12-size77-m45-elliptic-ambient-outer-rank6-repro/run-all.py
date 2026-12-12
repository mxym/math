from hashlib import sha256
from pathlib import Path
import subprocess
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
assert __debug__
for line in (HERE/'MASTER-SHA256SUMS.txt').read_text().splitlines():
 h,p=line.split(maxsplit=1)
 v=sha256((ROOT/p).read_bytes()).hexdigest()
 assert h==v,(p,v,h)
dirs=["sidon12-size77-m45-nonradical-exterior-B32-rank4H-repro","sidon12-size77-m45-nonradical-B32-rank4E-relative-repro","sidon12-size77-m45-nonradical-B32-rank4E-closed-repro","sidon12-size77-m45-nonradical-B4R-A6-no-full-containment-repro","sidon12-size77-m45-nonradical-B4R-A6-no-elliptic-ambient-repro","sidon12-size77-m45-nonradical-B4R-high-inner-no-elliptic-ambient-repro","sidon12-size77-m45-nonradical-rank2-epsilon1-mixed-repro"]
for d in dirs:
 print('REPLAY',d,flush=True)
 subprocess.run([sys.executable,'verify.py'],cwd=ROOT/d,check=True)
print('M45_ELLIPTIC_AMBIENT_OUTER_RANK6_COMPONENTS',len(dirs),flush=True)
