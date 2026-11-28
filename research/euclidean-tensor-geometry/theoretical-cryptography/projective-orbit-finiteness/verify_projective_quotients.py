"""Exact small-instance tests for the line algebra and faithful quotient.

This is not an implementation of matrix-group finiteness; finite fixture
images are closed by enumeration, and the infinite fixture has a word family.
"""
from fractions import Fraction as Q
from itertools import product
from collections import deque

def idn(n): return tuple(tuple(Q(i==j) for j in range(n)) for i in range(n))
def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
def mv(A,x): return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def tr(A): return tuple(zip(*A))
def inv(A):
    n=len(A);a=[list(r+s) for r,s in zip(A,idn(n))]
    for j in range(n):
        p=next(i for i in range(j,n) if a[i][j])
        a[j],a[p]=a[p],a[j]
        a[j]=[Q(x,a[j][j]) for x in a[j]]
        for i in range(n):
            if i!=j:a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return tuple(tuple(r[n:]) for r in a)
def nonzero_line(v):
    t=next(x for x in v if x)
    return tuple(Q(x,t) for x in v)
def flat(A):return tuple(x for r in A for x in r)
def unflat(v,n):return tuple(tuple(v[i*n:(i+1)*n]) for i in range(n))
def unit(n,i,j):
    return tuple(tuple(Q(a==i and b==j) for b in range(n)) for a in range(n))

def close_basis(seeds,moves):
    queue=deque(seeds); basis=[]; eliminants={}
    while queue:
        original=tuple(map(Q,queue.popleft()));w=list(original)
        for i,r in sorted(eliminants.items()):
            if w[i]:w=[x-w[i]*y for x,y in zip(w,r)]
        i=next((i for i,x in enumerate(w) if x),None)
        if i is None:continue
        eliminants[i]=[x/w[i] for x in w];basis.append(original)
        queue.extend(act(original) for act in moves)
    return basis
def closure(seed,moves,lim=20000):
    found={seed};queue=deque([seed])
    while queue:
        a=queue.popleft()
        for f in moves:
            b=f(a)
            if b not in found:
                found.add(b);queue.append(b)
                assert len(found)<=lim
    return found

def prepare(raw,v):
    G=tuple(tuple(tuple(map(Q,r)) for r in g) for g in raw)
    n0=len(v)
    bs=close_basis([v],[lambda x,g=g:mv(g,x) for g in G])
    n=len(bs);basis=tr(bs)
    # Independent pivot rows in the matrix with columns v_i.
    rows=[];sub=[]
    for i,r in enumerate(basis):
        if len(close_basis(sub+[r],[]))>len(sub):rows.append(i);sub.append(r)
    assert len(rows)==n
    back=inv(tuple(sub))
    forward=lambda x:mv(back,[x[i] for i in rows])
    G=tuple(tr(tuple(forward(mv(g,b)) for b in bs)) for g in G)
    gis=tuple(inv(g) for g in G)
    for g,gi in zip(G,gis):assert mm(g,gi)==idn(n)

    # Use the trace pairing for off-diagonal functionals. Its adjoint
    # conjugation is F -> g^{-1}Fg. The annihilator consists of diagonals.
    dual=close_basis([flat(unit(n,j,i)) for i,j in product(range(n),repeat=2) if i!=j],
                     [lambda x,g=g,gi=gi:flat(mm(mm(gi,unflat(x,n)),g))
                      for g,gi in zip(G,gis)])
    relations=[tuple(F[i*n+i] for i in range(n)) for F in dual]
    # A second implementation finds D directly from orbit supports later.
    def belongs(x):return all(sum(a*b for a,b in zip(F,x))==0 for F in relations)
    # On these tested n <= 4 fixtures enumerate 0/1 projected scalars.
    masks=[u for u in product((0,1),repeat=n) if belongs(u)]
    components=tuple(tuple(j for j in range(n) if all(u[i]==u[j] for u in masks))
                     for i in range(n))
    inds=[(i,j) for i,j in product(range(n),repeat=2) if j in components[i]]
    def act(g,gi,M):
        Z=mm(mm(g,M),gi)
        assert all(Z[i][j]==0 for i,j in product(range(n),repeat=2) if (i,j) not in inds)
        return tuple(Z[i][j] for i,j in inds)
    rep=tuple(tr(tuple(act(g,gi,unit(n,i,j)) for i,j in inds))
              for g,gi in zip(G,gis))
    return G,rep,components,masks,forward(v)
def signed_perm(permutation,sign=(1,1,1)):
    return tuple(tuple(sign[i] if j==permutation[i] else 0 for j in range(len(permutation)))
                 for i in range(len(permutation)))
fixtures=[
    ((((2,0),(0,3)),((0,2),(1,0))),(1,0),2,2),
    ((((0,-7),(7,0)),((4,0),(0,-4))),(1,2),4,4),
    ((signed_perm((1,2,0)),signed_perm((1,0,2)),signed_perm((0,1,2),(-1,1,1))),
     (1,2,4),24,24),
    ((((0,1,0,0),(1,0,0,0),(0,0,1,0),(0,0,0,1)),
      ((0,0,1,0),(0,0,0,1),(1,0,0,0),(0,1,0,0)),
      ((2,0,0,0),(0,2,0,0),(0,0,3,0),(0,0,0,3))),(1,2,0,0),4,8),
    ((((2,0,0),(0,3,0),(0,0,5)),((0,2,0),(1,0,0),(0,0,7))),(1,0,0),2,2),
]
lcount=gcount=0
for raw,v,nlines,nrep in fixtures:
    G,rep,components,masks,w=prepare(raw,v)
    assert len(G[0])==len(w)
    S=closure(nonzero_line(w),[lambda x,g=g:nonzero_line(mv(g,x)) for g in G])
    assert len(S)==nlines
    n=len(w)
    expected=[b for b in product((0,1),repeat=n)
              if all(len({b[i] for i,x in enumerate(z) if x})==1 for z in S)]
    assert masks==expected
    SS=sorted(S);lookup={a:i for i,a in enumerate(SS)}
    perms=[tuple(lookup[nonzero_line(mv(g,x))] for x in SS) for g in G]
    P=closure(tuple(range(nlines)),[lambda x,g=g:tuple(g[i] for i in x) for g in perms])
    H=closure(idn(len(rep[0])),[lambda x,g=g:mm(g,x) for g in rep])
    assert len(P)==len(H)==nrep
    lcount+=len(S);gcount+=len(H)
G,R,blocks,_,v=prepare((((-1,0),(0,1)),((-1,1),(0,1))),(0,1))
assert all(mm(g,g)==idn(2) for g in G) and blocks==((0,1),(0,1))
T=mm(G[0],G[1]);H=mm(R[0],R[1]);p=v;h=idn(len(R[0]));s1=set();s2=set()
for _ in range(80):
    s1.add(nonzero_line(p));s2.add(h);p=mv(T,p);h=mm(H,h)
assert len(s1)==len(s2)==80
print("finite quotient fixtures:",len(fixtures),"; direct orbit lines:",lcount,
      "; exact conjugation images:",gcount)
print("involutive generators, nonfinite mixed word distinct samples:",len(s1),len(s2))
