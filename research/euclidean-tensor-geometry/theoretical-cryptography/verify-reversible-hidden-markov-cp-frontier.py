#!/usr/bin/env python3
"""Small exact rational checks of the equilibrium lift identities."""
from fractions import Fraction as F
from itertools import product
from random import Random


def transpose(a):
    return list(map(list,zip(*a)))


def matmul(a,b):
    cols=transpose(b)
    return [[sum(x*y for x,y in zip(row,col) if x and y)
             for col in cols] for row in a]


def diag(v):
    return [[x if i==j else F(0) for j in range(len(v))] for i,x in enumerate(v)]


def madd(a,b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]


def mscale(a,c):
    return [[c*x for x in r] for r in a]


def gram(cols):
    return matmul(transpose(cols),cols)


def contract(T,n,w):
    h=len(w)
    return [[sum(w[r]*sum(T[i*h+r][j*h+s] for s in range(h))
                 for r in range(h)) for j in range(n)] for i in range(n)]


def make_refresh(pi,w,labels):
    n=len(pi)
    h=len(w)
    mass=[px*wh for px in pi for wh in w]
    lab=[labels[x][y] for x in range(n) for y in range(h)]
    totals={k:sum(m for bit,m in zip(lab,mass) if bit==k) for k in set(lab)}
    Pi=[[mass[j]/totals[lab[i]] if lab[i]==lab[j] else F(0)
         for j in range(n*h)] for i in range(n*h)]
    U=[mass[:] for _ in Pi]
    assert all(sum(row)==1 for row in Pi) and sum(mass)==1
    for i,j in product(range(n*h),repeat=2):
        assert mass[i]*Pi[i][j]==mass[j]*Pi[j][i]
        assert mass[i]*U[i][j]==mass[j]*U[j][i]
    assert matmul(Pi,Pi)==Pi
    assert matmul(Pi,U)==matmul(U,Pi)==U
    return Pi,U


def refine(weights):
    n,r=len(weights),len(weights[0])
    ends=[]
    breaks={F(0),F(1)}
    for row in weights:
        b=[F(0)]
        for x in row:
            b.append(b[-1]+x)
        assert b[-1]==1
        ends.append(b)
        breaks.update(b)
    breaks=sorted(breaks)
    atoms=[(x,y) for x,y in zip(breaks,breaks[1:])]
    w=[y-x for x,y in atoms]
    labels=[]
    for b in ends:
        z=[next(i for i in range(r) if b[i]<=(x+y)/2<b[i+1])
           for x,y in atoms]
        labels.append(z)
    assert len(w)<=1+n*(r-1) and all(x>0 for x in w)
    for row,z in zip(weights,labels):
        assert [sum(w[h] for h,j in enumerate(z) if i==j)
                for i in range(r)]==row
    return w,labels


rng=Random(20261128)
tests=0
defects=0
for n,r in ((2,1),(2,2),(3,2),(3,3),(4,2)):
    for _ in range(4):
        raw=[[rng.randrange(1,6) for _ in range(n)] for _ in range(r)]
        mass=sum(sum(v)**2 for v in raw)
        B=mscale(gram(raw),F(1,mass))
        pi=list(map(sum,B))
        weights=[[F(sum(v)*v[x],mass)/pi[x] for v in raw] for x in range(n)]
        w,labels=refine(weights)
        Pi,U=make_refresh(pi,w,labels)
        assert contract(Pi,n,w)==[[y/pi[x] for y in row] for x,row in enumerate(B)]
        assert contract(U,n,w)==[pi for _ in range(n)]
        for c,d in ((F(1,3),F(0)),(F(1,6),F(1,4))):
            I=diag([F(1)]*len(Pi))
            T=madd(madd(mscale(I,c),mscale(Pi,1-c-d)),mscale(U,d))
            P=contract(T,n,w)
            expected = [[c*(x==y)+(1-c-d)*B[x][y]/pi[x]+d*pi[y]
                         for y in range(n)] for x in range(n)]
            assert P==expected
            # Two-time law from independent equilibrium initialization,
            # not a hidden reset after the first time.
            D1=madd(contract(matmul(T,T),n,w),mscale(matmul(P,P),-1))
            E=[[sum(T[i][j] for j in range(y*len(w),(y+1)*len(w)))
                -P[i//len(w)][y] for y in range(n)] for i in range(len(T))]
            vals=[pi[x]*v for x in range(n) for v in w]
            D2=matmul(matmul(transpose(E),diag(vals)),E)
            assert D2==matmul(diag(pi),D1)
            tests+=1
            defects+=int(any(D1[x][x]>0 for x in range(n)))
assert defects>0


cyclic_tests=0
for q in (3,4,5):
    r=2
    cols=[[rng.randrange(0,5) for x in range(q)] for l in range(r)]
    assert all(sum(col) for col in cols)
    m=sum(sum(col)**2 for col in cols)
    pi=[F(1,q)]*q
    hidden=[(l,z) for l in range(r) for z in range(q) if cols[l][-z%q]]
    w=[F(sum(cols[l])*cols[l][-z%q],m) for l,z in hidden]
    lab=[[(l,(x+z)%q) for l,z in hidden] for x in range(q)]
    Q,_=make_refresh(pi,w,lab)
    sgn=lambda x,y: sum(col[(x-g)%q]*col[(y-g)%q] for col in cols for g in range(q))
    assert contract(Q,q,w)==[[F(sgn(x,y),m) for y in range(q)] for x in range(q)]
    h=len(w)
    shift = [((x+1)%q)*h+i for x in range(q) for i in range(h)]
    assert all(Q[i][j]==Q[shift[i]][shift[j]] for i,j in product(range(q*h),repeat=2))
    cyclic_tests+=1


q=5
v=[1,2,1,0,0]
orbit=[[v[(i-j)%q] for i in range(q)] for j in range(q)]
P=mscale(gram(orbit),F(1,16))
assert P[0]==[F(x,16) for x in (6,4,1,1,4)]
assert all(sum(row)==1 and all(x>0 for x in row) for row in P)
# Positive definiteness checked by pivots, independent of the Fourier claim.
a=[row[:] for row in P]
for i in range(q):
    assert a[i][i]>0
    for j in range(i+1,q):
        alpha=a[j][i]/a[i][i]
        a[j]=[x-alpha*y for x,y in zip(a[j],a[i])]
H=[[1-2*((i-j)%q in (1,q-1)) for j in range(q)] for i in range(q)]
hs=lambda v:sum(H[i][j]*v[i]*v[j] for i in range(q) for j in range(q))
assert all(hs(v)==0 for v in orbit)
hits=0
for v in product(range(5),repeat=q):
    assert hs(v)>=0
    hits+=1
assert sum(H[i][j]*P[i][j] for i in range(q) for j in range(q))==0
assert sum(H[i][i] for i in range(q))==5

print("PASS exact visible lift projections and two-lag defects",tests,defects)
print("PASS translation invariant constructions",cyclic_tests)
print("PASS Horn boundary factor, pivots and finite simplex fixtures",hits)
