#!/usr/bin/env python3
"""Exact checks of coarsening, anchored translation, and transport margins."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from random import Random

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def powerdot(a,x): return sum(t*x**(i+1) for i,t in enumerate(a))
def rowbasis(forms):
    basis={}
    for f in forms:
        v=list(map(Q,f))
        for j,g in sorted(basis.items()):
            h=v[j]
            if h: v=[a-h*b for a,b in zip(v,g)]
        if not any(v): continue
        j=next(i for i,a in enumerate(v) if a)
        h=v[j]
        basis[j]=[a/h for a in v]
    return sorted(basis.items())
def reduce(f,b):
    v=list(map(Q,f))
    for i,g in b:
        h=v[i]
        if h: v=[a-h*x for a,x in zip(v,g)]
    return tuple(v)
def generic(z,family,r):
    b=rowbasis(x for x in family if abs(dot(x,z))<=r)
    obligations=[v for x in family if any(v:=reduce(x,b))]
    for t in range(1,len(z)*len(obligations)+2):
        h=Q(1,t+2)
        w=[v+r*Q(h**(i+1),8) for i,v in enumerate(z)]
        if any(dot(v,w)==0 for v in obligations): continue
        for i,g in reversed(b):
            w[i]=-sum(g[j]*w[j] for j in range(i+1,len(z)))
        assert all((dot(x,w)==0)==(not any(reduce(x,b))) for x in family)
        assert max(map(abs,sub(w,z)))<=65536*r
        return w,b
    raise AssertionError("all candidate perturbations blocked")

def law(X,U,m):
    out=defaultdict(int)
    for i,j,k in product(range(len(X)),repeat=3):
        out[X[j]-X[i],X[k]-X[i]]+=U[i]*U[j]*U[k]
    return out
def flips(A): return {(-x,-y):t for (x,y),t in A.items()}
def dist(A,B,n): return Q(sum(abs(A.get(k,0)-B.get(k,0)) for k in A.keys()|B.keys()),2*n)
def sym(A):
    B=flips(A)
    return {k:A.get(k,0)+B.get(k,0) for k in A.keys()|B.keys()}
def lumps(X,U):
    d=defaultdict(int)
    for x,u in zip(X,U): d[x]+=u
    return d
def shiftcost(X,Y,U,V,t,n):
    return dist(lumps(X,U),lumps([y+t for y in Y],V),n)
def best(X,Y,U,V,n):
    return min((shiftcost(X,Y,U,V,t,n),t)
               for t in {x-y for x in X for y in Y})
def couple_classes(X,Y,a,b,T):
    used=0
    for i,j in product(range(len(X)),range(len(Y))):
        if X[i]==Y[j]:
            w=min(a[i],b[j])
            T[i][j]+=w
            a[i]-=w; b[j]-=w
            used+=w
    return used
def linear_cost(X,Y,U,V):
    a,b=lumps(X,U),lumps(Y,V)
    xx=sorted(a.keys()|b.keys())
    return sum((v-u)*abs(sum(a.get(x,0)-b.get(x,0) for x in xx if x<=u))
               for u,v in zip(xx,xx[1:]))

rng=Random(11069); tests=levels=compares=registered=before=plans=nextjump=0
for _ in range(24):
    m=rng.randrange(2,5); n=128
    x=sorted(rng.sample(range(-12,13),m))
    s=rng.choice([-1,1]); t=rng.randrange(-100,101)
    y=[s*(a+rng.choice([-1,0,1])*Q(1,32))+t for a in x]
    u=[3]*(m-1)+[n-3*(m-1)]
    v=u[:]
    if rng.randrange(2): v[0]-=1; v[-1]+=1
    z=x+y
    eye=[tuple(int(j==i) for j in range(2*m)) for i in range(2*m)]
    diffs={sub(eye[i],eye[j])
           for K in (range(m),range(m,2*m)) for i,j in product(K,repeat=2)}
    F={sub(a,b) for a,b in product(diffs,repeat=2)}
    radii=sorted({abs(dot(a,z)) for a in F if dot(a,z)})
    if not radii: continue
    radii=[radii[0]/2]+radii
    old=set(); arr=[]
    for r in radii:
        w,B=generic(z,F,r)
        active={a for a in F if dot(a,w)==0}
        assert old<=active
        old=active
        X,Y=w[:m],w[m:]
        P,Qw=law(X,u,m),law(Y,v,m)
        sig=(dist(P,Qw,n**3),dist(P,flips(Qw),n**3))
        eta=dist(sym(P),sym(Qw),2*n**3)
        if arr: assert all(a>=b for a,b in zip(arr[-1][3],sig))
        # Close original oriented output pairs remain equal after enforcing all equations.
        basis_difference=[(z[i]-z[j],w[i]-w[j]) for i in range(2*m)
                          for j in range(2*m) if i//m==j//m]
        for (a,ar),(b,br) in product(basis_difference,repeat=2):
            if abs(a-b)<=r:
                assert ar==br
                compares+=1
        arr.append((r,X,Y,sig,eta))
        levels+=1
    assert arr[-1][3]==(0,0)
    A=[max(arr[i+1][0]*A[3][j] for i,A in enumerate(arr[:-1])) for j in (0,1)]
    B=max(arr[i+1][0]*A[3][0]*A[3][1] for i,A in enumerate(arr[:-1]))
    assert A[0]*A[1]<=arr[-1][0]*B
    # Independently start a registration for both signs, passing through any coarser steps.
    for s in (-1,1):
        r0,i0,j0=None,None,None
        a=u[:]; b=v[:]; T=[[0]*m for _ in range(m)]
        ds=[]; cap=Q(0)
        for r,X,Y,_,_ in arr:
            Y=[s*v for v in Y]
            md,base=best(X,Y,u,v,n)
            if r0 is None:
                if md>=Q(1,3*m): continue
                i0,j0=next((i,j) for i,j in product(range(m),repeat=2) if X[i]-Y[j]==base)
                r0=r
            shift=X[i0]-Y[j0]
            assert shift==base and md==shiftcost(X,Y,u,v,shift,n)
            assert md<Q(1,3*m)
            zused=couple_classes(X,[y+shift for y in Y],a,b,T)
            assert sum(a)==sum(b)==md*n
            cap+=zused*65536*4*r
            if ds and md<ds[-1]: nextjump+=1
            if md: before+=1
            ds.append(md); registered+=1
        assert not any(a) and not any(b)
        assert [sum(i) for i in T]==u and [sum(i) for i in zip(*T)]==v
        rawt=x[i0]-s*y[j0]
        rawy=[s*w+rawt for w in y]
        cost=sum(T[i][j]*abs(x[i]-rawy[j]) for i,j in product(range(m),repeat=2))
        assert linear_cost(x,rawy,u,v)<=cost<=cap
        plans+=1
    tests+=1

# Use all elementary choices of nearby positions for a bounded nontrivial linear frame.
frame=0
for a,b,c,d in product(range(-4,5),repeat=4):
    A=(abs(a),abs(b),abs(a-b)); B=(abs(c),abs(d),abs(c-d))
    quotient=min(abs(a-c)+abs(b-d),abs(a+c)+abs(b+d))
    assert quotient<=2*sum(abs(x-y) for x,y in zip(A,B))
    frame+=1
print("flag fixtures / nested levels / exact near comparisons:",tests,levels,compares)
print("good registrations / nonzero residuals / full plans / strict mass merges:",registered,before,plans,nextjump)
print("labeled line metric inverse checks:",frame)
