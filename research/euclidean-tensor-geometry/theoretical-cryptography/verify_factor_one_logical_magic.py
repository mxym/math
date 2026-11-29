#!/usr/bin/env python3
"""Exact graph classification and codimension-one magic readout replay."""
from itertools import combinations,product
from random import Random
from verify_factor_product_magic_width import rr,act
from verify_factor_redundant_magic_checks import single,comm,mul as pmul

def par(a): return a.bit_count()%2

def bits(a):
    while a:
        b=a&-a
        yield b.bit_length()-1
        a^=b


def direct(B,r):
    return not any(x&~act(B,x)==0 for x in range(1,1<<len(B)) if not par(x&r))


def structure(B,r):
    n=len(B)
    mask=(1<<n)-1
    S=list(bits(r)); T=list(bits(mask^r))
    eps=[(b>>i)&1 for i,b in enumerate(B)]
    A=[i for i in S if not eps[i]]
    C=[i for i in S if eps[i]]
    if any(B[t]&(mask^r) for t in T): return None
    for L,e in ((A,0),(C,1)):
        if any(((B[i]>>j)&1)!=e for i,j in combinations(L,2)): return None
    cm=sum(1<<i for i in C)
    v=[b&(mask^r) for b in B]
    for a,a1 in combinations(A,2):
        l,z=B[a]&cm,B[a1]&cm
        if l&~z and z&~l: return None
    for L in (A,C):
        if any(v[i]&~v[j] and v[j]&~v[i] for i,j in combinations(L,2)): return None
    for i,j in product(A,C):
        a,b=(j,i) if B[i]>>j&1 else (i,j)
        if v[a]&~v[b]: return None
    order=[]
    for w in sorted(set(v[i] for i in S),key=int.bit_count):
        assert not order or not(v[order[-1]]&~w)
        L=[i for i in A if v[i]==w]
        R=[i for i in C if v[i]==w]
        Q=sum(1<<j for j in R)
        L.sort(key=lambda j:(B[j]&Q).bit_count())
        k=[[] for _ in range(len(L)+1)]
        for j in R:
            d=next((t for t,i in enumerate(L) if B[i]>>j&1),len(L))
            k[d].append(j)
        for i,l in enumerate(k):
            order+=l
            if i<len(L): order.append(L[i])
    k=[[] for _ in range(len(S)+1)]
    for t in T:
        i=next((i for i,u in enumerate(order) if B[t]>>u&1),len(S))
        k[i].append(t)
    new=[]
    for i,t in enumerate(k):
        new+=t
        if i<len(order): new.append(order[i])
    F=[eps[i] if (r>>i)&1 else 1 for i in range(n)]
    assert sorted(new)==list(range(n))
    assert all((B[i]>>j)&1==F[i]*(r>>j&1) for i,j in combinations(new,2))
    return new,F


def matrices(n):
    P=list(combinations(range(n),2))+[(i,i) for i in range(n)]
    for z in range(1<<len(P)):
        A=[0]*n
        for k in bits(z):
            i,j=P[k]
            A[i]|=1<<j
            A[j]|=1<<i
        yield A


E=tuple(tuple((1 if j<8 else -1) if a==j%8 else 0 for a in range(8))
        for j in range(16))
Z=(0,)*8


def sums(V):
    a=[0]*8
    for v in V:
        for j in range(8): a[j]+=v[j]
    return tuple(a)


def mult(a,b):
    return sums(tuple(c*d*t for t in E[(i+j)%16])
                for i,c in enumerate(a) for j,d in enumerate(b) if c and d)


def times(a,k):
    return tuple(k*x for x in a)


def cj(a):
    return sums(times(E[-i%16],x) for i,x in enumerate(a) if x)


MU=(sums((E[1],E[15])),sums((E[1],times(E[15],-1))))


def phase(B,x):
    return (sum((B[i]>>i)&1 for i in bits(x))+
            2*sum((B[i]>>j)&1 for i,j in combinations(bits(x),2)))%4


def brute(B,v):
    all=[]
    for x in range(1<<len(B)):
        a=E[(-4*phase(B,x)+8*par(v&x))%16]
        for i in range(len(B)): a=mult(a,MU[x>>i&1])
        all.append(a)
    return sums(all)


def dp(B,r,v,ordered):
    L,F=ordered
    A=(E[0],Z)
    for j in L:
        q=[Z,Z]
        for pre,x in product((0,1),repeat=2):
            h=(pre&x&(r>>j&1))^((v>>j&1)&x)
            a=mult(A[pre],mult(MU[x],E[(8*h-4*x*(B[j]>>j&1))%16]))
            nq=pre^(F[j]&x)
            q[nq]=sums((q[nq],a))
        A=tuple(q)
    return sums(A)


def conjugate_back(B,P):
    x,z,k=P
    k=(k-phase(B,x))%4
    z^=act(B,x)
    return z,x,(k+2*par(x&z))%4


def read(B,r,v,P):
    n=len(B)
    ord=structure(B,r)
    S={v:dp(B,r,v,ord),v^r:dp(B,r,v^r,ord)}
    assert all(a==brute(B,s) for s,a in S.items())
    scale=1<<(2*n+1)
    norm=sums(mult(cj(x),x) for x in S.values())
    assert norm==times(E[0],scale)
    f,z,k=conjugate_back(B,P)
    N=sums(mult(mult(cj(S.get(s^f,Z)),x),E[(4*k+8*par(s&z))%16])
           for s,x in S.items())
    grp=[(u,act(B,u),(phase(B,u)+2*par(v&u))%4) for u in range(1<<n) if not par(u&r)]
    if any(comm(h,P) for h in grp):
        assert N==Z
        return
    A=[single(n,pmul(P,h),0,0) for h in grp]
    a,b=[sum(t[i] for t in A) for i in (0,1)]
    target=sums((times(E[0],a),times(E[2],b),times(E[6],-b)))
    assert N==times(target,scale>>(n+1)//2)


def sample(n,rng):
    R=list(range(n))
    rng.shuffle(R)
    s=rng.randrange(1,n+1)
    S=R[:s]; T=R[s:]
    r=sum(1<<j for j in S)
    bins=[[] for j in range(s+1)]
    for j in T: bins[rng.randrange(s+1)].append(j)
    eps={j:rng.randrange(2) for j in S}
    B=[(eps[j]<<j) if j in eps else 0 for j in range(n)]
    F={j:eps.get(j,1) for j in R}
    L=[]
    for i,c in enumerate(bins):
        L+=c
        if i<s: L.append(S[i])
    for i,j in combinations(L,2):
        if j in eps and F[i]:
            B[i]|=1<<j
            B[j]|=1<<i
    assert direct(B,r)
    return B,r


def main():
    tries=good=0
    for n in range(1,6):
        R=(range(1,1<<n) if n<=4 else [(1<<s)-1 for s in range(1,n+1)])
        for B in matrices(n):
            for r in R:
                a=direct(B,r)
                b=structure(B,r) is not None
                assert a==b
                tries+=1; good+=a
    rng=Random(255)
    check=0
    for n in range(1,9):
        for _ in range(12):
            B,r=sample(n,rng)
            v=rng.randrange(1<<n)
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            k=(x&z).bit_count()%4
            for P in [(0,0,0),(x,z,k),(0,r,0)]:
                read(B,r,v,P);check+=1
    print(f"PASS {tries} classifications ({good} unbiased); {check} exact signed readouts")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
