"""Exact duration-kernel lattice versus finite true positive path sets."""
from collections import defaultdict, deque
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, lcm


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


@lru_cache(None)
def power(T,n):
    d=len(T)
    identity=tuple(tuple(Q(i==j) for j in range(d)) for i in range(d))
    if n<0:
        a=[list(row)+list(identity[i]) for i,row in enumerate(T)]
        for j in range(d):
            h=next(k for k in range(j,d) if a[k][j])
            a[j],a[h]=a[h],a[j]
            c=a[j][j]
            a[j]=[x/c for x in a[j]]
            for k in range(d):
                if k!=j:
                    c=a[k][j]
                    a[k]=[x-c*y for x,y in zip(a[k],a[j])]
        return power(tuple(tuple(row[d:]) for row in a),-n)
    if not n:
        return identity
    if n==1:
        return T
    a=power(T,n//2)
    def mul(x,y):
        return tuple(tuple(sum(x[i][k]*y[k][j] for k in range(d))
                           for j in range(d)) for i in range(d))
    b=mul(a,a)
    return mul(b,T) if n%2 else b


def act(T,t,b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in power(T,t))


def prod(T,g,h):
    b,t=g
    c,s=h
    return add(b,act(T,t,c)),t+s


def pp(T,g,n):
    if n<0:
        v,t=g
        return pp(T,(act(T,-t,tuple(-x for x in v)),-t),-n)
    r=((0,)*len(T),0)
    while n:
        if n&1:
            r=prod(T,r,g)
        g=prod(T,g,g)
        n//=2
    return r


def egcd(a,b):
    if b==0:
        return abs(a),1 if a>=0 else -1,0
    q,r=divmod(a,b)
    d,u,v=egcd(b,r)
    return d,v,u-q*v


def signature(d, points):
    points=list(points)
    den=lcm(*(x.denominator for p in points for x in p))
    cols=[tuple(int(den*x) for x in v) for v in points]
    if d==1:
        a=gcd(*(v[0] for v in cols))
        return ((Q(a,den),),) if a else ()
    a=b=0
    for x,y in cols:
        g,u,v=egcd(a,x)
        a,b=g,u*b+v*y
    if not a:
        c=gcd(*(v[1] for v in cols))
        return ((Q(0),Q(c,den)),) if c else ()
    c=gcd(*(y-x//a*b for x,y in cols))
    return (((Q(a,den),Q(b%c,den)),(Q(0),Q(c,den))) if c
            else ((Q(a,den),Q(b,den)),))


def path(E,q,p):
    choices={q:[]}
    todo=deque([q])
    while p not in choices:
        v=todo.popleft()
        for u,w,t,a in E:
            if v==u and w not in choices:
                choices[w]=choices[v]+[((a,t))]
                todo.append(w)
    return choices[p]


def value(T,E):
    out=((0,)*len(T),0)
    for edge in E:
        out=prod(T,out,edge)
    return out


def basis_kernel(T,E,nverts,q):
    Ps=[path(E,q,u) for u in range(nverts)]
    Qs=[path(E,u,q) for u in range(nverts)]
    gens=[value(T,Ps[u]+[(a,t)]+Qs[v]) for u,v,t,a in E]
    gens+=[value(T,Ps[u]+Qs[u]) for u in range(nverts)]
    g=0
    beta=[]
    for _,t in gens:
        g,u,v=egcd(g,t)
        beta=[u*x for x in beta]+[v]
    h0=value(T,[pp(T,h,b) for h,b in zip(gens,beta)])
    assert g>0 and h0[1]==g
    columns=[]
    for k in gens:
        v,t=prod(T,k,pp(T,h0,-k[1]//g))
        assert not t
        columns.extend(act(T,g*j,v) for j in range(len(T)))
    return signature(len(T),columns),h0,Ps


def enum(T,E,nverts,q,stop):
    rows=[[set() for _ in range(nverts)] for __ in range(stop+1)]
    rows[0][q].add((Q(0),)*len(T))
    for n in range(stop+1):
        for u,v,t,a in E:
            if n+t<=stop:
                shift=act(T,n,a)
                rows[n+t][v].update(add(x,shift) for x in rows[n][u])
    return rows


J=((Q(1),Q(0)),(Q(1),Q(1)))
R=((Q(0),Q(-2)),(Q(1,2),Q(0)))
cases=[
    (J,1,[(0,0,2,(Q(0),Q(0))),(0,0,3,(Q(1),Q(0)))],1),
    (J,2,[(0,1,2,(Q(1),Q(0))),(1,0,1,(Q(0),Q(0))),
           (0,0,3,(Q(0),Q(0))),(1,1,3,(Q(0),Q(1)))],3),
    (R,2,[(0,1,1,(Q(1,3),Q(0))),(1,0,3,(Q(0),Q(1,4))),
           (0,0,3,(Q(1),Q(0)))],1),
    (((Q(-1),),),1,[(0,0,2,(Q(0),)),(0,0,3,(Q(1),))],1),
]
total=endchecks=0
for T,k,E,g in cases:
    for q in range(k):
        rows=enum(T,E,k,q,29)
        U,h0,Ps=basis_kernel(T,E,k,q)
        assert h0[1]==g
        all_same=[]
        for row in rows:
            if row[q]:
                base=min(row[q])
                all_same.extend(add(x,tuple(-y for y in base)) for x in row[q])
        assert signature(len(T),all_same)==U
        total+=1
        for n,row in enumerate(rows):
            for p,points in enumerate(row):
                if not points:
                    continue
                path_p=value(T,Ps[p])
                assert (n-path_p[1])%g==0
                m=(n-path_p[1])//g
                c,t=prod(T,pp(T,h0,m),path_p)
                assert t==n
                test=[add(x,tuple(-y for y in c)) for x in points]
                assert signature(len(T),list(U)+test)==U
                endchecks+=1

print(f"actual positive equal-time lattice comparisons: {total}")
print(f"attainable endpoint congruence panels: {endchecks}; rational nonreal rotation included")
