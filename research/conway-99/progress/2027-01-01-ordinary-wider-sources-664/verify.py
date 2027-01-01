"""Wider unmarked sources at a unique empty vertex: exact rank-38 count."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
import argparse,os
if not __debug__:raise RuntimeError("enable assertions")
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument("--tips",type=Path,default=p.parent/"2027-01-01-ordinary-two-way-price-546")
tips=ap.parse_args().tips.resolve()
assert sha256((tips/'tip.cpp').read_bytes()).hexdigest()=='d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d'
data=(p/'weights.txt').read_bytes()
rows=[list(map(int,l.split()))for l in data.splitlines()]
assert [r[0]for r in rows]==[3,4] and all(len(r)==88 and max(map(abs,r))<10**9 for r in rows)
with TemporaryDirectory()as td:
    t=Path(td)
    for path in [tips/'tip.cpp',p/'price.cpp']:
        run([os.environ.get('CXX','g++'),'-std=c++17','-O3',path,'-o',t/path.stem],check=True)
    table=run([t/'tip'],check=True,stdout=-1).stdout
    assert len(table.splitlines())==2523
    out=run([t/'price'],check=True,input=b'2523\n'+table+b'\n'+data,stdout=-1).stdout
Q=[list(map(int,l.split()))for l in out.splitlines()]
assert Q==[[3,-160160000],[4,-152241670]]
bounds=[]
for (i,q),row,A,B,alpha in zip(Q,rows,[0,4],[0,21],[16000000,1800000]):
    j,g,beta,t,pay,theta,lam,chi,nu,eta,*matrix=row
    assert j==i and min(g,t,pay,theta,lam,chi,nu,eta)>=0
    assert (A or not lam) and (B or not chi)
    score=98*q+8*t+14*(pay+alpha)+A*lam-B*chi
    bounds.append(2354099-(-score//40000))
assert bounds==[1976686,1976617]
K=min(*bounds,1976723,1976524,1976786,1995272,1981261,1978432,1982154,1989412,1976894)
assert K==1976524
def bound(f,h):return K+292*(f*(f-1)//2-h)-18600*f
assert min(bound(f,3*f//2) for f in range(25))==1600204>667*2399
assert bound(25,28)==1590948>663*2399
assert 664*2399-bound(25,28)==1988
assert bound(26,13)>660*2399 and 661*2399-bound(26,13)==1711<2*964
assert min(bound(f,0)for f in range(8))>61*30223
assert (61*30223-bound(8,0))//292==26
print('One empty, rates 3 and 4:',bounds)
print('PASS: K >= 1976524; T+13N >= 664 at F <= 25, >= 668 at F <= 24')

