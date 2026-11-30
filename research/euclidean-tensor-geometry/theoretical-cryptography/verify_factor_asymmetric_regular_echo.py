#!/usr/bin/env python3
"""Exact group and normalized spectral checks on the regular cubic stress fixtures."""
from verify_factor_regular_echo_stress import exact_circuit, path_echo, exact_radical, recurse
if not __debug__:
    raise RuntimeError("Run without -O.")

from itertools import combinations,permutations, product
from fractions import Fraction
def adjacency(n,M):
    A=[{} for i in M]
    for s,P in enumerate(M):
        for t in P:
            for i in t:A[s][i]=tuple(sorted(t))
    return A
def auto(n,M):
    A=adjacency(n,M)
    S={0};order=[]
    while len(S)<n:
        c,x,Z=next(((c,i,tuple(j for j in A[c][i] if j not in S))
               for i in sorted(S) for c in range(len(A)) if any(j not in S for j in A[c][i])),(None,None,None))
        if c is None: return []
        order.append((c,x,A[c][x],Z));S.update(Z)
    res=[]
    def dfs(i,f,U):
        if i==len(order):
            if all(tuple(sorted(f[j] for j in A[c][x]))==A[c][f[x]] for c in range(len(A)) for x in range(n)):
                res.append(tuple(f[x] for x in range(n)))
            return
        c,x,S,Z=order[i]
        T=A[c][f[x]]
        if any(f[j] not in T for j in S if j in f):return
        free=tuple(x for x in T if x not in U)
        if len(free)!=len(Z):return
        for Y in permutations(free):
            dfs(i+1,f|dict(zip(Z,Y)),U|set(Y))
    for z in range(n):dfs(0,{0:z},{z})
    return res

def transform(v):
    d=1
    while d<len(v):
        for i in range(0,len(v),2*d):
            for j in range(i,i+d):
                a,b=v[j],v[j+d];v[j]=a+b;v[j+d]=a-b
        d*=2
def cur(n,M,r):
    Z=[[sum(1<<i for i in P) for P in Q] for Q in M]
    signs=[[(-1)**sum(x&z==z for z in Q) for x in range(1<<n)] for Q in Z]
    v=[1]*(1<<n)
    for i in range(3*r):
        v=[x*y for x,y in zip(v,signs[i%3])]
        if i+1<3*r:transform(v)
    den=sum(a*a for a in v)
    assert den==1<<(3*r*n)
    vals=[Fraction(sum(a*v[x^1<<t] for x,a in enumerate(v)),den) for t in range(n)]
    return max(vals),vals.index(max(vals)),vals

OLD=tuple(tuple(tuple(map(int,x)) for x in L) for L in [('805','147','623'),('782','465','130'),('024','375','816')])
NEW=(((0,5,8),(1,3,7),(2,6,10),(4,9,11)),
     ((0,10,11),(1,5,9),(2,7,8),(3,4,6)),
     ((0,2,9),(1,6,8),(3,5,11),(4,7,10)))

def pm(x,g):
    return sum((x>>i&1)<<j for i,j in enumerate(g))
def fixes(n,g):
    count=0;mask=0
    for i in range(n):
        if mask>>i&1:continue
        count+=1
        while not (mask>>i&1):
            mask|=1<<i;i=g[i]
    return 1<<count

def orbit_echo(n,G,M,t):
    orbits=[];mark={}
    for x in range(1<<n):
        if x in mark:continue
        O=sorted({pm(x,g) for g in G})
        for z in O: mark[z]=len(orbits)
        orbits.append(O)
    assert len(orbits)*len(G)==sum(fixes(n,g) for g in G)
    M0=[[sum(1-2*((a[0]&y).bit_count()&1) for y in b)
         for b in orbits] for a in orbits]
    Z=[[sum(1<<i for i in p) for p in q] for q in M]
    v=[1 for O in orbits];w=[1]*(1<<n)
    for j in range(6):
        k=Z[j%3]
        s=lambda x:(-1)**sum((x&z)==z for z in k)
        v=[y*s(O[0]) for y,O in zip(v,orbits)]
        w=[y*s(x) for x,y in enumerate(w)]
        assert w==[v[mark[x]] for x in range(1<<n)]
        if j<5:
            v=[sum(x*y for x,y in zip(row,v)) for row in M0]
            transform(w)
            assert w==[v[mark[x]] for x in range(1<<n)]
    p=sum(v[mark[x]]*v[mark[x^1<<t]] for x in range(1<<n))
    q=sum(a*a*len(O) for a,O in zip(v,orbits))
    return len(orbits),Fraction(p,q)

def main():
    for n,M in ((9,OLD),(12,NEW)):
        assert all(sorted(x for e in C for x in e)==list(range(n)) for C in M)
        P=[tuple(sorted(E)) for C in M for e in C for E in combinations(e,2)]
        assert len(set(P))==len(P)
    G=auto(9,OLD)
    assert len(G)==18 and len({p[0] for p in G})==9
    assert sorted(fixes(9,g) for g in G)==[8]*8+[32]*9+[512]
    assert orbit_echo(9,G,OLD,6)==(48,Fraction(3309,8192))
    assert cur(9,OLD,2)[2]==[Fraction(3309,8192)]*9
    print("PASS 18 automorphisms, 48 orbits, and the unchanged exact nine-wire echo")
    G=auto(12,NEW)
    assert G==[tuple(range(12))]
    n=12;mask=1<<9;t=6
    U=[('H',i) for i in range(n)]+[('P',9)]
    for j in range(6):
        U.extend(('T',*p) for p in NEW[j%3])
        if j<5:U.extend(('H',i) for i in range(n))
    U.append(('H',t))
    beta=exact_circuit(n,U,t)
    assert beta==Fraction(34425,131072)
    N,H,f=path_echo(n,U+[('P',t)]+list(reversed(U)))
    k,g,e,z=exact_radical(N,f)
    raw=N-H//2
    assert (N,raw,k,raw+e,sum(q.bit_count()==3 for q in g))==(134,61,86,37,31)
    pred,err,num,drop=recurse(N,f,raw,4,Fraction(1,1024))
    assert num==31 and drop==0 and abs(beta-pred)<=err
    assert 4*(raw+e)>k
    avg=(3*beta-beta**3)/2
    assert avg==Fraction(1733454589461975,4503599627370496)>Fraction(1,3)
    p=(1+beta)/2
    Am3=sum((p**a.count(1))*((1-p)**a.count(-1))*(1 if sum(a)>0 else -1)
            for a in product((-1,1),repeat=3))
    assert Am3==avg
    print("PASS asymmetric twelve-wire color symmetry, 134/86 path bits, and physical majority")

if __name__=="__main__":
    main()
