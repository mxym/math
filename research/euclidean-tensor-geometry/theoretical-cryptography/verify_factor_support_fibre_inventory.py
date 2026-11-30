#!/usr/bin/env python3
"""Exact affine-cylinder inventories and signed fibre Gauss sums."""
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def coords(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def dot(a,b):
    return (a&b).bit_count()&1


def span(rows):
    s=[0]
    for x in rows:s+=[y^x for y in s]
    return s


def null(rows,n):
    a=list(rows)
    pv=[]
    r=0
    for i in range(n):
        j=next((j for j in range(r,len(a)) if a[j]>>i&1),None)
        if j is None:continue
        a[r],a[j]=a[j],a[r]
        for j in range(len(a)):
            if j!=r and a[j]>>i&1:a[j]^=a[r]
        pv.append(i)
        r+=1
    return [(1<<i)|sum((a[j]>>i&1)<<p for j,p in enumerate(pv))
            for i in range(n) if i not in pv]


def linear_rank_consistent(eqs,n):
    piv={}
    for a,b in eqs:
        while a:
            j=a.bit_length()-1
            if j not in piv:
                piv[j]=a,b
                break
            r,s=piv[j]
            a,b=a^r,b^s
        if not a and b:return -1
    return len(piv)


def mf(H,a):
    return sum(dot(r,a)<<j for j,r in enumerate(H))


def axis_change(G,R,n):
    mask=(1<<n)-1
    return [(g&mask)^((g>>n)&R) | (g>>n)<<n for g in G]


def triangle_family(n,k,rng):
    labels=list(range(k))+[rng.randrange(k)for _ in range(n-k)]
    rng.shuffle(labels)
    d=[rng.randrange(2)for _ in range(k)]
    H=[d[labels[i]]<<i for i in range(n)]
    for i in range(n):
        row_choice=rng.randrange(1<<k)
        for j in range(i+1,n):
            y=(1^d[labels[i]]) if labels[i]==labels[j] else (row_choice>>labels[j])&1
            H[i]|=y<<j;H[j]|=y<<i
    E=[sum((labels[i]==j)<<i for i in range(n))for j in range(k)]
    return [a | mf(H,a)<<n for a in null(E,n)]


def supports(G,R,n):
    f=((1<<n)-1)^R
    k=n-len(G)
    data=[(g&((1<<n)-1),g>>n)for g in G]
    known={}
    def defect(A,v):
        bit_eqs=[(1<<i,v>>i&1)for i in coords(A)]
        d=(1<<k)*(1<<(R^A).bit_count())
        for h,e in known.items():
            t=linear_rank_consistent(e+bit_eqs,n)
            if t>=0:d-=1<<(R.bit_count()-t)
        assert d>=0
        return d
    while defect(0,0):
        A=v=0
        for i in coords(R):
            p=defect(A|1<<i,v)
            q=defect(A|1<<i,v|1<<i)
            assert p+q==defect(A,v)
            A|=1<<i
            if not p:
                assert q
                v|=1<<i
        row=[((z^(x&v))&R)|(x&f) for x,z in data]
        W=null(row,n)
        assert len(W)==k
        h=next(h for h in span(W) if h not in known)
        s=h&R
        zf=h&f
        known[h]=[(x&s,dot(z,s)^dot(x,zf))for x,z in data]
    return set(known)


def add(u,v):
    return u[0]+v[0],u[1]+v[1]


def mul(u,v):
    return u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]


ipow=[(1,0),(0,1),(-1,0),(0,-1)]


