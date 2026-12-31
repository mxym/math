"""Full replay; no precomputed chart data or time cap."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
if not __debug__:raise RuntimeError("assertions required")
H=Path(__file__).resolve().parent
with TemporaryDirectory()as t:
    t=Path(t)
    data=t/'in'
    with data.open('wb') as fp:
        r=run([sys.executable,'-IB',H/'gen.py'],stdout=fp,capture_output=False,stderr=-1,check=True)
    by=[list(map(int,line.split()[1:]))for line in r.stderr.decode().splitlines() if line.startswith('total ')]
    assert by==[[4,6214],[3,10718],[2,7355],[1,1169],[0,144]],by
    assert len(data.read_bytes().splitlines())==25600
    print('r and records:',by,flush=True)
    run(['g++','-O3','-std=c++17',H/'check.cpp','-o',t/'scan'],check=True)
    with data.open('rb')as fp:
        r=run([t/'scan'],stdin=fp,stdout=-1,check=True)
    assert r.stdout.split()[:2]==[b'PASS',b'25600'],r.stdout
    print(r.stdout.decode(),end='')

