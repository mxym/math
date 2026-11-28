#!/usr/bin/env python3
"""Finite exact replay of layered product phase and its polarizing variant."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import accumulate, product
from random import Random
from math import prod

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

UNITS=((1,0),(0,1),(-1,0),(0,-1))
def parity(x):return x.bit_count()&1

def remainder(a,b):
    while a and a.bit_length()>=b.bit_length():
        a^=b<<(a.bit_length()-b.bit_length())
    return a

def irreducible(h):
    return next(f for f in range((1<<h)+1,1<<(h+1),2)
                if all(remainder(f,d) for d in range(2,1<<(h//2+1))))

def times(a,b,f):
    z=0
    while b:
        if b&1:z^=a
        a<<=1; b>>=1
    return remainder(z,f)

def smallbias(n,h,d):
    # Exact integer weights for the XOR of d independent copies.
    # Walsh coefficient for mask s is Pr_a[sum s_j a^j=0].
    f=irreducible(h); m=1<<h
    R=[0]*(1<<n)
    for a in range(m):
        powers=[1]
        for _ in range(n-1):powers.append(times(powers[-1],a,f))
        V=[0]*(1<<n)
        for s in range(1,1<<n):
            b=s&-s; V[s]=V[s^b]^powers[b.bit_length()-1]
        for s,z in enumerate(V):R[s]+=(z==0)
    assert R[0]==m and max(R[1:],default=0)<=n-1
    W=[sum((-1)**parity(x&s)*v**d for s,v in enumerate(R))
       for x in range(1<<n)]
    assert min(W)>=0 and sum(W)==(1<<n)*m**d
    return W,sum(W)

def independent_g(n,h):
    f=irreducible(h); m=1<<h
    W=[0]*(1<<n)
    for a,b in product(range(m),repeat=2):
        x=0; p=1
        for j in range(n):x|=parity(p&b)<<j; p=times(p,a,f)
        W[x]+=1
    R,T=smallbias(n,h,1)
    assert all(x*T==y*m*m for x,y in zip(W,R))

def eval_anf(mons,x):return sum(x&m==m for m in mons)&1
def phase(Q,x):
    c,L,E=Q
    return (c+sum(a for i,a in enumerate(L) if x>>i&1)
            +2*sum((x&m)==m for m in E))%4

def anf(vals):
    P=vals[:]; n=(len(P)-1).bit_length()
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:P[x]^=P[x^(1<<i)]
    return [x for x,v in enumerate(P) if v]
def degree(mons):return max((x.bit_count() for x in mons),default=-1)

def choose_weighted(thresholds,u):
    return next(j for j,t in enumerate(thresholds) if u<t)

def samples(as_ints, lookups, n):
    A=[0]*n
    for x in as_ints:
        for i in range(n):A[i]=(A[i]<<1)|((x>>i)&1)
    return sum(T[a] for T,a in zip(lookups,A)) # disjoint bit blocks

def fibers(weights,lookups,Q,H):
    n=len(lookups)
    T=prod(sum(w) for w in weights)
    out=defaultdict(lambda:[0,0]); char=[[0,0] for _ in range(1<<len(H))]
    for Y in product(range(1<<n),repeat=len(weights)):
        mult=prod(w[y] for w,y in zip(weights,Y))
        x=samples(Y,lookups,n)
        b=sum(eval_anf(P,x)<<i for i,P in enumerate(H))
        a,c=UNITS[phase(Q,x)]
        out[b][0]+=a*mult; out[b][1]+=c*mult
        for lam,v in enumerate(char):
            h=(-1)**parity(lam&b); v[0]+=a*mult*h; v[1]+=c*mult*h
    for b in range(1<<len(H)):
        for uv in (0,1):
            assert sum((-1)**parity(b&lam)*v[uv] for lam,v in enumerate(char))==out[b][uv]*(1<<len(H))
    return ({b:(F(a,T),F(c,T)) for b,(a,c) in out.items()},
            [(F(a,T),F(c,T)) for a,c in char])

def product_fibers(laws,Q,H):
    out=defaultdict(lambda:[F(0),F(0)])
    for word in product(*laws):
        x=sum(w[0] for w in word); prob=prod(w[1] for w in word)
        z=sum(eval_anf(P,x)<<i for i,P in enumerate(H))
        a,b=UNITS[phase(Q,x)]
        out[z][0]+=a*prob; out[z][1]+=b*prob
    return {z:tuple(v) for z,v in out.items()}

def assert_near(A,B,err):
    assert sum((a-b)**2 for a,b in zip(A,B))<=err**2

def dyadic_checks(rng):
    runs=0; changed=0
    for it in range(24):
        n=3 if it%3 else 2
        k=2+it%2
        uniform=[1]*(1<<n); gen,_=smallbias(n,6,2)
        laws=[]; Dy=[]; look=[]
        for j in range(n):
            weights=[rng.randrange(1,10) for _ in range(3+j%2)]
            idx=rng.sample(range(4),len(weights))
            A=[(i<<(2*j),F(w,sum(weights))) for i,w in zip(idx,weights)]
            T=[t.numerator*(1<<k)//t.denominator for t in accumulate(p for _,p in A)]
            assert T[-1]==1<<k
            B=[A[choose_weighted(T,u)][0] for u in range(1<<k)]
            prev=0; C=[]
            for (x,p),t in zip(A,T):
                C.append((x,F(t-prev,1<<k))); prev=t
            look.append(B); laws.append(A); Dy.append(C)
        Q=(rng.randrange(4),[rng.randrange(4) for _ in range(2*n)],
           [(1<<i)|(1<<j) for j in range(2*n) for i in range(j) if rng.randrange(2)])
        vals=[u for u in range(1<<(2*n)) if degree([u])<=2]
        H=[rng.sample(vals,4) for _ in range(4)]
        for i in range(k):
            for prefix in product(range(1<<n),repeat=k-1):
                out=[samples(prefix[:i]+(x,)+prefix[i:],look,n) for x in range(1<<n)]
                tags=[phase(Q,x) for x in out]
                assert degree(anf([z&1 for z in tags]))<=1
                assert degree(anf([z>>1 for z in tags]))<=2
                assert all(degree(anf([eval_anf(P,x) for x in out]))<=2 for P in H)
        orig=product_fibers(laws,Q,H); dyadic=product_fibers(Dy,Q,H)
        previous=None; final=None
        for j in range(k+1):
            dp,test=fibers([gen]*j+[uniform]*(k-j),look,Q,H)
            if j==0:
                assert all(dp.get(z,(0,0))==dyadic.get(z,(0,0)) for z in range(1<<len(H)))
                TV=sum(sum(abs(p-q) for (_,p),(_,q) in zip(a,b))/2 for a,b in zip(laws,Dy))
                for z in range(1<<len(H)):
                    assert_near(orig.get(z,(0,0)),dp.get(z,(0,0)),2*TV)
            else:
                changed+=any(a!=b for a,b in zip(previous,test))
                # Finite explicit actual comparison; no bootstrap of
                # worst-case PRG parameters from these toy fixtures.
                for a,b in zip(previous,test):assert_near(a,b,F(1,32))
            previous=test; final=dp
        for z in range(1<<len(H)):
            assert_near(final.get(z,(0,0)),dyadic.get(z,(0,0)),F(k,32))
        runs+=1
    assert changed>0
    return runs,changed

def polynomials_uniform():
    count=0
    for n,d in ((2,1),(3,2),(4,2),(3,3)):
        W,T=smallbias(n,6,d)
        M=[m for m in range(1<<n) if m.bit_count()<=d]
        for a in range(1<<len(M)):
            P=[m for j,m in enumerate(M) if a>>j&1]
            V=[(-1)**eval_anf(P,x) for x in range(1<<n)]
            gap=abs(F(sum(w*v for w,v in zip(W,V)),T)-F(sum(V),1<<n))
            assert gap<=F(1,8)
            count+=1
    return count

def f_at(f,means):
    out=[F(0),F(0)]
    for x in range(1<<len(means)):
        p=prod((1+m*(-1 if x>>i&1 else 1))/2 for i,m in enumerate(means))
        for i,v in enumerate(f[x]):out[i]+=v*p
    return tuple(out)

def fractional_checks(rng):
    n=3; beta=F(1,4); N=0
    W,T=smallbias(n,5,1)
    W=[(v+W[x^7]) for x,v in enumerate(W)]; T*=2
    for it in range(32):
        Q=(rng.randrange(4),[rng.randrange(4) for _ in range(n)],
           [a for a in (3,5,6) if rng.randrange(2)])
        fx=[UNITS[phase(Q,x)] for x in range(1<<n)]
        y=[F(rng.randrange(-7,8),7) for _ in range(n)]
        for z in range(1<<n):
            zz=[(-1 if z>>i&1 else 1)*beta for i in range(n)]
            Y=[m+(1-abs(m))*Z for m,Z in zip(y,zz)]
            target=f_at(fx,Y); by_mix=[F(0),F(0)]
            for u,p in product(range(1<<n),repeat=2):
                # Independent restrictions, then independent residual bits.
                s=prod(abs(m) if u>>i&1 else 1-abs(m) for i,m in enumerate(y))
                s*=prod((1+Z*(-1 if p>>i&1 else 1))/2 for i,Z in enumerate(zz))
                fixed=sum((m<0)<<i for i,m in enumerate(y))
                a=(fixed&u)|(p&~u)
                for i,v in enumerate(fx[a]):by_mix[i]+=s*v
            assert target==tuple(by_mix)
            assert all(1-abs(w)<=(1-abs(v))*(1-b*(1 if v>=0 else -1))
                       for v,w,b in zip(y,Y,zz))
            N+=1
        new=[f_at(fx,[m+(1-abs(m))*beta*(-1 if z>>i&1 else 1)
                     for i,m in enumerate(y)]) for z in range(1<<n)]
        mixture=tuple(sum(F(w,T)*v[i] for w,v in zip(W,new)) for i in (0,1))
        assert_near(mixture,f_at(fx,y),F(1,16))
    return N

def tree_futures(rng):
    # Verify the conditional tree hybrid's degree promise for many
    # arbitrary previous prefixes and fixed later local uniforms.
    n=3; N=0
    for _ in range(48):
        sizes=[rng.randrange(3,9) for _ in range(n)]
        labels=[rng.sample(range(8),s) for s in sizes]
        tables=[[rng.randrange(1,10) for _ in L] for L in labels]
        for j,(s,P) in enumerate(zip(sizes,tables)):
            tables[j]=P+[0]*(8-s); labels[j]+=[0]*(8-s)
        curr=rng.randrange(3)
        offsets=[rng.randrange(1<<curr)<<(3-curr) for _ in range(n)]
        future=[[F(rng.randrange(16),16) for _ in range(2-curr)] for _ in range(n)]
        def finish(y):
            out=0
            for i in range(n):
                start=offsets[i]; width=1<<(3-curr)
                start+=(y>>i&1)*(width//2); width//=2
                for u in future[i]:
                    mid=start+width//2; a=sum(tables[i][start:mid]); b=sum(tables[i][mid:start+width])
                    if a+b and u*(a+b)>=a:start=mid
                    width//=2
                out|=labels[i][start]<<(3*i)
            return out
        Q=(rng.randrange(4),[rng.randrange(4) for _ in range(3*n)],
           [(1<<a)|(1<<b) for b in range(3*n) for a in range(b) if rng.randrange(2)])
        v=[phase(Q,finish(y)) for y in range(1<<n)]
        assert degree(anf([z>>1 for z in v]))<=2
        assert degree(anf([z&1 for z in v]))<=1
        N+=1
    return N

def dependence_checks():
    # k=3, n=2 coordinate fixture enumerates all constrained layer
    # completions; the exact closed forms below cover arbitrary k.
    k=3; n=2; L=[]
    for W in product(range(1<<n),repeat=k-1):
        for b in (0,1):
            Wlast=(W[0]^W[1])^(b*((1<<n)-1))
            L.append(W+(Wlast,))
    for omit in range(k):
        c=defaultdict(int)
        for x in L:c[x[:omit]+x[omit+1:]]+=1
        assert set(c.values())=={2} and len(c)==1<<(n*(k-1))
    for i in range(n):
        c=defaultdict(int)
        for v in L:c[tuple(x>>i&1 for x in v)]+=1
        assert set(c.values())=={len(L)//(1<<k)} and len(c)==1<<k
    tot=sum((-1)**sum(all(not (x>>i&1) for x in v) for i in range(n)) for v in L)
    assert F(tot,len(L))==(1+(1-F(4,1<<k))**n)/2
    gaps=[]
    for k in (3,4,5,6,8,10):
        n=1<<k
        gaps.append((1+(1-F(4,n))**n)/2-(1-F(2,n))**n)
    assert min(gaps)>F(1,3)

def checks():
    rng=Random(920119)
    independent_g(4,5)
    poly=polynomials_uniform()
    runs,changed=dyadic_checks(rng)
    frac=fractional_checks(rng)
    tree=tree_futures(rng)
    dependence_checks()
    print("PASS:",poly,"uniform ANFs;",runs,"layered fiber instances;",changed,
          "changed hybrids;",frac,"fractional restriction identities;",
          tree,"categorical tree futures; dependent counterexample exact.")

if __name__=="__main__":
    checks()
