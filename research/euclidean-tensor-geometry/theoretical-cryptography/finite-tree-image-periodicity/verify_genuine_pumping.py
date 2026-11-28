"""Exact genuine branching splice and observable periodicity fixtures."""
from fractions import Fraction as Q
from itertools import product
from math import lcm

# A signed additive grade whose true path products depend on sibling type.
def ev(t):
    op,*kids=t
    if op=="A": return 1,0
    if op=="B": return -1,0
    p,x=ev(kids[0])
    if op=="U": return p,x+p
    if op=="R": return -p,-x
    q,y=ev(kids[1]); return p*q,q*x+p*y
def annotate(t,P=1,path=(),ns=None):
    if ns is None: ns={}
    p,x=ev(t)
    op,*kids=t
    ns[path]=(p,P,P*p if op=="U" else 0)
    for j,u in enumerate(kids):
        c=-1 if op=="R" else ev(kids[1-j])[0] if op=="J" else 1
        annotate(u,P*c,path+(j,),ns)
    return ns
def side(k,sign):
    t=("A" if sign>0 else "B",)
    for _ in range(k): t=("U",t)
    return t
def block(z,S):
    for t in reversed(S):
        z=("J",t,z)
    return z
def rep(t,S,n):
    for _ in range(n):
        t=block(t,S)
    return t
loops=0; repeats=0; pathweights=0
for a,b,c,d in product(range(3),repeat=4):
    if a+b+c+d==0:
        continue
    for signs in ((1,1,1,1),(-1,1,-1,1),(-1,-1,-1,-1)):
        S=tuple(side(k,p) for k,p in zip((a,b,c,d),signs))
        t=side(2,-1)
        one=block(t,S)
        tt=("R",one) # fixed actual outer context
        A=annotate(tt)
        root=(0,); hole=root+(1,)*len(S)
        assert A[root][:2]==A[hole][:2]  # repeat genuinely compatible
        w=sum(z[2] for z in A.values())
        removed=sum(z[2] for j,z in A.items() if j[:len(root)]==root and j[:len(hole)]!=hole)
        assert removed==(a+b+c+d)
        for n in range(8):
            B=("R",rep(t,S,n))
            G=annotate(B)
            y=ev(B)[1]
            assert y==sum(z[2] for z in G.values())==w+(n-1)*removed
            repeats+=1; pathweights+=len(G)
        loops+=1

# Periodic identity on genuine one-hole matrices: nilpotent/roots/k-level Jordan.
def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
def power(A,m):
    R=tuple(tuple(int(i==j) for j in range(len(A))) for i in range(len(A)))
    while m:
        if m&1: R=mm(R,A)
        A=mm(A,A)
        m//=2
    return R
q=lcm(*range(1,9))   # d=2 and K=Q => lcm up to 2*(2)^2
fixtures=[
 (((0,1),(0,0)),True), (((-1,0),(0,0)),True),
 (((0,-1),(1,0)),True), (((0,-1),(1,-1)),True),
 (((1,1),(0,1)),False), (((-1,1),(0,-1)),False),
 (((Q(1,2),0),(0,1)),False), (((1,1),(0,-1)),True)
]
false_observable=0
for A,periodic in fixtures:
    D=power(A,2); E=power(A,2+q)
    assert (D==E)==periodic
    for i,j in product(range(2),repeat=2):
        if D[i][j]!=E[i][j]:
            vals=[power(A,n)[i][j] for n in range(32)]
            assert len(set(vals))>=15
            false_observable+=1

# Finite image need not be lattice valued in a prescribed lattice. Bounded
# infinite image is different: 2^-n passes an Archimedean cap but is not periodic.
g={Q(1,3),Q(-1,3)}
assert {-x for x in g}==g
xs=[Q(1,2)**n for n in range(40)]
assert max(xs)==1 and len(set(xs))==40
print("actual repeated context seams:",loops,"; affine stream panels:",repeats,"; decorated path products:",pathweights)
print("exact number-field periodicity patterns:",len(fixtures),"; visible infinite stream pairs:",false_observable)

# Positive-characteristic witnesses over F_2(t). Polynomial numerators suffice:
# encode a polynomial over F_2 by its coefficient bit mask (t is mask 2).
def pmul(a,b):
    z=0
    while b:
        if b&1: z^=a
        a<<=1
        b>>=1
    return z
def xorsum(seq):
    out=0
    for x in seq: out^=x
    return out
def mm2(A,B):
    return tuple(tuple(xorsum(pmul(x,y) for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def power2(A,m):
    I=tuple(tuple(int(i==j) for j in range(len(A))) for i in range(len(A)))
    for _ in range(m):
        I=mm2(A,I)
    return I
period2=0
for u in range(16):
    for A,yes in (
      (((1,u),(0,1)),True), (((0,u),(0,0)),True), (((0,1),(1,1)),True),
      (((2,u),(0,1)),False), (((2,0),(u,0)),False)):
        assert (power2(A,8)==power2(A,2))==yes
        period2+=1

# A single simple 2-by-2 block acting with multiplicity two: the usual
# full trace vanishes identically, while the block trace has full Gram rank.
def unit(i,j):
    return tuple(tuple(int((r,c)==(i,j)) for c in range(2)) for r in range(2))
def duplicate(A):
    return tuple(tuple(A[i%2][j%2] if i//2==j//2 else 0 for j in range(4)) for i in range(4))
units=[unit(i,j) for i,j in product(range(2),repeat=2)]
simple_pairs=0
for A,B in product(units,repeat=2):
    C=mm2(A,B); D=mm2(duplicate(A),duplicate(B))
    assert xorsum(D[i][i] for i in range(4))==0
    simple_pairs+=C[0][0]^C[1][1]
assert simple_pairs==4

# Branching with finitely many local F_2(t)-valued increments really has
# a finite prime-field span, despite an infinite outside coefficient field.
S={0,2,2**3+1,2**4+2**2,2**5+2}
while True:
    T={u^v for u,v in product(S,repeat=2)}
    if T==S: break
    S=T
assert len(S)==16
print("F2(t) periodicity panels:",period2,"; reduced trace matrix-unit pairs:",simple_pairs,"; finite prime-span values:",len(S))

# Distinct-value rank thresholds in the same synchronized coding.
def rank2(rows):
    rows=[list(x) for x in rows]
    h=0
    for j in range(len(rows[0])):
        i=next((i for i in range(h,len(rows)) if rows[i][j]),None)
        if i is None: continue
        rows[h],rows[i]=rows[i],rows[h]
        for i in range(h+1,len(rows)):
            if rows[i][j]:
                a,b=rows[h][j],rows[i][j]
                rows[i]=[pmul(a,x)^pmul(b,y) for x,y in zip(rows[i],rows[h])]
        h+=1
    return h
def powers2(x,r):
    V=[1]
    for _ in range(r): V.append(pmul(V[-1],x))
    return V
rank_cases=0
for s in range(1,15):
    X=[(i*i+3*i)%s for i in range(15)]+[0]
    for r in range(6):
        assert rank2([powers2(x,r) for x in X])==min(r+1,len(set(X)))
        rank_cases+=1
print("positive-characteristic distinct-image rank panels:",rank_cases)
