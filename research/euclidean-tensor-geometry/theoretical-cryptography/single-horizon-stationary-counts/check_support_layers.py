from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random

def mons(s,r):
    if s==1:
        yield (r,)
    else:
        for v in range(r+1):
            for tail in mons(s-1,r-v):
                yield (v,)+tail

def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def quot(D,U,s,L):
    zero=(0,)*s
    assert D[zero]==1
    terms=[(a,z) for a,z in D.items() if a!=zero and z]
    G={}
    for r in range(L+1):
        for a in mons(s,r):
            v=U.get(a,0)
            for b,q in terms:
                if any(x<y for x,y in zip(a,b)):continue
                v-=q*G.get(tuple(x-y for x,y in zip(a,b)),0)
            if v:G[a]=v
    return G

def lay(g,k):return {m:q for m,q in g.items() if sum(m)==k and q}
def zero(s):return (0,)*s
def axis(s,i,r):return tuple(r if t==i else 0 for t in range(s))

rng=Random(20912)
panels=agrees=separates=coefficients=0
for s in (2,3,4):
    for p in range(4):
        D={zero(s):F(1)}
        for h in range(1,s+1):
            for S in combinations(range(s),h):
                z=tuple(int(i in S) for i in range(s))
                D[z]=F(-rng.randrange(1,8) if h==1 else rng.randrange(-6,7),11)
        z=(1,)*s
        a=-D[axis(s,0,1)]
        delta=F(rng.choice([-5,-3,2,4]),13)
        c=F(rng.randrange(1,10),3)
        Dp=dict(D);Dp[z]+=delta
        for L in range(2*s,3*s+3):
            r=L-s
            U={v:q*(1-F(sum(v),1)/c) for v,q in D.items()}
            U[z]-=L*delta/(2*c)
            Up=dict(U);Up[z]+=delta*(1+r/c)
            G=lay(quot(D,U,s,L),L);Gp=lay(quot(Dp,Up,s,L),L)
            if L<3*s:
                assert G==Gp
                agrees+=1
            else:
                t=L-3*s
                w=plus((3,)*s,axis(s,0,t))
                test=delta**3/(2*c)*a**t*(s*comb(t+3,3)-(s-1)*comb(t+2,3))
                assert test and Gp.get(w,0)-G.get(w,0)==test
                separates+=1
            panels+=1
            coefficients+=len(set(G)|set(Gp))
print("Formal support panels / exact same-layer collisions / third-layer separations / coefficient checks:",panels,agrees,separates,coefficients)
