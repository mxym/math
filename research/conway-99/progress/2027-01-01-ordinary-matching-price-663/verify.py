"""Charge the actual ordinary count in the matching bound: exact rank-38 count."""
from math import comb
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
assert [r[0]for r in rows]==[0,1,1,3,4] and all(len(r)==88 and max(map(abs,r))<10**9 for r in rows)
with TemporaryDirectory()as td:
    t=Path(td)
    for path in [tips/'tip.cpp',p/'price.cpp']:
        run([os.environ.get('CXX','g++'),'-std=c++17','-O3',path,'-o',t/path.stem],check=True)
    table=run([t/'tip'],check=True,stdout=-1).stdout
    assert len(table.splitlines())==2523
    out=run([t/'price'],check=True,input=b'2523\n'+table+b'\n'+data,stdout=-1).stdout
Q=[list(map(int,l.split()))for l in out.splitlines()]
assert Q==[[0,-151330374],[1,-152086000],[1,-152316250],[3,-160160000],[4,-151141667]]
def calculate(prices,weights):
 def ceil(A):return -(-A//40000)
 data={}
 for j,((i,q),row,e,A,B,a)in enumerate(zip(prices,weights,(0,0,0,1,1),(0,4,6,0,4),(0,1,2,0,21),(0,0,0,20700000,2700000))):
    n,g,beta,t,p,theta,lam,chi,nu,eta,*m=row
    assert i==n and min(g,t,p,theta,lam,chi,nu,eta)>=0
    assert (A or not lam) and (B or not chi)
    assert not p or e==1
    total=(99-e)*q+(9-e)*t+14*e*(p+a)+A*lam-B*chi
    constant=2354099+ceil(total)
    # 16D ≤ 23*(99-e) since no site supports more than 23 ordinary lines.
    dmax=min(141,23*(99-e)//16)
    mu=0 if i==3 else 36
    data[j]=min(constant-(23*(99-e)-16*D)*mu//4-146*D for D in range(dmax+1))
    print('rate',j,'q',q,'constant',constant,'min',data[j])
 return list(data.values())

values=calculate(Q,rows)
assert values==[1958782,1959565,1958983,1957891,1959061]
# No empties >= 3 singles; one empty >= 8 on one line; then e=2,3,4,>=5.
inherited=[1995272,1981261,1978432,1982154,1989412,1984092]
Kp=min(values+[k-146*min(141,23*(99-e)//16) for e,k in enumerate(inherited)])
assert Kp==1957891
def bill(f):
    h={25:28,26:13}.get(f,3*f//2)
    return Kp+292*(comb(f,2)-h+3*f)-18600*f
assert bill(26)==662*2399+33
assert bill(25)>664*2399
assert min(map(bill,range(25)))>668*2399
assert (663*2399-bill(26))==2366
assert (665*2399-bill(25))==1120
print("PASS: T+13N >= 663, and >= 665 at F <= 25; >= 669 at F <= 24.")

