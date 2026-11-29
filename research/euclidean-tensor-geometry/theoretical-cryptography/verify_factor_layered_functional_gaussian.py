#!/usr/bin/env python3
"""Finite checks of multi-round functional Gaussian elimination."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

if not __debug__: raise RuntimeError("Run without -O")

def parity(x):
    return x.bit_count() & 1

def span(bas):
    ans=[0]
    for v in bas: ans += [w^v for w in ans]
    return ans

def rank(rows):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k not in B: B[k]=x; break
            x^=B[k]
    return len(B)

def ker(rows,n):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k not in B: B[k]=x; break
            x^=B[k]
    ans=[]
    for j in range(n):
        if j in B: continue
        x=1<<j
        for i in sorted(B):
            x|=parity(B[i]&x)<<i
        assert not any((a&x).bit_count()&1 for a in rows)
        ans.append(x)
    assert len(ans)+len(B)==n
    return ans

def pull(b,x):
    a=0
    for j,v in enumerate(b):
        if x>>j&1:a^=v
    return a

def vanish(T,V):
    return not any(T(*p) for p in combinations(V,3))

def get_rows(T,V,v):
    return [sum(T(v,x,y)<<j for j,y in enumerate(V)) for x in V]

def poly_mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            m=a|b
            if m in R:R.remove(m)
            else:R.add(m)
    return R

def subst(P,coords):
    Q=set()
    for m in P:
        A={0}
        while m:
            a=m&-m
            A=poly_mul(A,coords[a.bit_length()-1])
            m^=a
        Q^=A
    return Q

def sum_p(items):
    P=set()
    for A in items:P^=A
    return P

def val(P,a):
    return sum(a&m==m for m in P)&1

def random_poly(rng,axes,n):
    return {sum(1<<a for a in p) for j in range(n+1) for p in combinations(axes,j)
            if rng.randrange(4)==0}

def rounds(E,phase,n,ny,cap):
    alive={1<<j for j in range(n,n+ny)}
    coords=[{1<<j} for j in range(n+ny)]
    log=[]
    for jj in range(cap):
        mask=sum(alive)
        cols=[]
        for m in set().union(*E):
            if m&mask and m not in alive:
                cols.append(sum((m in A)<<i for i,A in enumerate(E)))
        kernel=ker(cols,len(E))
        cand=[sum_p(A for i,A in enumerate(E) if v>>i&1) for v in kernel]
        eq={}
        for A in cand:
            A=A.copy()
            while True:
                p=max(A & alive,default=0)
                if not p: break
                if p not in eq:
                    eq[p]=A; break
                A^=eq[p]
        if not eq: break
        coords1=[{1<<j} for j in range(n+ny)]
        for p in sorted(eq):
            rhs=eq[p]^{p}
            coords1[p.bit_length()-1]=subst(rhs,coords1)
            assert not (set().union(*coords1[p.bit_length()-1: p.bit_length()]) & set(eq))
        cs=[subst(A,coords1) for A in coords]
        E=[subst(A,coords1) for A in E]
        phase=subst(phase,coords1)
        coords=cs
        alive-=eq.keys()
        log.append(len(eq))
        if not alive:break
    return E,phase,coords[n:],log,alive

def schedule_tests():
    rng=Random(20126)
    depths=[]
    supports=0
    for _ in range(140):
        n,ny=rng.randrange(2,5),rng.randrange(2,7)
        tags=[rng.randrange(1,4) for _ in range(ny)]
        level=max(tags)
        equations=[]
        for i,j in enumerate(tags):
            args=list(range(n))+[n+k for k,t in enumerate(tags) if t<j]
            equations.append({1<<(n+i)}^random_poly(rng,args,2))
        equations+= [random_poly(rng,list(range(n+ny)),2) for _ in range(rng.randrange(3))]
        phase=random_poly(rng,list(range(n+ny)),3)
        L=[]
        while len(L)<ny:
            a=rng.randrange(1,1<<ny)
            if rank(L+[a])>len(L):L.append(a)
        L=[{1<<(n+j) for j in range(ny) if a>>j&1} for a in L]
        lin=[{1<<j} for j in range(n)]+L
        E=[subst(A,lin) for A in equations]
        f=subst(phase,lin)
        # Reorder and scramble equations without changing the span.
        for j in range(2*len(E)):
            a,b=rng.sample(range(len(E)),2)
            E[a]^=E[b]
        J,G,Y,log,alive=rounds(E,f,n,ny,level)
        assert not alive and sum(log)==ny
        assert max((a.bit_count() for q in Y for a in q),default=0)<=1<<len(log)
        for x in range(1<<n):
            y=sum(val(q,x)<<i for i,q in enumerate(Y))
            hits=[b for b in range(1<<ny) if not any(val(A,x|(b<<n)) for A in E)]
            ok=not any(val(A,x) for A in J)
            assert hits==([y] if ok else [])
            assert val(f,x|(y<<n))==val(G,x)
            supports+=ok
        depths.append(len(log))
    assert max(depths)==3
    # No single round can solve both product-dependent target coordinates.
    E=[{4,3},{8,5}]
    J,G,Y,log,alive=rounds(E,{0},2,2,2)
    assert log==[1,1] and not alive
    return [depths.count(i) for i in (1,2,3)],supports

def alt_rows(triples,r,n):
    M=[0]*n
    for i,j,k in triples:
        for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
            if r>>a&1:
                M[b]^=1<<c;M[c]^=1<<b
    return M

def geom(q,rng):
    p=2*q
    d=(q-1)//2
    us,ys,vs,ts=2*p,3*p,4*p,4*p+q
    n=4*p+2*q
    X=[(us+i,2*i,2*i+1) for i in range(p)]
    M=[(vs+j,ys+2*j,ys+2*j+1) for j in range(q)]
    ttmask=((1<<q)-1)<<ts
    ymask=((1<<p)-1)<<ys
    triples=X+M+[(ts,ts+2*j-1,ts+2*j) for j in range(1,d+1)]
    def B(u,v):
        a=(u>>us)&((1<<p)-1)
        b=(v>>us)&((1<<p)-1)
        c=(u>>vs)&((1<<q)-1)
        e=(v>>vs)&((1<<q)-1)
        return parity((a&(v>>ys))^(b&(u>>ys))^(c&(v>>ts))^(e&(u>>ts)))
    def rndline(C):
        return sum((1<<i)*rng.getrandbits(1) for i in C)
    best=0
    for _ in range(105):
        base=[w for C in X+M if (w:=rndline(C))]
        if rng.getrandbits(1):
            v=rndline(range(ts,n))
            if v:base.append(v)
        else:
            base += [1<<rng.choice([ts+2*j-1,ts+2*j]) for j in range(1,d+1)]
        k0=len(base)
        if rng.randrange(3)==0:
            Z=base
        else:
            Z=[]
            for v in [pull(base,rng.randrange(1,1<<k0)) for i in range(rng.randrange(k0+1))]:
                if rank(Z+[v])>len(Z): Z.append(v)
        assert all(not pull(alt_rows(triples,u,n),v) for u,v in combinations(Z,2))
        Q=[sum(B(u,v)<<j for j,v in enumerate(Z)) for u in Z]
        R=[pull(Z,a) for a in ker(Q,len(Z))]
        r=(len(Z)-len(R))//2
        C=ker([w for u in R for w in alt_rows(triples,u,n)],n)
        k=rank([sum(B(u,v)<<j for j,v in enumerate(C)) for u in R])
        a=sum(any(u&sum(1<<i for i in T) for u in R) for T in M)
        b=rank([u&ttmask for u in R])
        DD=p+q-r-k
        assert 2*DD>=2*a+b and 2*DD>=q+1-2*a-2*b
        assert 6*DD>=q+1
        assert rank([u&ymask for u in Z])+d>=r
        best=max(best,r+k)
    return best

def quantum(q):
    p=2*q
    d=(q-1)//2
    amp={0:1}
    steps=0
    def h(k):
        nonlocal amp,steps
        bit=1<<k
        dest=defaultdict(int)
        for x,a in amp.items():
            low=x&~bit
            dest[low]+=a
            dest[low|bit]+=a*(-1 if x&bit else 1)
        amp={x:a for x,a in dest.items() if a}
        steps+=1
    def ccz(i,j,k):
        nonlocal amp
        m=(1<<i)|(1<<j)|(1<<k)
        amp={x:a*(-1 if x&m==m else 1) for x,a in amp.items()}
    def tof(i,j,k):
        h(k);ccz(i,j,k);h(k)
    for i in range(2*p):h(i)
    for i in range(p):tof(2*i,2*i+1,2*p+i)
    for j in range(q):tof(2*p+2*j,2*p+2*j+1,3*p+j)
    for j in range(d):tof(3*p,3*p+2*j+1,3*p+q+j)
    flag=3*p+q+d
    h(flag)
    for j in range(d):ccz(flag,3*p+q+j,3*p+2*j+2)
    h(flag)
    assert steps==4*p+2*q+2*d+2
    mass=sum(a*a for a in amp.values())
    mu=sum(a*a*(-1 if x>>flag&1 else 1) for x,a in amp.items())
    assert mass==1<<steps
    a=Q(1,16)
    assert Q(mu,mass)==(1-a)+a*(1-2*a*a)**d
    return Q(mu,mass)

if __name__=="__main__":
    rng=Random(201039)
    print("PASS",schedule_tests(),"scrambled depths/support;",
          [geom(q,rng) for q in (3,5,7)],"B ranks over 315 mixed slices;",
          [str(quantum(q)) for q in (1,3)],"exact integer-amplitude readouts")
