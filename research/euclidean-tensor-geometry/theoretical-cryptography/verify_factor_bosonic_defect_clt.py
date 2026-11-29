#!/usr/bin/env python3
"""Exact dense two-body defect checks and displaced-squeeze Taylor coefficients."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import factorial
from collections import defaultdict
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

O=(Q(0),Q(0))
P=(Q(1),Q(0))
I=(Q(0),Q(1))

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def conj(a): return (a[0],-a[1])
def scl(a,t): return (a[0]*t,a[1]*t)
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def n2(a): return a[0]**2+a[1]**2
def nz(a): return a!=O

def ad(d,x,z):
    d[x]=add(d.get(x,O),z)

def clean(d):
    return {x:z for x,z in d.items() if nz(z)}

def norm(v,bos=False):
    out=Q(0)
    for x,z in v.items():
        q=n2(z)
        if bos:
            for n in x:
                q*=factorial(n)
        out+=q
    return out

def apply_loc(v,A,j):
    w={}
    for x,z in v.items():
        for y,r in enumerate(A):
            c=r[x[j]]
            if nz(c):
                ad(w,x[:j]+(y,)+x[j+1:],mul(c,z))
    return clean(w)

def make_A(d,rng):
    A=[[O]*d for _ in range(d)]
    for i in range(1,d):
        A[i][i]=(Q(rng.randrange(-4,5),11),Q(0))
    for i,j in combinations(range(d),2):
        a=(Q(rng.randrange(-6,7),13),Q(rng.randrange(-5,6),17))
        A[i][j]=a
        A[j][i]=conj(a)
    return A

def onsite(v,D):
    w={}
    for j,H in enumerate(D):
        for x,z in apply_loc(v,H,j).items():
            ad(w,x,z)
    return clean(w)

def twins(v,A,J):
    w={}
    for (i,a,j,c),coef in J.items():
        u=apply_loc(apply_loc(v,A[i][a],i),A[j][c],j)
        for x,z in u.items():
            ad(w,x,scl(z,coef))
    return clean(w)

def create_i(w,x,z,mode,g,up):
    if not nz(g) or not nz(z):
        return
    a=list(x)
    a[mode]+=1 if up else -1
    if a[mode]>=0:
        ad(w,tuple(a),scl(mul(z,g),1 if up else x[mode]))

def lin(v,e):
    w={}
    for x,z in v.items():
        for a,g in e.items():
            create_i(w,x,z,a,g,True)
            create_i(w,x,z,a,conj(g),False)
    return clean(w)

def pair(v,Qm,up=None):
    w={}
    for x,z in v.items():
        for (a,b),g in Qm.items():
            if up is not False:
                y=list(x)
                y[a]+=1
                y[b]+=1
                ad(w,tuple(y),mul(z,g))
            if up is not True:
                y=list(x)
                y[a]-=1
                y[b]-=1
                if min(y[a],y[b])>=0:
                    n=x[a]*(x[b]-(a==b))
                    ad(w,tuple(y),scl(mul(z,conj(g)),n))
    return clean(w)

def lift(v,d):
    return {tuple(int(site==a) for site in x for a in range(1,d)):z
            for x,z in v.items()}

def occ(x,d):
    return [sum(x[j:j+d-1]) for j in range(0,len(x),d-1)]

def legit(x,d):
    return max(occ(x,d))<=1

rng=Random(172429)
legal=0
onecoll=0
twocoll=0
fixtures=0
for d,k in [(2,4),(3,3),(3,4)]:
    for rep in range(4):
        A=[[make_A(d,rng) for a in range(2)] for j in range(k)]
        D=[make_A(d,rng) for j in range(k)]
        J={(i,a,j,c):Q(rng.randrange(-5,6),11)
             for i,j in combinations(range(k),2)
             for a,c in product(range(2),repeat=2)}
        e={(d-1)*i+u-1:E[u][0] for i,E in enumerate(D) for u in range(1,d)}
        Qm={}
        for (i,a,j,c),coef in J.items():
            for u,v in product(range(1,d),repeat=2):
                ad(Qm,((d-1)*i+u-1,(d-1)*j+v-1),
                   scl(mul(A[i][a][u][0],A[j][c][v][0]),coef))
        Qm=clean(Qm)
        vac={(0,)*k:P}
        bv=clean({**lin(lift(vac,d),e),**pair(lift(vac,d),Qm)})
        H=onsite(vac,D)
        for x,z in twins(vac,A,J).items():
            ad(H,x,z)
        assert lift(clean(H),d)==bv
        assert norm(H)==sum(n2(x) for x in e.values())+sum(n2(x) for x in Qm.values())
        all_sites=list(product(range(d),repeat=k))
        for x in rng.sample(all_sites,min(len(all_sites),40)):
            m=sum(j!=0 for j in x)
            old={j for j,a in enumerate(x) if a}
            ev=lift({x:P},d)
            for kind in ['line','pair']:
                if kind=='line':
                    phys=onsite({x:P},D)
                    f=lin(ev,e)
                    step=1
                else:
                    phys=twins({x:P},A,J)
                    f=pair(ev,Qm)
                    step=2
                A0=lift({y:z for y,z in phys.items()
                         if abs(sum(j!=0 for j in y)-m)==step},d)
                assert A0=={y:z for y,z in f.items() if legit(y,d)}
                legal+=len(A0)
                for o in f:
                    if legit(o,d): continue
                    a=occ(o,d)
                    assert sum(a)==m+step
                    collision={j for j,g in enumerate(a) if g>1}
                    assert 1<=len(collision)<=2 and collision<=old
                    if len(collision)==1:
                        onecoll+=1
                    else:
                        twocoll+=1
        fixtures+=1

# Normal-form pair commutator in unnormalized bosonic occupation coordinates.
for v in product(range(4),repeat=3):
    C={(0,0):(Q(1,5),Q(1,11)),(1,1):(Q(2,7),Q(0)),(2,2):(Q(-3,13),Q(0))}
    p=pair(pair({v:P},C,True),C,False)
    q=pair(pair({v:P},C,False),C,True)
    for x,z in q.items():
        ad(p,x,scl(z,-1))
    g=sum(n2(C[(j,j)])*(4*v[j]+2) for j in range(3))
    assert clean(p)=={v:(g,Q(0))}

# Series arithmetic over exact rational-complex coefficients.
n=8
def zero(): return [O]*(n+1)
def sa(a,b): return [add(x,y) for x,y in zip(a,b)]
def sm(a,b):
    return [sumc(mul(a[j],b[k-j]) for j in range(k+1)) for k in range(n+1)]
def ss(a,c): return [mul(z,c) for z in a]
def sumc(xs):
    s=O
    for x in xs:s=add(s,x)
    return s

def sf(a,c):
    return ss(a,(Q(c),Q(0)))

def shift(a,j):return [O]*j+a[:n+1-j]
def inv(a):
    assert a[0][1]==0 and a[0][0]!=0
    b=zero()
    b[0]=(1/a[0][0],Q(0))
    for j in range(1,n+1):
        b[j]=scl(sumc(mul(a[k],b[j-k]) for k in range(1,j+1)),-b[0][0])
    return b

def log(a):
    assert a[0]==P
    h=a[:]
    h[0]=O
    g=[P]+[O]*n
    out=zero()
    for i in range(1,n+1):
        g=sm(g,h)
        out=sa(out,sf(g,Q((-1)**(i+1),i)))
    return out

def make_exp(a):
    return [(a**j/Q(factorial(j)),Q(0)) for j in range(n+1)]

def mode_log(a,U,W):
    o=make_exp(a)
    os=sm(o,o)
    os[0]=add(os[0],P)
    cosh=sf(sa(o,make_exp(-a)),Q(1,2))
    alpha=shift([(a**j/Q(factorial(j+1)),Q(0)) for j in range(n+1)],1)
    beta=shift([(a**j/Q(factorial(j+2)),Q(0)) for j in range(n+1)],2)
    alpha2=sm(alpha,alpha)
    A=sf(log(cosh),Q(-1,2))
    t=sf(o,-W)
    t[0]=add(t[0],(Q(0),U))
    return sa(sa(A,sf(alpha2,-W*W)),sa(ss(beta,(Q(0),2*U*W)),
               sm(sm(alpha2,sm(t,t)),inv(os))))

taylor=0
for a,U,W in [(Q(0),Q(13,5),Q(-7,5)),(Q(2,5),Q(4,9),Q(5,8)),
              (Q(-7,13),Q(50),Q(1,9)),(Q(3,4),Q(0),Q(0)),
              (Q(1,2),Q(0),Q(-11,15))]:
    V={(0,):P}
    e={0:(U,W)}
    Qm={(0,0):(Q(0),a/2)}
    phi=[P]
    for j in range(1,n+1):
        res=lin(V,e)
        for b,z in pair(V,Qm).items():
            ad(res,b,z)
        V=clean(res)
        phi.append(scl(mul(V.get((0,),O),[P,I,scl(P,-1),scl(I,-1)][j%4]),
                       Q(1,factorial(j))))
    L=log(phi)
    an=mode_log(a,U,W)
    assert L==an
    assert L[2]==(-a*a/4-(U*U+W*W)/2,Q(0))
    taylor+=1
assert min(legal,onecoll,twocoll)>0
print("PASS dense-qudit legal, one/double collision transfers",fixtures,legal,onecoll,twocoll)
print("PASS normalized sector pair commutators",64)
print("PASS displaced-squeeze exact Taylor through degree eight",taylor)
