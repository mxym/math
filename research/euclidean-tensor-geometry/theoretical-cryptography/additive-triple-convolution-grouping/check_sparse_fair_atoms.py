"""Exercise exact sparse fair-atom extraction and the occurrence matching map."""
from fractions import Fraction
from itertools import combinations,combinations_with_replacement
from functools import lru_cache

def build(steps):
    f={0:1}
    for x in steps:
        g=dict(f)
        for k,v in f.items():g[k+x]=g.get(k+x,0)+v
        f=g
    return f
def extract(P):
    f=dict(P)
    cap=len(P)-1
    out=[]
    while len(f)>1:
        if len(out)==cap:return None
        a=min(x for x in f if x>0)
        out.append(a)
        g={}
        while f:
            k=min(f); z=f.pop(k)
            if z<=0:return None
            g[k]=z
            t=f.get(k+a,0)-z
            if t<0:return None
            if t:f[k+a]=t
            elif k+a in f:del f[k+a]
        f=g
    return tuple(out) if f=={0:1} else None
D=[1,2,3,5,7,8,10,11,2**94+3,2**96+17]
checked=0; false=0; binary=0; rational=0
for k in range(6):
    for steps in combinations_with_replacement(D,k):
        P=build(steps)
        assert extract(P)==steps
        s=tuple(Fraction(x,113) for x in steps)
        assert extract(build(s))==s
        rational+=1
        checked+=1
        if steps:
            Q=dict(P); Q[max(Q)]+=Fraction(1,2)
            assert extract(Q) is None
            false+=1
            binary+=max(P).bit_length()>94
# Direct primal comparison: index-matching and multisets of allowed pairs.
def may(a,b):
    return (a+b)%3==0 or a==b
@lru_cache(None)
def graph_match(V):
    if not V:return True
    if len(V)%2:return False
    return any(may(V[0],V[j]) and graph_match(V[1:j]+V[j+1:])
               for j in range(1,len(V)))
P=[(i,j) for i in range(1,5) for j in range(i,5) if may(i,j)]
possible=set()
for k in range(5):
    for p in combinations_with_replacement(P,k):
        possible.add(tuple(sorted(a for x in p for a in x)))
paircases=0
for k in range(9):
    for v in combinations_with_replacement(range(1,5),k):
        assert (v in possible)==graph_match(v)
        paircases+=1
print("fair products / rational grids / rejected perturbed laws / large binary exponents / pair partitions:",checked,rational,false,binary,paircases)