def quadform(f,n):
    c=f(0)%4
    A=[(f(1<<j)-c)%4 for j in range(n)]
    B=[0]*n
    for i,j in combinations(range(n),2):
        b=(f((1<<i)|(1<<j))-A[i]-A[j]-c)%4
        assert b in (0,2)
        B[i]|=(b//2)<<j
        B[j]|=(b//2)<<i
    return c,A,B


def compressbit(x,i):
    return (x&((1<<i)-1))|((x>>(i+1))<<i)


def gauss(c,A,B):
    Z=(1,0)
    while A:
        n=len(A)
        if any(a&1 for a in A):
            i=next(i for i,a in enumerate(A)if a&1)
            a=A[i]
            Z=mul(Z,add(ipow[0],ipow[a]))
            l=B[i]
            for j in coords(l):A[j]=(A[j]-a)%4
            for j,k in combinations(coords(l),2):
                B[j]^=1<<k
                B[k]^=1<<j
            A=[v for j,v in enumerate(A)if j!=i]
            B=[compressbit(v,i)for j,v in enumerate(B)if j!=i]
            continue
        i=0
        a=A[i]//2
        l=B[i]
        if not l:
            if a:return (0,0)
            Z=mul(Z,(2,0))
            A=A[1:]
            B=[x>>1 for x in B[1:]]
            continue
        j=next(coords(l))
        remaining=[k for k in range(n)if k not in (i,j)]
        def reduced(t):
            x=sum(1<<remaining[k]for k in coords(t))
            x|=(a^dot(x,l))<<j
            return c+sum(A[h]+2*dot(B[h]&((1<<h)-1),x)for h in coords(x))
        c,A,B=quadform(reduced,n-2)
        Z=mul(Z,(2,0))
    return mul(Z,ipow[c%4])


def bits_map(K,u):
    a=0
    for i in coords(u):a^=K[i]
    return a


def phase_test(rng):
    small=laurent=0
    for t in range(420):
        s=rng.randrange(1,10)
        K=null([rng.randrange(1<<s)for _ in range(rng.randrange(s+1))],s)
        d=len(K)
        z0=rng.randrange(1<<s)
        ell=rng.randrange(1<<d)
        w=[rng.choice((1,3))for _ in range(s)]
        def phase(u):
            z=z0^bits_map(K,u)
            return (sum(w[i] for i in coords(z))+2*dot(ell,u))%4
        c,l,b=quadform(phase,d)
        exact=(0,0)
        for u in range(1<<d):
            assert phase(u)==(c+sum(l[j]+2*dot(b[j]&((1<<j)-1),u)for j in coords(u)))%4
            exact=add(exact,ipow[phase(u)])
        assert exact==gauss(c,l,b)
        small+=1
        if s>7:continue
        vals=[(rng.choice((-3,3)),rng.choice((-4,4)))for _ in range(s)]
        direct=(0,0)
        for u in range(1<<d):
            z=z0^bits_map(K,u)
            term=((-1)**dot(ell,u),0)
            for i,(x,y) in enumerate(vals):
                term=mul(term,(0,-y)if z>>i&1 else (x,0))
            direct=add(direct,term)
        result=(0,0)
        freem=(1<<s)-1
        count=0
        for t in range(1<<s):
            b=freem^t
            if mf(K,b)!=ell:continue
            count+=1
            term=((-1)**dot(b,z0),0)
            for i,(x,y) in enumerate(vals):
                term=mul(term,(x,(-y if t>>i&1 else y)))
            result=add(result,term)
        assert count==1<<(s-d)
        assert result==mul(direct,(count,0))
        laurent+=count
    # An exponential-size fibre and exponential-size dual, but exact Gauss value.
    d=160
    K=[(1<<i)|(1<<(i+d))for i in range(d)]
    def q(y):
        return ((bits_map(K,y).bit_count()*3)+(2*y.bit_count()))%4
    assert gauss(*quadform(q,d))==(1<<d,0)
    print("exact Clifford quadratic sums",small,"Laurent terms",laurent,"large dimension",d)


def main():
    rng=Random(9933493)
    keys=words=panels=0
    strict=0
    for _ in range(180):
        n=rng.randrange(2,9)
        k=rng.randrange(1,min(n,3)+1)
        mask=(1<<n)-1
        F=rng.randrange(1<<n)&rng.randrange(1<<n)
        R=mask^F
        G=axis_change(triangle_family(n,k,rng),R,n)
        form=[(g>>n)|((g&mask)<<n)for g in G]
        raw=span(null(form,2*n))
        groups={}
        for g in raw:
            a,b=g&mask,g>>n
            if a&F or b&R&~a:continue
            key=(a&R)|(b&F)
            groups.setdefault(key,[]).append(g)
        found=supports(G,R,n)
        assert found==set(groups)
        keys+=len(found)
        N=sum(map(len,groups.values()))
        words+=N
        strict+=N>len(found)
        panels+=1
    print("grouped panels",panels,"actual keys",keys,"uncompressed words",words,"strict compressions",strict)
    assert strict>30 and keys>1000
    phase_test(rng)
    print("PASS support fibres and exact T-grid sums")


if __name__ == "__main__":
    main()
