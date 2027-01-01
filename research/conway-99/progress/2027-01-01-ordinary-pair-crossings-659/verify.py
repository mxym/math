"""Multiple heavy pairs: exact rank-38 count."""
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
assert [r[0]for r in rows]==[0,4,7,8] and all(len(r)==88 and max(map(abs,r))<10**9 for r in rows)
with TemporaryDirectory()as td:
    t=Path(td)
    for path in [tips/'tip.cpp',p/'price.cpp']:
        run([os.environ.get('CXX','g++'),'-std=c++17','-O3',path,'-o',t/path.stem],check=True)
    table=run([t/'tip'],check=True,stdout=-1).stdout
    assert len(table.splitlines())==2523
    out=run([t/'price'],check=True,input=b'2523\n'+table+b'\n'+data,stdout=-1).stdout
Q=[list(map(int,l.split()))for l in out.splitlines()]
assert Q==[[0,-153725246],[4,-149607110],[7,-136162000],[8,-143184344]]
ans=[]
for (i,q),v,e,B in zip(Q,rows,[0,1,4,4],[0,8,0,21]):
    j,g,beta,t,pay,theta,lam,chi,nu,eta,*matrix=v
    assert i==j and min(g,t,pay,theta,lam,chi,nu,eta)>=0
    assert not lam and (B or not chi)
    if not e:assert pay==0
    total=(99-e)*q+(9-e)*t+(16*e-2*e**2)*pay-B*chi
    K=2354099-(-total//40000)
    print('rate',i,'q',q,'K',K,flush=True)
    ans.append(K)
assert min(ans)>1973437
e=3
k3=2354099-(-((99-e)*(-161555618)+(16*e-2*e*e)*6692987)//40000)
assert k3==1971386
K=min([k3,1971086,1971447,1972338,1978432,1976894]+ans)
assert K==1971086
L=659*2399-K+392496
assert L==2351 and L<2399 and L//964==2
assert K-388204>659*2399
assert K+292*21-18600*7>61*30223
assert (61*30223-K+140624)//292==45
print('PASS: T+13N>=659; if T=0 and N=61 then F=8; if F<=25 then T+13N>=660')
