"""Verify the tie-free parsimonious map against a blind triple partitioner."""
from itertools import combinations,permutations
from functools import lru_cache
from random import Random

def encode(A,B,C):
    t,r=divmod(sum(A+B+C),len(A))
    if not t or r or max(C)>=t:return (2,3,6),None
    D=max(t,*A,*B,*C); M=3*D+1
    return tuple(sorted((M+a for a in A)))+tuple(sorted((3*M+b for b in B)))+tuple(sorted((4*M+t-c for c in C))),t
def source(A,B,C,t):
    if t is None:return set()
    return {tuple(zip(A,Bp,Cp)) for Bp in permutations(B) for Cp in permutations(C)
            if all(a+b+c==t for a,b,c in zip(A,Bp,Cp))}
@lru_cache(None)
def target(steps):
    if not steps:return ((),)
    x=steps[0]
    out=[]
    for j,y in enumerate(steps[1:],1):
        for k,z in enumerate(steps[j+1:],j+1):
            if x+y!=z:continue
            R=steps[1:j]+steps[j+1:k]+steps[k+1:]
            for r in target(R):out.append(((x,y,z),)+r)
    return tuple(out)
def poly(steps):
    P={0:1}
    for x in steps:
        Q=dict(P)
        for a,c in P.items():Q[a+x]=Q.get(a+x,0)+c
        P=Q
    return P
I=[]
for n in (2,3):
    U=tuple(range(1,3*n+1))
    for A in combinations(U,n):
        for B in combinations(tuple(x for x in U if x not in A),n):
            C=tuple(x for x in U if x not in A+B)
            I.append((A,B,C))
rng=Random(1265)
for n in (2,3,4):
    for _ in range(120):
        xs=rng.sample(range(1,60),3*n)
        A,B,C=(tuple(sorted(xs[i:i+n])) for i in range(0,3*n,n))
        I.append((A,B,C))
# A small separately supplied instance with two distinct exact covers.
I.append(((1,2,3),(4,5,6),(10,11,12)))
checked=0; allmatches=0; multiple=0; explicit=0; positive=0; invalid=0
for A,B,C in I:
    s,t=encode(A,B,C)
    left=source(A,B,C,t); right=set(target(s))
    if t is None:
        assert not left and not right
        invalid+=1
    else:
        D=max(t,*A,*B,*C); M=3*D+1
        back={tuple((x-M,y-3*M,4*M+t-z) for x,y,z in mt) for mt in right}
        assert back==left
        assert len(s)==len(set(s))==3*len(A)
        for mt in right:
            for x,y,z in mt:
                assert z==x+y and set(poly((x,y,z)))=={0,x,y,z,x+z,y+z,2*z}
                assert poly((x,y,z))[z]==2
    if right: positive+=1
    if len(right)>1: multiple+=1
    allmatches+=len(right)
    if checked%49==0:
        P=poly(s)
        assert sum(P.values())==2**len(s) and max(P)==sum(s)
        assert all(x in P for x in s)
        for match in right:
            assert poly(tuple(y for x in match for y in x))==P
        explicit+=1
    checked+=1
print("source instances / arithmetic precheck no / nonempty / multiple / solutions / fully expanded laws:",checked,invalid,positive,multiple,allmatches,explicit)
