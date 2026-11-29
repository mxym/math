#!/usr/bin/env python3
"""Direct local determinantal path counts and maximum-profile counts."""
from itertools import combinations, product


def ring(q,L,mode):
    R=q**L
    if mode=="mixed":
        return [bytearray((a*b)%R for b in range(R)) for a in range(R)]
    def mul(a,b):
        vals=[0]*L
        for i in range(L):
            for j in range(L-i):
                vals[i+j]+=(a//q**i%q)*(b//q**j%q)
        return sum(z%q*q**i for i,z in enumerate(vals))
    return [bytearray(mul(a,b) for b in range(R)) for a in range(R)]


def count_path(q,L,mode):
    T=ring(q,L,mode)
    u=range(0,q**L,q);v=range(1,q**L,q);w=range(2,q**L,q)
    anchor1=tuple(product(v,u))
    # Make the second same-direction anchor a different scalar when possible.
    anchor_same=tuple(product(w if q>2 else v,u))
    anchor_diff=tuple(product(u,v))
    same=diff=0
    for a,b in product(u,repeat=2):
        A=sum(T[a][d]==T[b][c] for c,d in anchor1)
        B=sum(T[a][d]==T[b][c] for c,d in anchor_same)
        C=sum(T[a][d]==T[b][c] for c,d in anchor_diff)
        same+=A*B
        diff+=A*C
    return same,diff,len(tuple(u))**6


cases=[(2,L,mode) for L in range(1,6) for mode in ("mixed","equal")]
cases += [(3,L,mode) for L in range(1,5) for mode in ("mixed","equal")]
cases += [(5,L,mode) for L in range(1,4) for mode in ("mixed","equal")]
sum_raw=0
for q,L,mode in cases:
    same,diff,c=count_path(q,L,mode)
    assert diff==q**(4*L-4) and same==(1+(q-1)*(L-1))*diff
    sum_raw+=c
# The script adds completion counts at each middle column without
# materializing all triples; sum_raw records the corresponding sample spaces.
print("path with fixed residue:",len(cases),"ring panels;",
      sum_raw,"candidate triples per pattern (via completion counts)")


def val(n,E,m,L,a):
    W=0
    cc=list(range(n))
    for weight,(i,j) in sorted((L-a[i]-a[j],(i,j)) for i,j in E)[::-1]:
        if weight<=0:
            break
        b,d=cc[i],cc[j]
        if b!=d:
            cc=[b if z==d else z for z in cc]
            W+=weight
    return m*sum(a)+(m-1)*W


E=((0,1),(1,2))
for L in range(1,51):
    # Closure allows the central zero-residue vertex to have valuation zero.
    z=[val(3,E,2,L,(0,t,0)) for t in range(L+1)]
    assert set(z)=={2*L}  # all profiles for equal anchors
    assert val(3,E,2,L,(0,L,0))==2*L  # only eligible one for distinct anchors
E=tuple(combinations(range(4),2))
full=0
for L in range(1,14):
    X=[(val(4,E,3,L,a),a) for a in product(range(L+1),repeat=4)]
    v=min(c for c,a in X)
    assert v==6*L and [a for c,a in X if c==v]==[(t,)*4 for t in range(L//2+1)]
    full+=1
print("optimal closure profiles:",50,"path lengths;",full,"full K4 envelopes")
