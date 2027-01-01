"""Unmarked receivers at one empty vertex: exact rank-38 count."""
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
assert [r[0]for r in rows]==[0,1,1,3] and all(len(r)==88 and max(map(abs,r))<10**9 for r in rows)
with TemporaryDirectory()as td:
    t=Path(td)
    for path in [tips/'tip.cpp',p/'price.cpp']:
        run([os.environ.get('CXX','g++'),'-std=c++17','-O3',path,'-o',t/path.stem],check=True)
    table=run([t/'tip'],check=True,stdout=-1).stdout
    assert len(table.splitlines())==2523
    out=run([t/'price'],check=True,input=b'2523\n'+table+b'\n'+data,stdout=-1).stdout
Q=[list(map(int,l.split()))for l in out.splitlines()]
assert Q==[[0,-152475495],[1,-154065456],[1,-154135000],[3,-160160000]]
ans=[]
for (i,q),v,e,A,B in zip(Q,rows,[0,0,0,1],[0,4,6,0],[0,1,2,0]):
    j,g,beta,t,pay,theta,lam,chi,nu,eta,*matrix=v
    assert i==j and min(g,t,pay,theta,lam,chi,nu,eta)>=0
    assert (A or not lam) and (B or not chi)
    if not e:assert pay==0
    total=(99-e)*q+(9-e)*t+(16*e-2*e**2)*pay+A*lam-B*chi
    if i==3:total+=14*13600000
    K=2354099-(-total//40000)
    print('rate',i,'q',q,'K',K,flush=True)
    ans.append(K)
K=min([1995272,1975987,1981261,1978432,1982154,1989412,1976894]+ans)
assert K==1975846
L=661*2399-K+392496
assert L==2389 and L<2399 and L//964==2
assert K-388204>661*2399
assert K+292*21-18600*7>61*30223
assert (61*30223-K+140624)//292==28
print('PASS: T+13N>=661; T+13N>=662 at F<=25')

