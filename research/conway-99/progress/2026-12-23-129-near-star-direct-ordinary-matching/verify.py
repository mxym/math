"""Exact finite Johnson-star averages for ordinary true-129 differences; Python 3."""
from itertools import combinations,product,combinations_with_replacement
from fractions import Fraction as F
from math import ceil,comb
LB=F(15282303343382464124859309714468072907194766571,77674074425465538398904777272086551709733)
def labels(R):
    u=[(3*(x&1)+(x>>1),3*(x>>1)+(x&1)) for x in R]
    w=[x+y-4 for U,V in combinations(u,2) for x,y in product(U,V)]
    assert len(w)==84 and sum(w)==-48
    return w
def fibers(k):
    base=[3]*(k if k<3 else 2)+[1]*(5-2*k if k<3 else 0)
    base += [0]*(7-len(base))
    return [base[:j]+[a]+base[j+1:] for j,b in enumerate(base) if b==0 for a in ((1,2) if k<3 else (3,))]
def occ(k,m):
    # Nested sorted pairs (major,minor) describe the orbit under flips of blank axes.
    # With complete-axis extensions each blank axis instead has a single count.
    group=5 if k==3 else k+2
    def rec(depth,rem,upper):
        if not depth:
            if not rem: yield ()
            return
        for i in range(min(rem,upper[0])+1):
            for j in range(1+(0 if k==3 else min(i,rem-i,upper[1] if i==upper[0] else i))):
                for suffix in rec(depth-1,rem-i-j,(i,j)):
                    yield ((i,) if k==3 else (i,j))+suffix
    return rec(group,m,(m,m))
def pen64(w):
    # denominator eight for all center values; integral rounding with exterior sum fixed.
    z=[a//8 for a in w]
    assert sum(w)%8==0
    need=sum(w)//8-sum(z)
    assert 0<=need<=84
    inc=sorted(16*(8*y-a)+64 for a,y in zip(w,z))
    return sum((8*y-a)**2 for a,y in zip(w,z))+sum(inc[:need])
def price(k,m):
    R=fibers(k);L=list(map(labels,R))
    # Costs c_ij in units of 1/4: 14 within a singleton axis, 21 between axes,
    # 56 between full-axis extensions.
    costs={(i,j):56 if k==3 else (14 if i//2==j//2 else 21) for i,j in combinations(range(len(R)),2)}
    assert all(sum(x!=y for x,y in zip(R[i],R[j])) in (1,2) for i,j in costs)
    # Recompute c_ij from the ordinary center itself, not just the representation.
    for (i,j),c in costs.items():
        ds=sum((x-y)**2 for x,y in zip(L[i],L[j]))
        link=sum((a^b).bit_count() for a,b in zip(R[i],R[j]))
        assert 64*link+ds==16*c
    top=None
    for O in occ(k,m):
        assert sum(O)==m and len(O)==len(R)
        v=[sum(a*b for a,b in zip(O,col)) for col in zip(*L)]
        spread4=sum(O[i]*O[j]*z for (i,j),z in costs.items())
        val64=16*(m*m*(73-7*k)+spread4)-pen64(v)
        if top is None or top<val64: top=val64
    assert top is not None
    return F(top,64)
# For testing pairwise minimum D, an independent set containing m witnesses in
# one partial-star key would need aggregate squared distance >= D*C(m,2).
cases=[
 (48,[6,4,3,4],[F(1419,2),286,F(285,2),280],142927,71464),
 (46,[8,5,4,5],[1280,F(905,2),258,444],122599,61300),
 (44,[11,7,4,6],[2413,F(1795,2),258,652],92800,46400),
 (42,[21,9,5,8],[8813,1491,F(821,2),1172],33433,16717)]
weight=[comb(7,5)*2**5//6,7*comb(6,3)*8//4,comb(7,2)*5*2//2,comb(7,2)//3]
assert weight==[112,280,105,7]
for D,ms,bounds,cover,matching in cases:
    actual=[price(k,m) for k,m in enumerate(ms)]
    assert actual==bounds and all(z<D*comb(m,2) for z,m in zip(actual,ms))
    cap=99*sum((m-1)*w for m,w in zip(ms,weight))
    c=ceil(LB-F(cap,3))
    assert c==cover and (c+1)//2==matching
    print('direct norm <=',D-2,'capacity',cap,'cover',c,'matching',matching,'maxima',*(str(x) for x in actual))
print('PASS')
