"""Check the triangle toll, the six integral rates and the two roundings."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from hashlib import sha256
from math import comb
import sys,os

if not __debug__:raise RuntimeError('enable assertions')
p=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p.parent/'2027-01-01-ordinary-two-way-price-546'
assert sha256((old/'tip.cpp').read_bytes()).hexdigest()=='d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d'

from itertools import combinations_with_replacement
from math import comb
def L(c):return comb(c,2)-max(0,c-6)
def heavy():
    counts=[]
    for k,s in ((12,38),(13,38),(14,38),(13,39),(14,39)):
        rows=[(a,c,r)for a in range(10,13)for c in range(2,k-1)for r in range(min(k-2-c,a)+1) if 3*a-2*r<=L(c)]
        ct=[0]*3
        for A,B in combinations_with_replacement(rows,2):
            h=s-A[1]-B[1]
            if A[0]+B[0]>22:continue
            unused=lambda v:h-2*v[0]-v[2]
            if any(2*unused(v)<k-2-v[1]-v[2]for v in (A,B)):continue
            ct[0]+=1
            # Every pool vertex has degree at least two, by partner-pair incidences.
            def deficit(v):
                a,c,r=v
                return L(c)-(3*a-2*r)
            assert all(v[1]-2-deficit(v)>=3 for v in (A,B))
            if any(unused(v)<2 and v[1]+v[2]!=k-2 for v in (A,B)):continue
            ct[1]+=1
            # Here a private partner of A has two pool neighbours, and cannot be a private partner of B.
            assert unused(A)==unused(B)==0
            if A[2]*(B[1]-2-4)>2*deficit(B): continue
            if B[2]*(A[1]-2-4)>2*deficit(A): continue
            ct[2]+=1
        counts.append(ct)
    print('heavy centres',counts)
    assert all(n[-1]==0 for n in counts)

def price118():
    mins=[]
    for lone in (0,1):
        for plus in (0,1):
            rows=[]
            for a in range(11 if lone else 1,24):
                for r in range(a+1):
                    for c in range(2,12+lone-r):
                        if 3*a-r!=3*c+plus:continue
                        if 3*a-2*r>L(c) or 3*a>L(c+r):continue
                        if (c-plus)*max(0,7-c)+plus*max(0,9-c)>2*r:continue
                        rows.append(3*a+r)
            mins.append(min(rows))
    print('minima for 117',mins)
    assert mins==[24,26,33,35]
    assert 12*24+33+2*2>3*92+46

def verify():
    with TemporaryDirectory() as tmp:
        w=Path(tmp)
        for name,source in [('tip',old),('price',p)]:
            run([os.environ.get('CXX','g++'),'-std=c++17','-O3',source/(name+'.cpp'),'-o',w/name],check=True)
        data=run([w/'tip'],stdout=-1,check=True).stdout
        assert len(data.splitlines())==2523
        rates=(p/'weights.txt').read_bytes()
        rows=[list(map(int,s.split())) for s in rates.splitlines()]
        assert [v[0]for v in rows]==list(range(6))
        assert all(len(v)==86 and max(map(abs,v))<=10**9 for v in rows)
        out=run([w/'price'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
    charges=[list(map(int,s.split()))for s in out.splitlines()]
    assert charges==[[0,-173810000],[1,-146342842],[2,-184030002],[3,-186986000],[4,-153442393],[5,-193090714]]
    ks=[]
    for rate,(idx,q) in zip(rows,charges,strict=True):
        i,g,b,t,pay,theta,l,r,*matrix=rate
        assert idx==i and min(g,t,pay,theta,l,r)>=0
        e=[0,0,1,1,1,2][i]
        assert (not pay or e) and (not l or i in (0,1,3,4)) and (not r or i<4)
        A=q*(99-e)+t*(9-e)+pay*(17*e-3*e*e)
        for a,x in [[(0,0),(4,1),(6,2)],[(7,66)],[(0,0)],[(4,22)],[(-16,0)],[(0,0)]][i]:
            k=2354099-(-(A+a*l-r*x)//40000)
            print('case',i,'q',q,'e',e,'adjustments',a,x,'K',k,flush=True)
            ks.append(k)
    assert ks==[1929488,1934986,1936272,1940670,1928534,1928291,1969355,1935397]
    K=min(ks+[1950761,1928679,1943024,1950063,2047247])
    assert K==1928291
    assert K-392496==1535795 and 640*2399<1535795<=641*2399
    slack=641*2399-1535795
    assert slack==1964 and slack<392496-388204 and slack//964==2
    assert 13-slack//292==7 and 13-(slack-964)//292==10 and slack-2*964==36
    fee=lambda f:292*comb(f,2)-18600*f
    assert 59*30223<K+min(fee(f)for f in range(9))<=60*30223
    assert K+min(fee(f)for f in range(7))>60*30223
    assert [(60*30223-K-fee(f))//292 for f in (7,8)]==[31,88]
    print('PASS K=1928291; T+13N>=641; T=0 implies N>=60')
if __name__=='__main__':
    heavy();price118();verify()

