from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import prod

def diff(a,b): return tuple(x-y for x,y in zip(a,b))

@lru_cache(None)
def rank(rows):
    if not rows: return 0
    mat=[list(map(Fraction,row)) for row in rows]
    i=0
    for j in range(len(mat[0])):
        k=next((z for z in range(i,len(mat)) if mat[z][j]),None)
        if k is None: continue
        mat[k],mat[i]=mat[i],mat[k]
        for z in range(i+1,len(mat)):
            c=mat[z][j]/mat[i][j]
            mat[z]=[a-c*b for a,b in zip(mat[z],mat[i])]
        i+=1
        if i==len(mat): break
    return i

def canon(u):
    v=tuple(u)
    neg=tuple(-x for x in v)
    return min(v,neg)

def structure(A):
    D=sorted({canon(diff(a,b)) for a,b in combinations(A,2)})
    def close(ids):
        b=tuple(D[i] for i in sorted(ids))
        r=rank(b)
        return frozenset(i for i,x in enumerate(D) if rank(b+(x,))==r)
    F={close(J) for r in range(len(A[0])+1) for J in combinations(range(len(D)),r)}
    ind={u:i for i,u in enumerate(D)}
    def parts(V):
        rem=set(range(len(A)))
        out=[]
        while rem:
            i=min(rem)
            cl=sorted(j for j in rem if i==j or ind[canon(diff(A[i],A[j]))] in V)
            out.append(cl);rem.difference_update(cl)
        return out
    return F,close,parts,{V:rank(tuple(D[i] for i in sorted(V))) for V in F}

def lift(blocks,w):
    mw=[sum(w[i] for i in block) for block in blocks]
    return Fraction(prod(x**x for x in mw),prod(x**x for x in w))

def exact_max_family(A,w):
    F,C,P,R=structure(A)
    H={V:lift(P(V),w) for V in F}
    links=0; cases=0
    for a in F:
        for b in F:
            meet=a&b
            join=C(a|b)
            assert meet in F and R[meet]+R[join]<=R[a]+R[b]
            assert H[meet]*H[join]>=H[a]*H[b]
            links+=1
    # Every ratio b below encodes c=2 log(b)/(sum w).
    for u in F:
        prev=u
        for t in map(Fraction,[1,2,3,4,5,7,8,10,12,16,32,64,128]):
            val={v:H[v]/t**R[v] for v in F if v<=u}
            hi=max(val.values())
            opt=[v for v,z in val.items() if z==hi]
            top=frozenset.union(*opt)
            assert top in opt and top<=prev
            prev=top;cases+=1
    return len(F),links,cases

panels=[
    (((0,0),(1,0),(0,1),(1,1)),(9,3,4,3)),
    (((0,0),(1,1),(1,-1),(2,0)),(7,7,1,1)),
    (((0,0),(1,0),(2,0),(0,1),(1,2)),(5,3,1,2,6)),
    (((0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,1,1)),(4,1,5,2,7)),
    (((0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,2,2)),(9,1,3,2,5,4)),
]
tot=[0,0,0]
for A,w in panels:
    ans=exact_max_family(A,w)
    tot=[a+b for a,b in zip(tot,ans)]
print("finite difference flats / supermodularity pairs / nested optimizer panels:",*tot)

tested=0
for k in range(2,6):
    A=tuple(tuple(int(i==j) for j in range(k-1)) for i in range(k))
    F,C,P,R=structure(A)
    for ws in [tuple(range(k,0,-1)),tuple(range(1,k+1)),tuple([2]*k),tuple(i*i+1 for i in range(k))]:
        w=sorted(ws,reverse=True)
        for r in range(k):
            best=max(lift(P(v),ws) for v in F if R[v]==r)
            candidate=lift([list(range(r+1))]+[[j] for j in range(r+1,k)],w)
            assert best==candidate
            tested+=1
print("simplex majorizing quotient profiles:",tested)

A=((0,0),(1,1),(1,-1),(2,0))
w=(7,7,1,1)
F,C,P,R=structure(A)
H={V:lift(P(V),w) for V in F}
h1=Fraction(2**16);h2=Fraction(8**16,7**14)
assert list(sorted(max(H[v] for v in F if R[v]==r) for r in [0,1,2]))==[1,h1,h1*h2]
for t in map(Fraction,[1,2,128,2048,8192,32768,65536,131072]):
    assert max(H[v]/t**R[v] for v in F)==max(1,h1/t)*max(1,h2/t)
print("skew independent product profile checks:",8)
