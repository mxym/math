"""Check the triangle toll, the three integral rates and the two roundings."""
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

# In the star of a triangle's third vertex, each of its marked tips
# with load a>=10 has c full partners and r private partners.
def local():
    vals=[]
    for a in range(10,24):
        for r in range(a+1):
            for c in range(2,13-r):
                if 3*a-2*r<=comb(c,2)-max(0,c-6):
                    vals.append((2*c+r,c+r))
    assert min(u for u,v in vals)==18
    assert max(v for u,v in vals if u==18)==10
    assert 2*10+18==84-2*23==38 and 2+10==12
    assert 2*20-22>4*((13-4)//2)
    assert (4*22)//20==4
    # Orthogonal active-pair gap extension of the three-unused-tip cap.
    # L is the mate-only count; a,b count opposite pairs with the third tip.
    assert max(L+a+b for a in range(3) for b in range(3)
               for L in range(13) if L+max(a,b)<=11)==13
    print('PASS heavy-pair and three-tip bounds')

def verify():
    with TemporaryDirectory() as tmp:
        w=Path(tmp)
        for name,source in [('tip',old),('triangle',p)]:
            run([os.environ.get('CXX','g++'),'-std=c++17','-O3',source/(name+'.cpp'),'-o',w/name],check=True)
        data=run([w/'tip'],stdout=-1,check=True).stdout
        assert len(data.splitlines())==2523
        rates=(p/'weights.txt').read_bytes()
        rows=[list(map(int,s.split())) for s in rates.splitlines()]
        assert [v[0]for v in rows]==[0,1,2]
        assert all(len(v)==86 and max(map(abs,v))<=10**9 for v in rows)
        out=run([w/'triangle'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
    charges=[list(map(int,s.split()))for s in out.splitlines()]
    assert charges==[[0,-178854465],[1,-192702132],[2,-195909780]]
    ks=[]
    for rate,(ii,q)in zip(rows,charges,strict=True):
        i,g,b,t,pay,theta,l,r,*matrix=rate
        assert ii==i and min(g,t,pay,theta,l,r)>=0
        e=int(i==2)
        assert (not pay or e) and (not l or not e) and (not r or i==0)
        subs=[(0,0),(1,4),(2,6)]if i==0 else [(0,7)] if i==1 else [(0,0)]
        for singles,boundary in subs:
            floor=(99-e)*q+t*(9-e)+14*e*pay+boundary*l-singles*r
            k=2354099-((-floor)//40000)
            print('case',i,'singleton tolls',singles,'boundary',boundary,'q',q,'K',k,flush=True)
            ks.append(k)
    assert ks==[1911435,1917656,1919503,1903922,1902759]
    # From the active-gaps theorem for a line with >=8 singles or >=2 empty stations.
    assert min(ks[:-1]+[1950761,1904520])==1903922
    K=min(ks);assert K==1902759
    assert K-392496==1510263 and 629*2399<1510263<=630*2399
    slack=630*2399-1510263
    assert slack==1107<1903922-K and slack<392496-388204
    assert slack//964==1 and slack//292==3 and (slack-964)//292==0 and 13-3>9
    fee=lambda f:292*comb(f,2)-18600*f
    assert 58*30223<K+min(fee(f)for f in range(9))<=59*30223
    assert K+min(fee(f)for f in range(7))>59*30223
    assert [(59*30223-K-fee(f))//292 for f in (7,8)]==[15,71]
    print('PASS K=1902759; T+13N>=630; T=0 implies N>=59')
if __name__=='__main__':
    local();verify()

