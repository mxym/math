"""Exact finite certificate for simultaneous 333 marks with fixed Fano shores.
No third-party library, optimizer, or input file is needed.
"""
from itertools import combinations, permutations, product
from collections import Counter

V=tuple(range(1,8))
def edge(i,j): return (i&j).bit_count()%2
def positions(k):
    # GL(3,2) and exchanging shores are merely relabellings of the Fano incidence.
    maps=[]
    for a,b,c in permutations(V,3):
        if a^b==c: continue
        r=[(a if x&1 else 0)^(b if x&2 else 0)^(c if x&4 else 0) for x in range(8)]
        n=[next(y for y in range(8) if all(edge(r[x],y)==edge(x,z) for x in V)) for z in range(8)]
        maps.append((r,n))
    assert len(maps)==168
    S=tuple(combinations(V,k)); left=set(product(S,repeat=2)); tab={}
    while left:
        u,d=min(left)
        orb={(tuple(sorted(r[i] for i in u)),tuple(sorted(n[j] for j in d))) for r,n in maps}
        orb|={(y,x) for x,y in orb}
        assert orb<=left
        left-=orb
        e=sum(edge(i,j) for i in u for j in d)
        vmax=max([sum(edge(i,j) for j in d) for i in u]+[sum(edge(i,j) for i in u) for j in d])
        tab[u,d]=(len(orb),e,vmax)
    return tab

# (shore subsets, tested population, integer row prices, integer column prices, lower and upper bounds)
CASES=[
((1,2),(1,2),35,[19,19,49,71,59,59,49],[-50,-50,-22,0,-10,-10,-22],24379,24377),
((1,2),(1,3),4,[0,3,7,9,5,7,7],[-6,-2,-8,0,-2,-2,-2],370,368),
((1,2),(1,5),34,[0,35,49,59,59,59,59],[-48,-12,-24,0,-48,-12,-24],23032,23018),
((1,2,3),(1,2,4),6,[3,3,0,11,7,7,5],[-10,-10,0,-2,0,0,0],792,786),
((1,2,3),(1,4,5),7,[0,5,0,9,9,9,9],[-8,0,0,-2,-8,0,0],1055,1053),
((1,2,4),(1,2,5),7,[0,5,7,5,13,11,11],[-8,-8,-2,0,-12,-2,-4],1061,1053),
((1,2,4),(1,3,6),2,[0,0,3,1,3,5,5],[-4,0,-4,0,-2,-4,-2],108,106)]
def check():
    c=[v for v in product(range(7),repeat=2) if sum(x*x for x in v)%7==5]
    pairs={tuple(sorted((i,j))) for i,a in enumerate(c) for j,b in enumerate(c)
           if (3*sum(x*y for x,y in zip(a,b))+4)%7==20%7}
    assert len(c)==8 and len(pairs)==8 and all(i!=j for i,j in pairs)
    trail=[0];prev=-1
    for j in range(8):
        v=trail[-1];ns=sorted({i for e in pairs if v in e for i in e if i!=v})
        assert len(ns)==2
        nx=next(i for i in ns if i!=prev);prev=v;trail.append(nx)
    assert len(set(trail[:-1]))==8 and trail[-1]==0
    print('eight circle sectors, intersection-20 cycle:',trail)
    A=positions(2)|positions(3)
    named={(u,d):(m-1)for u,d,m,*_ in CASES}
    for (u,d),(size,e,mx) in A.items():
        if mx<=2 and e<=5 and e >= (2 if len(u)==2 else 4) and not(len(u)==2 and e==4):
            assert (u,d) in named
    assert sum(z[0] for (u,d),z in A.items() if len(u)==2)==441
    assert sum(z[0] for (u,d),z in A.items() if len(u)==3)==1225
    for u,d,m,aa,bb,lower,upper in CASES:
        k=len(u);w=6*k-9
        R=[(2 if i in u else 6)-sum(edge(i,j)for j in d) for i in V]
        C=[(2 if j in d else 6)-sum(edge(i,j)for i in u) for j in V]
        q,h=divmod(w*m,15)
        v=2*k*m*m+(15-h)*q*q+h*(q+1)**2
        v+=m*(sum(x*y for x,y in zip(aa,R))+sum(x*y for x,y in zip(bb,C)))
        v+=sum((2-edge(i,j))*min(t*t-(aa[i-1]+bb[j-1])*t for t in range(m+1)) for i in V for j in V)
        assert v==lower>upper==19*m*m+14*m+2*(m*m//4)
        size,e,mx=A[u,d]; print('k/e/shore orbit/number of labelled positions/cap/bounds',k,e,(u,d),size,m-1,v,upper)
    assert 21*13-14*16+2*7**2==147 and 4*33+147-4*63==27
    print('PASS')
if __name__=='__main__':check()
