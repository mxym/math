"""Check the triangle toll, the nine integral rates and the two roundings."""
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

def verify():
    with TemporaryDirectory() as tmp:
        w=Path(tmp)
        for name,source in [('tip',old),('price',p)]:
            run([os.environ.get('CXX','g++'),'-std=c++17','-O3',source/(name+'.cpp'),'-o',w/name],check=True)
        data=run([w/'tip'],stdout=-1,check=True).stdout
        assert len(data.splitlines())==2523
        rates=(p/'weights.txt').read_bytes()
        rows=[list(map(int,s.split())) for s in rates.splitlines()]
        assert [v[0]for v in rows]==list(range(9))
        assert all(len(v)==88 and max(map(abs,v))<=10**9 for v in rows)
        out=run([w/'price'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
    charges=[list(map(int,s.split()))for s in out.splitlines()]
    assert charges==list(map(list,enumerate([-165050000,-165050014,-144941670,-176798898,-170355004,-166224609,-170792520,-162274636,-160536576])))
    ks=[]
    for rate,(idx,q) in zip(rows,charges,strict=True):
        i,g,b,t,pay,theta,l,r,nu,eta,*matrix=rate
        assert idx==i and min(g,t,pay,theta,l,r,nu,eta)>=0
        e=[0,0,0,1,1,2,3,4,5][i]
        assert (not pay or e) and (not l or i in (1,2,4)) and (not r or i in (1,2,4))
        A=q*(99-e)+t*(9-e)+pay*(17*e-3*e*e)
        for a,x in [[(0,0)],[(4,1),(6,2)],[(7,66)],[(0,0)],[(4,22)],[(0,0)],[(0,0)],[(0,0)],[(0,0)]][i]:
            k=2354099-(-(A+a*l-r*x)//40000)
            print('case',i,'q',q,'e',e,'adjustments',a,x,'K',k,flush=True)
            ks.append(k)
    assert ks==[1947884,1951289,1951148,1952298,1950623,1950600,1951005,1961180,1969274,1976894]
    past=[1950761,1969355,1950063,2047247]
    K=min(ks+past)
    assert K==1947884
    assert K-392496==1555388 and 648*2399<1555388<=649*2399
    slack=649*2399-1555388
    assert slack==1563 and slack<min(2*964,392496-388204,min(ks[1:]+past)-K)
    assert 13-slack//292==8 and 13-(slack-964)//292==11
    fee=lambda f:292*comb(f,2)-18600*f
    assert 59*30223<K+min(fee(f)for f in range(9))<=60*30223
    assert K+min(fee(f)for f in range(8))>60*30223
    assert (60*30223-K-fee(8))//292==20
    assert all(3<=i*j+3*((i==0)+(j==0))+(i==1)+(j==1) for i in range(3) for j in range(3))
    print('PASS K=1947884; T+13N>=649; T=0,N=60 forces F=8')
if __name__=='__main__':verify()

