"""Total-19 transport: exact rank-38 count."""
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
assert [r[0]for r in rows]==[0,1,1,3,4,11,12,2,6,10,13] and all(len(r)==88 and max(map(abs,r))<10**9 for r in rows)
with TemporaryDirectory()as td:
    t=Path(td)
    for path in [tips/'tip.cpp',p/'price.cpp']:
        run([os.environ.get('CXX','g++'),'-std=c++17','-O3',path,'-o',t/path.stem],check=True)
    table=run([t/'tip'],check=True,stdout=-1).stdout
    assert len(table.splitlines())==2523
    out=run([t/'price'],check=True,input=b'2523\n'+table+b'\n'+data,stdout=-1).stdout
Q=[list(map(int,l.split()))for l in out.splitlines()]
assert Q==[[0,-156424448],[1,-156424446],[1,-156424446],[3,-160160000],
           [4,-152241670],[11,-146391003],[12,-156901200],[2,-136425001],
           [6,-161555618],[10,-164269311],[13,-126868612]]
answers=[]
for (i,q),v,e,A,B in zip(Q,rows,[0,0,0,1,1,2,2,0,3,1,0],[0,4,6,0,4,0,4,7,0,4,0],[0,1,2,0,14,0,21,63,0,1,60]):
    j,g,beta,t,pay,theta,lam,chi,nu,eta,*matrix=v
    assert i==j and min(g,t,pay,theta,lam,chi,nu,eta)>=0
    if not A:assert lam==0 and (i==13 or chi==0)
    if not e:assert pay==0
    for left,right in ([(A,B),(0,8)] if i==12 else [(A,B)]):
        total=(99-e)*q+(9-e)*t+(17*e-3*e**2)*pay+left*lam-right*chi
        K=2354099-(-total//40000)
        print('rate',i,'q',q,'boundary',left,'single budget',right,'K',K,flush=True)
        answers.append(K)
K=min(answers)
assert K==1966949
def correction(F,h):
    return 292*(F*(F-1)//2-h)-18600*F
assert correction(26,13)==-392496
assert K-392496>656*2399 and K-388204>658*2399
L=657*2399-K+392496
assert L==1690 and L//964==1 and L//292==5 and (L-964)//292==2
assert K+correction(8,0)>60*30223 and K+correction(6,0)>61*30223
assert 61*30223-K-correction(7,0)==722
assert 61*30223-K-correction(8,0)==17278
print('PASS: T+13N>=657; if T=0 then N>=61; if F<=25 then T+13N>=659')
