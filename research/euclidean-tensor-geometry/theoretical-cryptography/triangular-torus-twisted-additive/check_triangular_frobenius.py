#!/usr/bin/env python3
"""Independent branch-ring, Frobenius descent, and formal triangular-labelled checks."""
from itertools import product
from random import Random
def trim(a):
    a=list(a)
    while a and not a[-1]: a.pop()
    return tuple(a)

def add(a,b,p):
    return trim(((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p
                for i in range(max(len(a),len(b))))

def scale(a,k,p):
    return trim(k*x%p for x in a)

def mul(a,b,p):
    if not a or not b: return ()
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def divrem(a,b,p):
    q=[0]*max(0,(len(a)-len(b)+1))
    while len(a)>=len(b):
        h=len(a)-len(b)
        k=a[-1]*pow(b[-1],-1,p)%p
        q[h]=k
        a=add(a,(0,)*h+scale(b,-k,p),p)
    return trim(q),a

def gcd(a,b,p):
    while b: a,b=b,divrem(a,b,p)[1]
    return scale(a,pow(a[-1],-1,p),p)


def sub(a,b,p):
    return add(a,scale(b,-1,p),p)

def exact(a,b,p):
    c,d=divrem(a,b,p)
    assert not d
    return c

def shift(a,b):
    if not a: return ()
    out=[0]*(b*(len(a)-1)+1)
    for i,c in enumerate(a): out[b*i]=c
    return trim(out)

def rat(a,b,p):
    a,b=trim(a),trim(b)
    assert b
    if not a: return (), (1,)
    d=gcd(a,b,p)
    a,b=exact(a,d,p),exact(b,d,p)
    c=pow(b[-1],-1,p)
    return scale(a,c,p),scale(b,c,p)

def rsum(x,y,p):
    return rat(add(mul(x[0],y[1],p),mul(x[1],y[0],p),p),mul(x[1],y[1],p),p)

def neg(x,p):
    return scale(x[0],-1,p),x[1]

def rprod(x,y,p):
    return rat(mul(x[0],y[0],p),mul(x[1],y[1],p),p)

def rfrob(x,b,p):
    return rat(shift(x[0],b),shift(x[1],b),p)


def full_rank(M,p):
    d=len(M); A=[x[:] for x in M]
    for j in range(d):
        v=next((i for i in range(j,d) if A[i][j]%p),None)
        if v is None: return False
        A[j],A[v]=A[v],A[j]
        c=pow(A[j][j],-1,p)
        for i in range(j+1,d):
            m=A[i][j]*c%p
            for k in range(j,d): A[i][k]=(A[i][k]-m*A[j][k])%p
    return True

def branch_checks(rng):
    ports=cases=inseparable=0
    for p,N in ((2,2),(3,3),(7,2),(7,3)):
        basis=list(product(range(N),repeat=2))
        indices={v:j for j,v in enumerate(basis)}
        fxs=sorted({pow(v,N,p) for v in range(p)})
        for trial in range(15):
            D={(a,b):rng.randrange(p) for a,b in product(range(4),repeat=2)}
            for y,z in product(fxs,repeat=2):
                xs=[x for x in range(p) if pow(x,N,p)==y]
                zs=[x for x in range(p) if pow(x,N,p)==z]
                vanish=any(sum(c*pow(x,a,p)*pow(w,b,p) for (a,b),c in D.items())%p==0
                           for x,w in product(xs,zs))
                M=[[0]*len(basis) for _ in basis]
                for j,(i,k) in enumerate(basis):
                    for (a,b),c in D.items():
                        ia,ra=divmod(i+a,N); kb,rb=divmod(k+b,N)
                        h=indices[ra,rb]
                        M[h][j]=(M[h][j]+c*pow(y,ia,p)*pow(z,kb,p))%p
                assert full_rank(M,p)!=vanish
                ports+=1; inseparable+=p==N
            cases+=1
    return cases,ports,inseparable

def pth(x,p):
    return all(i%p==0 for c in x for i,a in enumerate(c) if a)

def root(x,p):
    assert pth(x,p)
    return tuple(c[::p] for c in x)

def descent_checks(rng):
    n=found=0
    for p,b in ((2,2),(2,3),(3,2),(3,3),(5,6),(5,7)):
        for j in range(44):
            r=rat(tuple(rng.randrange(p) for _ in range(5)),
                  (1,rng.randrange(p),rng.randrange(p)),p)
            a=rat((1,rng.randrange(p)),(1,rng.randrange(p)),p)
            if j%2==0: r=rfrob(r,p,p)
            q=rsum(r,neg(rprod(rfrob(a,p,p),rfrob(r,b,p),p),p),p)
            assert pth(r,p)==pth(q,p)
            if pth(q,p):
                w=root(r,p)
                assert rsum(w,neg(rprod(a,rfrob(w,b,p),p),p),p)==root(q,p)
                found+=1
            n+=1
    return n,found

def series_checks():
    cases=coefficients=0
    D=157
    for p,b in ((2,5),(3,5),(5,7),(11,8),(13,9)):
        def accum(r,e,c):
            if e<D: r[e]=(r.get(e,0)+c)%p
        def tidy(r): return {e:c for e,c in r.items() if c}
        def subd(r,s):
            t=r.copy()
            for x,y in s.items(): accum(t,x,-y)
            return tidy(t)
        def dil(r,c):
            return {e*c:v for e,v in r.items() if e*c<D}
        def product_d(x,y):
            z={}
            for e,v in x.items():
                for f,w in y.items(): accum(z,e+f,v*w)
            return tidy(z)
        def ga(r):
            t={}
            for e,c in r.items():
                assert e
                while e<D:
                    accum(t,e,c)
                    e*=b
            return tidy(t)
        Y={0:1}
        f=1
        while f<D:
            Y=product_d(Y,{0:1,f:p-1})
            f*=b
        # A genuinely coupled scalar coefficient over the same character.
        q1=product_d(Y,{1:1}); q2=product_d(Y,{2:1})
        q3=product_d(Y,{1:2,2:1,**{j:p-1 for j in range(b,D)}})
        g1,g2,g3=map(ga,(q1,q2,q3))
        assert subd(subd(subd(g3,g1),g2),q1)=={}
        # At the next Frobenius ray height, an exact additive gauge.
        q_high=subd(product_d(dil(Y,p),{p:2}),dil(dil(q1,p),b))
        s=ga(q_high)
        assert subd(subd(s,dil(g1,p)),dil(q1,p))=={}
        cases+=2; coefficients+=2*D
    return cases,coefficients

if __name__=='__main__':
    print('Two-variable norm panels / fibres / inseparable fibres:',*branch_checks(Random(793337)))
    print('Rational Frobenius descent panels / exact rooted witnesses:',*descent_checks(Random(604663)))
    print('Direct triangular formal gauges / checked coefficients:',*series_checks())
