#!/usr/bin/env python3
"""Direct rational branch circuits and pure-radix module/series controls."""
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



def div(a,b,p):
    q,r=divrem(a,b,p)
    assert not r
    return q

def lin_r(r,s,a,p):
    return rsum(r,rprod((trim((a,)),(1,)),s,p),p)

def obs_at(j,a,p):
    h=(1,)
    for _ in range(j): h=mul(h,((-a)%p,1),p)
    v=pow(h[0],-1,p)
    return rat(sub((1,),scale(h,v,p),p),h,p)

def difference(r,b,p):
    return rsum(r,neg(rfrob(r,b,p),p),p)

def evaluate(u,h,p):
    ans=((),(1,))
    for a,c in enumerate(u):
        if c:ans=lin_r(ans,rfrob(h,p**a,p),c,p)
    return ans

def vadd(a,b,p):
    return add(a,b,p)

def vsub(a,b,p):
    return add(a,scale(b,-1,p),p)

def mixed_checks(rng):
    hits=0;candidates=0; residuals=0
    for p in (3,5,7,11):
        h1=obs_at(1,1,p);h2=obs_at(1,-1,p)
        half=pow(2,-1,p)
        for nu in (0,1,2):
            b=2*p**nu
            P=vsub((1,),(0,)*nu+(half,),p)
            Q=(0,)*nu+(half,)
            # No cancellation of the two top coordinates at any T.
            assert gcd(P,Q,p)==(1,)
            assert rsum(evaluate(P,h1,p),evaluate(Q,h2,p),p)==difference(h1,b,p)
            for _ in range(12):
                a=trim(rng.randrange(p) for i in range(1+(_%2)))
                u=mul(a,P,p);v=mul(a,Q,p)
                if _%2: u=vadd(u,(1,),p)
                k=vsub(mul(P,v,p),mul(Q,u,p),p)
                # Since P+Q=1, the only possible witness is a=(u+v).
                q=rsum(evaluate(u,h1,p),evaluate(v,h2,p),p)
                r=evaluate(vadd(u,v,p),h1,p)
                passed=difference(r,b,p)==q
                assert passed==(not k)
                hits+=passed;candidates+=1
            for tau in range(p):
                assert any(sum(w*pow(tau,i,p) for i,w in enumerate(f))%p for f in (P,Q))
                residuals+=1
    return candidates,hits,residuals

def taylor(q,N,p):
    n,d=q
    u=[0]*N
    dv=pow(d[0],-1,p)
    for i in range(N):
        u[i]=dv*((n[i] if i<len(n) else 0)-sum(d[j]*u[i-j] for j in range(1,min(i+1,len(d)))))%p
    return u

def periodic_reduction(u,nu,p):
    v=[0]*nu
    for j,k in enumerate(u):v[j%nu]=(v[j%nu]+k)%p
    return trim(v)

def pure_checks(rng):
    checks=0; exact=0; coeff=0
    for p in (2,3,5):
        for nu in range(1,5):
            b=p**nu
            N=150
            for i in range(14):
                j=1+i%3
                if j%p==0: j+=1
                h=obs_at(j,1,p)
                a=trim(rng.randrange(p) for _ in range(nu+2))
                delta=(1,)+(0,)*(nu-1)+(p-1,)
                ker=mul(delta,a,p)
                res=trim(rng.randrange(p) for _ in range(nu))
                aplus=vadd(ker,res,p)
                assert periodic_reduction(aplus,nu,p)==res
                ans=taylor(h,N,p)
                assert ans[0]==0
                F=[0]*N
                for x in range(1,N):
                    if not ans[x]:continue
                    j=x
                    while j<N:
                        F[j]=(F[j]+ans[x])%p
                        j*=b
                def apply(seq,w):
                    o=[0]*N
                    power=1
                    for a in w:
                        if a:
                            for r in range((N-1)//power+1):
                                o[r*power]=(o[r*power]+a*seq[r])%p
                        power*=p
                        if power>=N:break
                    return o
                # The high operator orders are compared as operators, but
                # truncated series never allocates a huge p-power array.
                assert apply(F,ker)==apply(ans,a)
                full=apply(F,aplus)
                expected=[(x+y)%p for x,y in zip(apply(F,res),apply(ans,a))]
                assert full==expected
                exact+=not res; checks+=1; coeff+=N
    return checks,exact,coeff

if __name__=='__main__':
    print('Explicit split-pole mixed combinations / witnessed / scalar residual ranks:',
          *mixed_checks(Random(555801)))
    print('Pure-radix congruence panels / zero reduced class / truncated coefficients:',
          *pure_checks(Random(322765)))
