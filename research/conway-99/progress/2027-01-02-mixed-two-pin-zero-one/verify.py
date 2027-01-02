"""Rebuild the full fixed two-root domain and check two-edge receipts."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess,sys
p=Path(__file__).resolve().parent
up=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p.parent/'2027-01-02-mixed-path-four-one-orbit'
gm=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else p.parent/'2027-01-02-mixed-path-four-unique-ordinary'
for path,h in ((up/'atlas.py','e5fb281c50620e9704663d2414c2a6ae31b3d3eb75b05e6fca46df974d9bddbb'),(up/'layer.py','7ee0101f5b600999e66ac2d4e4f48a1acf491941dd2d407191810748dae297eb'),(gm/'geometry.cpp','2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8')):assert sha256(path.read_bytes()).hexdigest()==h
sys.path.insert(0,str(up))
from atlas import graph,bit,autos
from layer import hist
D=graph([43,86,89,101,149,172,178,202]);F=graph([bit((i+j)%7 for j in (0,1,2,4))for i in range(7)])
A=autos(D);regs=hist(D);B=autos(F);assert (len(A),len(B),len(regs))==(8,168,1820)
assert len({frozenset(h)for h,_ in regs})==1820
P=[(i,j) for i in range(8) for j in range(8,16) if not (D[i]>>j)&1]
reps=sorted(set(min((a[i],a[j])for a in A)for i,j in P))
assert len(P)==32 and reps==[(0,10),(0,12),(0,14),(0,15)]
for p0 in reps:assert len({(a[p0[0]],a[p0[1]]) for a in A})==8
assert len({(a[0],a[1])for a in B})==42
st=[a for a in B if a[:2]==(0,1)];assert len(st)==4
dom=[(n,x,y,*h)for x,y in reps for n,(h,m)in enumerate(regs)];assert len(dom)==7280
stream='\n'.join(' '.join(map(str,row))for row in [D,F,*st,[len(dom)],*dom])+'\n'
with TemporaryDirectory() as tmp:
 src=Path(tmp)/'run.cpp';exe=Path(tmp)/'run';src.write_bytes((gm/'geometry.cpp').read_bytes()+b'\n'+(p/'front.cpp').read_bytes());subprocess.run(['g++','-std=c++17','-O2',str(src),'-o',str(exe)],check=True)
 result=subprocess.check_output([str(exe)],input=stream.encode()).decode().splitlines()
 wanted=['EDGES 0 0 79652','EDGES 0 1 128776','EDGES 0 2 208','EDGES 1 1 5648','RESULT 7280 167972 66360 0 812548 812548 214284 52 0']
 assert result==wanted,result
 print(*result,'PASS: complete two-edge domain; no rank or missing family assumption.',sep='\n')
