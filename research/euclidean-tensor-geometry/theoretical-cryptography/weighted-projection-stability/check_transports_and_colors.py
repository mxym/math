"""Independent exact transports, lower obstructions, and weighted graph steps."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import log
from random import Random

def solve2(p,q,C):
    lo=max(F(0),p+q-1);hi=min(p,q)
    return min(sum(a*b for a,b in zip((u,p-u,q-u,1-p-q+u),C)) for u in (lo,hi))

def point_cost(X,Y,f):
    return [f(x,y) for x in X for y in Y]

def switch_lower():
    basis=[(1,2,0),(3,-1,7),(2,4,-1),(0,-6,-2),(8,4,-1),(9,0,1)]
    def cross(u,v):return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
    cnt=0
    for q in range(1,7):
        ks=[]
        for a in range(0,q,2):
            u=basis[a];v=basis[a+1] if a+1<q else (0,0,1)
            w=cross(u,v);assert any(w);ks.append(w)
        P={(0,0,0):1}
        for k in ks:
            scale=1
            while set(P)&{tuple(a+scale*b for a,b in zip(x,k)) for x in P}:scale+=1
            P.update({tuple(a+scale*b for a,b in zip(x,k)):-w for x,w in P.items()})
        assert len(P)==2**len(ks)
        for k in basis[:q]:
            mass=defaultdict(int)
            for x,w in P.items():mass[sum(a*b for a,b in zip(x,k))]+=w
            assert not any(mass.values())
            cnt+=1
    return cnt

def graph_fixtures(rng):
    trials=cuts=pin_rows=0
    for _ in range(26):
        n=rng.randrange(4,10);q=20;E=[]
        for i in range(q):
            v=list(range(n));rng.shuffle(v)
            k=0;e=[]
            while k<len(v):
                rem=len(v)-k;z=rem if rem<=3 else rng.choice((2,3)) if rem>=5 else 2
                b=v[k:k+z];k+=z
                if z==2:e.append((b[0],b[1],F(1)))
                else:
                    for a,c in zip(b,b[1:]+b[:1]):e.append((a,c,F(1,2)))
            for x in range(n):assert sum(w for a,b,w in e if x in (a,b))==1
            E.append(e)
        def mass(W):
            return sum(w for e in E for a,b,w in e if a in W and b in W)
        W=max((set(v) for k in range(2,n+1) for v in combinations(range(n),k)),
              key=lambda w:float(mass(w))/(len(w)*log(len(w))))
        w=len(W);rho=float(mass(W))/(w*log(w))
        for k in range(1,w//2+1):
            for v in combinations(W,k):
                A=set(v)
                crossing=sum(any((a in A and b in W-A) or (b in A and a in W-A)
                                 for a,b,z in e) for e in E)
                assert crossing+1e-10>=rho*log(2*w/k);cuts+=1
        # Explicit anchoring for color-disjoint spanning trees: padded columns
        # simplify to signed incidence matrices after the coordinate substitution.
        for dim in range(2,5):
            rows=[];anchor=0
            for k in range(dim):
                perm=list(range(w));rng.shuffle(perm)
                for i,j in zip(perm,perm[1:]):
                    z=[F(0)]*(dim*(w-1))
                    if i!=anchor:z[(i-1)*dim+k]=F(1)
                    if j!=anchor:z[(j-1)*dim+k]=F(-1)
                    rows.append(z)
            for j in range(len(rows)):
                u=next((h for h in range(j,len(rows)) if rows[h][j]),None)
                assert u is not None
                rows[j],rows[u]=rows[u],rows[j]
                for h in range(j+1,len(rows)):
                    a=rows[h][j]/rows[j][j]
                    if a:rows[h]=[b-a*c for b,c in zip(rows[h],rows[j])]
            pin_rows+=len(rows)
        trials+=1
    return trials,cuts,pin_rows

def main():
    rng=Random(65431);tests=0
    for _ in range(240):
        X=[tuple(rng.randrange(-4,5) for j in range(2)) for i in range(2)]
        Y=[tuple(rng.randrange(-4,5) for j in range(2)) for i in range(2)]
        p=F(rng.randrange(17),16);q=F(rng.randrange(17),16)
        for exponent in (1,2):
            ff=lambda x,y: sum(abs(a-b)**exponent for a,b in zip(x,y))
            s=solve2(p,q,point_cost(X,Y,ff))
            E=[]
            for v in ((1,0),(0,1),(1,1)):
                E.append(solve2(p,q,point_cost(X,Y,
                           lambda x,y:abs(sum(a*(b-c) for a,b,c in zip(v,x,y)))**exponent)))
            # Integer maps with no more than 2 atoms per side; for p=1
            # the ambient fixture uses the L1 coordinate equivalent norm.
            assert s<=2**24*sum(E)
            if not sum(E):assert not s
            tests+=1
    print("transport panels / lower projections / color graphs / cuts / anchoring rows:",
          tests,switch_lower(),*graph_fixtures(rng))
main()
