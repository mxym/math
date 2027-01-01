"""An exact test for the ordinary occupation at T+13N=650."""
from pathlib import Path
from itertools import combinations_with_replacement
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
import argparse,sys,os,runpy
if not __debug__:raise RuntimeError("enable assertions")
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument("--tips",type=Path,default=p.parent/"2027-01-01-ordinary-two-way-price-546")
ap.add_argument("--mixed",type=Path,default=p.parent/"2027-01-01-ordinary-mixed-651")
args=ap.parse_args()
tips=args.tips.resolve();mixed=args.mixed.resolve()
for f,h in [
    (tips/"tip.cpp","d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d"),
    (mixed/"verify.py","a07b80f581fc687bb4ab341af5767dd9d51b0729ee84fc651972ca4167a6cca6"),
    (mixed/"price.cpp","bab3c0fdc9abe208834fb25da12fa49714b89eec62d4e088a144a3d198edc133"),
    (mixed/"weights.txt","133168fc49f4f3f155d5e4d1018bd86d92930ad5cda31d5092228c53210c3c96")]:
    assert sha256(f.read_bytes()).hexdigest()==h
top=650*2399+392496
assert top==1951846
data=(p/'weights.txt').read_bytes()
rows=[list(map(int,l.split()))for l in data.splitlines()]
assert [r[0]for r in rows]==[1,1,2,3,4,5,11,12] and all(len(r)==88 and max(map(abs,r))<10**9 for r in rows)
with TemporaryDirectory()as td:
    t=Path(td)
    for path in [tips/'tip.cpp',p/'price.cpp']:
        run([os.environ.get('CXX','g++'),'-std=c++17','-O3',path,'-o',t/path.stem],check=True)
    table=run([t/'tip'],check=True,stdout=-1).stdout
    assert len(table.splitlines())==2523
    out=run([t/'price'],check=True,input=b'2523\n'+table+b'\n'+data,stdout=-1).stdout
Q=[list(map(int,l.split()))for l in out.splitlines()]
assert Q==[[1,-165050000,0],[1,-165050005,0],[2,-144941670,0],
 [3,-178162316,-148096160],[4,-170355004,0],[5,-166224609,-106836347],
 [11,-165828000,0],[12,-164463780,0]]
for ix,((i,q,z),v)in enumerate(zip(Q,rows)):
    j,g,beta,t,pay,theta,lam,chi,nu,eta,*matrix=v
    assert i==j and min(g,t,pay,theta,lam,chi,nu,eta)>=0
    e=[0,0,0,1,1,2,2,2][ix]
    l=[4,6,7,0,4,0,0,1][ix]
    r=[1,2,66,0,22,0,0,22][ix]
    if not l:assert lam==chi==0
    if not e:assert pay==0
    total=(99-e)*q+(9-e)*t+(17*e-3*e**2)*pay+l*lam-r*chi
    slack=(top-2354099)*40000-total
    print('rate',i,'q',q,'K',2354099-(-total//40000),'slack',slack)
    if i in (3,5):
        assert z-q>slack
        if i==3:
            assert 2*t>slack and (98*23-8)%4!=0
            assert all(a%4==23%4 for a in (3,11,23))
        else:assert 97%16!=0
    else:assert slack<0

# Retain the looser earlier rate-zero domains for the residue classification.
sys.argv=[str(mixed/'verify.py'),str(tips)]
s=runpy.run_path(str(mixed/'verify.py'))
M=s['M']
assert min(M.values())==0 and min(M[a] for a in range(2,22))*5>4*(top-1949198)
R=[]
for E in range(9,100,2):
    for n in range(5):
        for L in combinations_with_replacement(range(2,22),n):
            extra=1599*(E-9)+sum(M[t] for t in L)
            a=E-sum(t%2==0 for t in L);b=99-a-len(L)
            size=22*a+23*b+sum(L)
            if min(a,b)>=0 and extra<=4*(top-1949198) and size%16==0:
                R.append((E,L,a,b,extra,size//16))
assert R==[(9,(11,),9,89,5986,141),(9,(17,17),9,88,5176,141),
           (11,(17,19),11,86,9458,141)]
print('occupation',R)
print('PASS any joint 650 has 141 ordinary axes and one of three occupation lists')
