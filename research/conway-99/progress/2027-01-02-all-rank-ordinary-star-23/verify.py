from pathlib import Path
from hashlib import sha256
import subprocess,sys
p=Path(__file__).resolve().parent.parent/'2026-12-28-rank38-ordinary-016-cap142'
for fn,dig in [('verify.py','c9f46fda76ce1a04a6dd8497e9d01a5976196d50d7edb4b80a6fa25fab7bb8e5'),('stars.cpp','5afd18c842304cd30702b908e03f72d347edff38c42eda590b43cf0348a2f24c'),('replay.txt','c7fe8e850b8d8464b4a976cc5b672d068a8e234b69bd2d3cea5514e630a2e589')]:
 assert sha256((p/fn).read_bytes()).hexdigest()==dig
out=subprocess.check_output([sys.executable,'-IBu',str(p/'verify.py')])
assert out==(p/'replay.txt').read_bytes()
assert (99*23-9)//16==141
print(out.decode(),end='');print('PASS 23 at a station; odd kernel support >=9; D <=141, no station-rank hypothesis')
