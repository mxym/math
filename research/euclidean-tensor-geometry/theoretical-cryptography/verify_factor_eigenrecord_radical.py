#!/usr/bin/env python3
"""Exact checks for FactorEigenrecordRadical.md."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run with ordinary Python, not -O.")

ZE=(0,0,0,0)
ON=(1,0,0,0)
def zadd(a,b):return tuple(x+y for x,y in zip(a,b))
def zmulz(a,k):
    v=[0]*4
    for j,x in enumerate(a):
        l=(j+k)%8
        v[l%4]+=x if l<4 else -x
    return tuple(v)
def dot(x,y):return (x&y).bit_count()&1
def hp(a,b,s=0):return (a,b,((a&b).bit_count()+2*s)%4)
def trans(p): return (p[0],p[1],(p[2]+2*dot(p[0],p[1]))%4)
def join(p,q,n):
    return (p[0]^(q[0]<<n),p[1]^(q[1]<<n),(p[2]+q[2])%4)
I=(0,0,0)
def act(v,p,s=0):
    return {w^p[0]:zmulz(x,2*p[2]+4*dot(w,p[1])+s) for w,x in v.items()}
def add(v,w):
    d=v.copy()
    for i,a in w.items():
        b=zadd(a,d.get(i,ZE))
        if b==ZE:d.pop(i,None)
        else:d[i]=b
    return d
def phase(v,k):return {i:zmulz(a,k) for i,a in v.items()}
def scale(v,k):return {i:tuple(k*u for u in a) for i,a in v.items()}
def proj(v,p,k):return add(v,act(v,p,k))
def compare(v,d,w,e):
    return scale(v,1<<max(0,e-d))==scale(w,1<<max(0,d-e))


def conj(a):
    r=ZE
    for i,z in enumerate(a):
        if z:r=zadd(r,zmulz((z,0,0,0),-i))
    return r
def mult(a,b):
    v=ZE
    for j,x in enumerate(b):
        if x:v=zadd(v,zmulz(tuple(x*y for y in a),j))
    return v
def overlap(a,b):
    # <b|a>
    v=ZE
    for j in a.keys()&b.keys():v=zadd(v,mult(a[j],conj(b[j])))
    return v
def rot_axis(v,p,k):
    return add(proj(v,p,0),phase(proj(v,p,4),k))
def records(axes):
    R={0:{0:ON}}
    for i,p in enumerate(axes):
        S={}
        for x,a in R.items():
            for y in range(2):
                b=proj(a,p,4*y)
                if b:S[x|y<<i]=b
        R=S
    return R
def basis(vs):
    r={}
    for x in vs:
        while x:
            j=x.bit_length()
            if j in r:x^=r[j]
            else:r[j]=x;break
    return list(r.values())
def span(bs):
    r=[0]
    for b in bs:r+= [x^b for x in r]
    return r
def extend(bs,ss):
    r=bs[:];old=set(span(r));add0=[]
    for s in ss:
        if s not in old:
            add0.append(s);r.append(s);old|={x^s for x in old}
    return add0
def omega(p,q):return dot(p[0],q[1])^dot(p[1],q[0])
def clockL(axes,n):
    rows=[sum(1<<j for j in range(i+1,len(axes)) if omega(p,axes[j]))
          for i,p in enumerate(axes)]
    rows += [sum(1<<j for j,p in enumerate(axes) if p[0]>>i&1) for i in range(n)]
    return set(span(basis(rows)))
def good_e(e,bs,odd):return not any(dot(e&odd&a,b) for a in bs for b in bs)
def weighted(x,W):return sum(w for i,w in enumerate(W) if x>>i&1)%8
def mobius(vals,M):
    v=list(vals)
    n=(len(v)-1).bit_count()
    for i in range(n):
        z=1<<i
        for j in range(len(v)):
            if j&z:v[j]=(v[j]-v[j^z])%M
    return v
def clifford8(coeff):
    return all(v%(2 if i.bit_count()==1 else 4 if i.bit_count()==2 else 8)==0
               for i,v in enumerate(coeff) if i)
def gauss_mod4(coeff,n):
    # Eliminate Clifford phases in ordinary binary coordinates.
    # Formula is used below after deriving the low-degree coefficients
    # independently via finite differences of the exact path sums.
    q={j:v for j,v in enumerate(coeff) if v%4}
    ans=ON
    while n:
        a=[q.get(1<<i,0)%4 for i in range(n)]
        k=next((i for i,v in enumerate(a) if v%2),-1)
        def f(x):return sum(v for b,v in q.items() if x&b==b)%4
        if k>=0:
            rest=[i for i in range(n) if i!=k]
            def std(y):return sum(1<<i for j,i in enumerate(rest) if y>>j&1)
            def g(y):
                x=std(y)
                L=sum((q.get((1<<i)|(1<<k),0)//2) for i in rest if x>>i&1)&1
                return (f(x)-a[k]*L)%4
            ans=mult(ans,zadd(ON,zmulz(ON,2*a[k])));nn=n-1
        else:
            pair=next((b for b,v in q.items() if b.bit_count()==2 and v%4),0)
            if not pair:
                return ZE if any(a) else zmulz(tuple(x*(1<<n) for x in ans),2*q.get(0,0))
            k,j_p=[i for i in range(n) if pair>>i&1]
            rest=[i for i in range(n) if i not in (k,j_p)]
            def g(y):
                x=sum(1<<i for k0,i in enumerate(rest) if y>>k0&1)
                b=(a[k]//2+sum(q.get((1<<i)|(1<<k),0)//2
                                for i in rest if x>>i&1))&1
                return f(x|(b<<j_p))
            ans=tuple(2*x for x in ans);nn=n-2
        C=g(0);vs=[g(1<<i) for i in range(nn)]
        qq={0:C}
        for i in range(nn):qq[1<<i]=(vs[i]-C)%4
        for i in range(nn):
            for j in range(i):
                m=(1<<i)|(1<<j)
                qq[m]=(g(m)-vs[i]-vs[j]+C)%4
                assert qq[m] in (0,2)
        q={j:v for j,v in qq.items() if v}
        n=nn
    return zmulz(ans,2*q.get(0,0))

rng=Random(17057)
counts=[0]*7
for i in range(100):
    n=rng.randrange(1,4); t=rng.randrange(1,7)
    axes=[hp(rng.randrange(1<<n),rng.randrange(1<<n),rng.randrange(2)) for _ in range(t)]
    ang=[rng.randrange(8) for _ in axes]
    if i in (0,1):
        # Alternating repeated odd parity measurements, with one extra
        # live T phase; the pairings from retired bits cancel.
        n=1;t=5
        axes=[hp(1,0),hp(1,0),hp(0,1),hp(0,1),hp(0,1)]
        ang=[1,1,1,1,1] if i==0 else [1,2,1,1,1]
    O=hp(rng.randrange(1<<n),rng.randrange(1<<n),rng.randrange(2))
    R=records(axes);a0=next(iter(R))
    LB=basis(x^a0 for x in R);L=span(LB);m=len(LB)
    assert {x^a0 for x in L}==set(R)
    assert set(L)==clockL(axes,n)
    v=1<<(2*t-m)
    assert all(overlap(a,a)==(v,0,0,0) for a in R.values())
    # Find terminal fibres by nonzero scalar products of the actual
    # terminal amplitudes; not by reusing the measurement affine model.
    K=[d for d in L if overlap(R[a0],R[a0^d])!=ZE]
    KB=basis(K)
    assert set(span(KB))==set(K)
    assert m-len(KB)==len(basis(p[0] for p in axes))
    H=[d for d in L if overlap(act(R[a0],O),R[a0^d])!=ZE]
    if H:
        assert set(H)=={H[0]^d for d in K}
    odd=sum((b&1)<<i for i,b in enumerate(ang))
    W=[d for d in K if good_e(d,LB,odd)]
    WB=basis(W)
    assert set(span(WB))==set(W)
    UB=extend(WB,KB)
    assert len(UB)==len(KB)-len(WB)
    counts[0]+=len(R)
    counts[1]+=bool(WB)
    # Test both directions of the necessity: given one erased direction,
    # all live and other coordinates are free.
    for e in KB+([K[-1]] if len(K)>1 else []):
        f=[(weighted(a0^a^(e if u else 0),ang)-weighted(a0^a,ang))%8
           for u in (0,1) for a in L]
        assert clifford8(mobius(f,8))==good_e(e,LB,odd)
        counts[2]+=1
    # Verify that independent X-erasure signs give uniform output norm,
    # before using a readout. For each basis coordinate of K select
    # representatives by extending a record basis.
    XB=extend(KB,LB)
    # Direct check of S(x,u,v) - S(x,u,0) on all coordinates.
    A3=span(WB+UB+XB)
    wmask=(1<<len(WB))-1
    f8=[(weighted(a0^a,ang)-weighted(a0^A3[j&~wmask],ang))%8
        for j,a in enumerate(A3)]
    assert clifford8(mobius(f8,8))
    counts[6]+=1
    if t<=5:
        A2=span(KB+XB); vv={}
        for h in range(1<<len(KB)):
            mem={}
            for j,a in enumerate(A2):
                x=j>>len(KB)
                ph=(weighted(a0^a,ang)+4*dot(j,h))%8
                mem[x]=add(mem.get(x,{}),phase(R[a0^a],ph))
            assert sum(overlap(v0,v0)[0] for v0 in mem.values())==1<<(2*t)
            counts[3]+=1
    res=ZE
    if H:
        for e0 in span(UB):
            tab=[];sums=ZE
            for z in W:
                e=H[0]^e0^z
                for a in L:
                    x=a0^a;y=x^e
                    term=overlap(act(R[x],O),R[y])
                    possible=[j for j in (0,2,4,6) if term==zmulz((v,0,0,0),j)]
                    assert len(possible)==1
                    q=(possible[0]+weighted(x,ang)-weighted(y,ang))%8
                    tab.append(q);sums=zadd(sums,zmulz(ON,q))
                    counts[4]+=1
            # W was listed in arbitrary order; use the computed basis order
            # before taking differences on the actual binary coordinates.
            if span(WB)!=W:
                chunks={e:tab[j*len(L):(j+1)*len(L)] for j,e in enumerate(W)}
                tab=[q for e in span(WB) for q in chunks[e]]
            c8=mobius(tab,8)
            assert clifford8(c8)
            reduced=[0]+[x//2 for x in c8[1:]]
            got=zmulz(gauss_mod4(reduced,m+len(WB)),c8[0])
            assert got==sums
            res=zadd(res,tuple(v*x for x in got))
            counts[5]+=1
    # Direct actual circuit, not coherent histories grouped by difference.
    psi={0:ON}
    for a,k in zip(axes,ang):psi=rot_axis(psi,a,k)
    assert overlap(act(psi,O),psi)==res

simplex=[sum(1<<j for j,p in enumerate(range(1,16)) if dot(x,p))
         for x in range(16)]
assert len(basis(simplex))==4
assert all(dot(a&b,c)==0 for a,b,c in product(simplex,repeat=3))
assert {x.bit_count() for x in simplex}=={0,8}
print("uniform records / strict radical instances / iff checks / erasure signs / coherent pairs / Gaussian blocks / stage splits:",
      *counts)
print("PASS; [15,4] simplex checks:",16**3)
