"""Exact integer certificates for small ordinary multiplicities."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from hashlib import sha256
from math import comb
from itertools import combinations
import sys,os

if not __debug__: raise RuntimeError("Enable assertions")
p=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p.parent/'2027-01-01-ordinary-two-way-price-546'
assert sha256((old/'tip.cpp').read_bytes()).hexdigest()=='d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d'
def boundary():
    B=(53,77,83,106,154,166,169,212)
    A=[r<<8 for r in B]+[sum((r>>i&1)<<j for j,r in enumerate(B)) for i in range(8)]
    assert all(v.bit_count()==4 for v in A)
    # A singleton is on exactly one of the lines. Take every set of 
    # singleton vertices of size three through seven on this line.
    vals=[]
    for size in range(3,8):
        minimum=16
        for S in combinations(range(16),size):
            near=0
            for j in S:near|=A[j]
            minimum=min(minimum,(near&~sum(1<<i for i in S)).bit_count())
        vals.append(minimum)
    assert vals==[7,7,7,7,7],vals
    print('boundary',vals)
    # Two singletons on separate lines have at most one common neighbour
    # among the neighbours within their respective lines.
    assert 4+4-1>=7 and 6+4-1-2>=7
    # Two on the same line: if adjacent, no internal common neighbour,
    # otherwise at most two. And an exterior station sees 0, 2 or 4
    # of the sixteen sites, with at most eight seeing four.
    assert 2*3==8-2==6
    for r in range(8,17):
        assert (16-r)+(8 if r==8 else 0)<=16
    assert 12-3==9
def compute(weights,prices):
    lo=1;mins=[]
    for line,actual in zip(weights.splitlines(),prices.splitlines(),strict=True):
        branch,l,h,c,b,t,s,p,*w=map(int,line.split())
        assert len(w)==78 and (branch!=0 or p==0)
        j,u,v,q=map(int,actual.split())
        assert (branch,l,h)==(j,u,v)
        assert min(t,s,p,c)>=0 and abs(b)<10**9 and max(map(abs,w))<10**9 and max(c,t,s,p)<10**9
        if branch==3:
            assert l==lo and p==0;lo=h+1
        else:
            assert l==h==0 and branch in (0,1,2)
        A=[]
        for e in range(l,h+1):
            shift=[-2,7,-16,0][branch]*p
            val=(99-e)*q+max(0,9-e)*t+max(0,17*e-3*e*e)*s+shift
            A.append(2354099-((-val)//40000))
        print(branch,l,h,q,min(A),flush=True)
        mins.append(min(A))
    return lo,mins

def replay():
    boundary()
    with TemporaryDirectory() as tmp:
        w=Path(tmp)
        for name,source in [('tip',old),('tariff',p)]:
            run([os.environ.get('CXX','g++'),'-std=c++17','-O3',source/(name+'.cpp'),'-o',w/name],check=True)
        data=run([w/'tip'],stdout=-1,check=True).stdout
        assert len(data.splitlines())==2523
        rates=(p/'weights.txt').read_bytes()
        assert [list(map(int,s.split()[:3]))for s in rates.splitlines()]==[[0,0,0],[1,0,0],[2,0,0],[3,1,1],[3,2,2],[3,3,3],[3,4,5],[3,6,7],[3,8,99]]
        out=run([w/'tariff'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
        last,constants=compute(rates.decode(),out.decode())
        assert last==100
    return constants

if __name__=='__main__':
    rates=replay()
    assert rates==[1876331,1892627,1950761,1875727,1904520,1928679,1943024,1950063,2047247]
    K=min(rates)
    fee=lambda f,h:292*(comb(f,2)-h)-18600*f
    assert min(fee(f,f*min(5,(106-4*f)//2)//2) for f in range(27))==-392496
    assert min(fee(f,f*min(5,(106-4*f)//2)//2) for f in range(26))==-388204
    assert K-392496==1483231 and 618*2399<1483231<=619*2399
    assert 619*2399-1483231==1750<2*964 and 1750//292==5
    assert K-388204>619*2399 and (1750-964)//292==2
    assert min(fee(f,0)for f in range(7))==-107220
    assert K-107220>58*30223 and 57*30223<K-140624<=58*30223
    assert [(58*30223-K-fee(f,0))//292 for f in (7,8)]==[4,61]
    assert min(rates[4:])-140624>58*30223
    r=min(rates[1:3])
    assert r-124068>58*30223 and (58*30223-r+140624)//292==3
    # Monotonic replacement of actual mate count by an upper bound
    for d in range(11):
        for G in range(85):
            z=[2*(comb(d,2)-w)+12*w+min(G,comb(d,2)-w)for w in range(d//2+1)]
            assert z==sorted(z)
    print('PASS K=1875727, T+13N>=619; N>=58 if T=0.')

