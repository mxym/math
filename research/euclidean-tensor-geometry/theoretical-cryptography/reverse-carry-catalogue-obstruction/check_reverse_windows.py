from fractions import Fraction as Q
from itertools import product
from random import Random

def reconstruct(seed,r,L):
    if len(seed)<2*r:
        return list(seed)
    rows=[[Q(seed[i+j]) for j in range(r)]+[Q(seed[i+r])] for i in range(r)]
    pivots=[]
    i=0
    for j in range(r):
        p=next((p for p in range(i,r) if rows[p][j]),None)
        if p is None: continue
        rows[p],rows[i]=rows[i],rows[p]
        u=rows[i][j]
        rows[i]=[z/u for z in rows[i]]
        for s in range(r):
            if s!=i:
                u=rows[s][j]
                rows[s]=[a-u*b for a,b in zip(rows[s],rows[i])]
        pivots.append(j)
        i+=1
    assert all(not row[-1] for row in rows[i:])
    c=[Q(0)]*r
    for p,row in zip(pivots,rows):
        c[p]=row[-1]
    a=list(seed[:r])
    while len(a)<L:
        a.append(sum(x*y for x,y in zip(c,a[-r:])))
    return a

def raw_from_carry(b,d,u):
    c=u[::-1]
    return [v+b*cj-cprev for v,cj,cprev in zip(d,c,[0]+c)]

def exact_carry(b,w):
    a=0
    dd=[]
    cc=[]
    for wj in w:
        a,j=divmod(wj+a,b)
        dd.append(j)
        cc.append(a)
    return dd,cc[::-1]

rng=Random(25187)
panels=degenerate=0
for r in range(1,7):
    for depth in range(1,45):
        s=[Q(rng.randrange(5),rng.randrange(1,4)) for _ in range(r)]
        c=[Q(rng.randrange(-3,4),rng.randrange(1,5)) for _ in range(r)]
        if depth%4==0:
            c[0]=0
            degenerate+=1
        n=2*r+depth
        while len(s)<n:
            s.append(sum(x*y for x,y in zip(c,s[-r:])))
        assert reconstruct(s[:2*r],r,n)==s
        panels+=1

sharp=coeffs=0
for b,r in product(range(2,21),range(2,19)):
    L=2*r+1
    u=[int(i==r-1) for i in range(L)]
    v=[int(i%r==r-1) for i in range(L)]
    assert u[:2*r-1]==v[:2*r-1] and u[2*r-1]!=v[2*r-1]
    assert u[0]==v[0]==u[-1]==v[-1]==0
    d=[b-1]*L
    for a in (u,v):
        w=raw_from_carry(b,d,a)
        assert min(w)>=0
        assert sum(wj*b**j for j,wj in enumerate(w))==b**L-1
        assert exact_carry(b,w)==(d,a)
        assert reconstruct(a[:2*r],r,L)==a
        coeffs+=L
    sharp+=1

print("Rational recurrence panels / singular companion panels:",
      panels,degenerate)
print("Admissible short-window collisions / raw coefficient checks:",sharp,coeffs)
