"""Check all 64 marks and their 8,192 pairings, including both simultaneous-negative-double boards."""
from pathlib import Path
import sys,tempfile,subprocess,os
from hashlib import sha256
h=Path(__file__).resolve().parent
up=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else h.parent/'2027-01-02-native339-five-matched-fork'
coll=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else h.parent/'2027-01-02-native339-five-single-collision'
roles=coll/'roles.py';join=coll/'join.cpp'
assert sha256(roles.read_bytes()).hexdigest()=='0ed372567a21bf4b22aced5a7e5dccefc9267c3442f13fc5f56940a73e7435f0'
assert sha256(join.read_bytes()).hexdigest()=='72b6c23c270262072c9d4b17a059c0ded73040aa6e7b220f9a4e1a2a38f6a707'
env={**os.environ,'OPENBLAS_NUM_THREADS':'1'}
subprocess.run([sys.executable,'-IB',str(h/'products.py'),str(up)],env=env,check=True)
data=subprocess.check_output([sys.executable,'-IB',str(roles),str(up)],env=env)
assert sha256(data).hexdigest()=='86134a469f7819b4bd2e537832802cf0e604d2a1d93ed3e3ff4967e74a6f0cc3'
code=join.read_text();old='(!all || (!G[x.g].conflict && !G[y.g].conflict)) && join(x,y)'
assert code.count(old)==1
with tempfile.TemporaryDirectory() as t:
 t=Path(t);(t/'all.cpp').write_text(code.replace(old,'join(x,y)'))
 subprocess.run(['c++','-std=c++17','-O2',str(t/'all.cpp'),'-o',str(t/'check')],check=True)
 x=subprocess.check_output([str(t/'check'),'1'],input=data).decode().splitlines()
 assert x[0]=='self 1288' and x[-1]=='total 1 1 8192 0'
 assert len(x)==66 and len({int(row.split()[1])for row in x[1:-1]})==64 and all(row.split()[-1]=='0' for row in x[1:-1])
print('One chosen negative-double field tested, no unique-double-population assumption: 1288 positive controls, 8192 marked pairs, zero survivors.')
