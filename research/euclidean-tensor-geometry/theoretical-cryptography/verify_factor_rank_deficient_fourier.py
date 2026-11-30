#!/usr/bin/env python3
"""Exact conditional Gaussian amplitude and rank-matched coordinate checks."""
from fractions import Fraction as F
from random import Random
from verify_factor_central_pauli_readout import bdot, span
from verify_factor_verified_fourier_coordinates import evalpoly, pack, unpack, wh

if not __debug__:
    raise RuntimeError("Run without -O.")

def power(e):
    a=e//2
    v=F(1<<a) if a>=0 else F(1,1<<(-a))
    return (F(0),v) if e%2 else (v,F(0))
def plus(x,y):
    return x[0]+y[0],x[1]+y[1]
def scale(x,s):
    return x[0]*s,x[1]*s
def mul(x,y):
    return x[0]*y[0]+2*x[1]*y[1],x[1]*y[0]+x[0]*y[1]
def sub(x,y):
    return plus(x,scale(y,-1))
def gt(x,y=(0,0)):
    a,b=sub(x,y)
    if a>=0 and b>=0: return bool(a or b)
    if a<=0 and b<=0: return False
    if a>0: return a*a>2*b*b
    return 2*b*b>a*a

def polar(m,q):
    a=q(0)
    rows=[0]*m
    for i in range(m):
        for j in range(i):
            if q(1<<i|1<<j)^q(1<<i)^q(1<<j)^a:
                rows[i]^=1<<j
                rows[j]^=1<<i
    return rows

def nice_basis(m,B):
    def p(u,v):
        return sum(bdot(B[i],v) for i in range(m) if u>>i&1)&1
    L=[1<<i for i in range(m)]
    R=[]
    pairs=[]
    while L:
        u=L.pop()
        i=next((i for i,v in enumerate(L) if p(u,v)),None)
        if i is None:
            R.append(u)
            continue
        v=L.pop(i)
        pairs.append((u,v))
        L=[w^(u if p(w,v) else 0)^(v if p(w,u) else 0) for w in L]
    return pairs,R

def raw_amp(m,Q,x,pairs,R,enables=None):
    B=polar(m,Q)
    basis=[v for P in pairs for v in P]+list(R)
    assert len(basis)==len(span(basis))==m
    on=([1]*len(pairs)) if enables is None else list(enables)
    assert len(on)==len(pairs)
    def pol(u,v):
        return sum(bdot(B[i],v) for i in range(m) if u>>i&1)&1
    for i,a in enumerate(basis):
        for j,b in enumerate(basis[:i]):
            assert pol(a,b)==int((i^j)==1 and j<len(on)*2 and on[j//2])
    const=Q(0)
    def q(u):
        return Q(u)^const^bdot(u,x)
    s=const
    for i,(a,b) in enumerate(pairs):
        if on[i]:
            s^=q(a)&q(b)
        elif q(a) or q(b):
            return 0,m-2*sum(on)
    if any(q(u) for u in R):
        return 0,m-2*sum(on)
    return (1-2*s)*(1<<(m-sum(on))),m-2*sum(on)

def phases(a,b,c,f,g):
    D=(a,b,c); N=1<<sum(D)
    U=wh([1-2*f(*unpack(z,D)) for z in range(N)],range(a))
    V=wh([1-2*g(*unpack(z,D)) for z in range(N)],range(a,a+b))
    assert sum(u*u for u in U)==N*(1<<a)
    assert sum(v*v for v in V)==N*(1<<b)
    amp=scale(power(-2*sum(D)-a-b),sum(u*v for u,v in zip(U,V)))
    return U,V,amp

def random_test():
    rr=Random(355)
    kinds=set(); sharp=0
    for case in range(52):
        a=rr.randrange(1,5);b=rr.randrange(1,5);c=rr.randrange(1,3)
        n=a+b+c;D=(a,b,c);N=1<<n
        sel_x=(1<<a)-1
        sel_y=((1<<b)-1)<<a
        def phase(sel):
            v=[z for z in range(N) if z.bit_count()<=3 and (z&sel).bit_count()<=2]
            terms=rr.sample(v,min(len(v),rr.randrange(4,18)))
            return lambda x,y,t:evalpoly(terms,pack((x,y,t),D))
        f,g=phase(sel_x),phase(sel_y)
        U,V,ref=phases(a,b,c,f,g)
        P={};Q={}
        exact=(0,0);lo=(0,0);ma=mb=F(0)
        grades=[]
        for j in range(N):
            x,y,t=unpack(j,D)
            F0=lambda z:f(z,y,t)
            G0=lambda z:g(x,z,t)
            if (y,t) not in P:
                P[(y,t)]=nice_basis(a,polar(a,F0))
            if (x,t) not in Q:
                Q[(x,t)]=nice_basis(b,polar(b,G0))
            u,k=raw_amp(a,F0,x,*P[(y,t)])
            v,l=raw_amp(b,G0,y,*Q[(x,t)])
            assert (u,v)==(U[j],V[j])
            if not (u and v):
                continue
            kinds.add(abs(k-l))
            term=power(k+l-2*n)
            exact=plus(exact,scale(term,1 if (u>0)==(v>0) else -1))
            grades.append((abs(k-l),term))
            if rr.randrange(3)==0:
                ma+=F(1,1<<(n-k))
                mb+=F(1,1<<(n-l))
                lo=plus(lo,scale(term,1 if (u>0)==(v>0) else -1))
        assert exact==ref
        diff=sub(ref,lo)
        assert not gt(mul(diff,diff),((1-ma)*(1-mb),0))
        for d in range(1,5):
            far=(0,0)
            for k,v in grades:
                if k>=d:
                    far=plus(far,v)
            bound=scale(power(d),F(2,1+(1<<d)))
            assert not gt(far,bound)
        sharp+=int(ma>0 and mb>0)
    assert len(kinds)>=4 and sharp>=45
    print('PASS independently normalized 52 random quadratic Fourier overlaps; rank differences',sorted(kinds))

def switched(m,extras):
    # t_i controls both conditional two-by-two polar blocks. Extra H's
    # appear on the f side only, so the ranks differ by a fixed offset.
    a=2*m+extras;b=2*m;c=m+3;n=a+b+c
    two=(1<<b)-1
    def qp(x,t):
        return sum((t>>j&1)*((x>>(2*j))&1)*((x>>(2*j+1))&1) for j in range(m))&1
    def r(t):
        return int(t>>m==7)
    f=lambda x,y,t:bdot(x&two,y)^qp(x,t)^r(t)
    g=lambda x,y,t:bdot(x&two,y)^qp(y,t)
    U,V,actual=phases(a,b,c,f,g)
    expected=scale(power(-extras),F(3,4))
    assert actual==expected
    # Uniform full-sized parameter words; the disabled x slots are dummies.
    D=(a,b,c);N=1<<n
    seen={}
    checked=0
    nu=sig=0
    for j in range(N):
        p,y,t=unpack(j,D)
        mask=sum(3<<(2*i) for i in range(m) if t>>i&1)
        masked=p&mask
        x=masked|(y&~mask)|(p&~two)
        # Validation includes the radical support for the extra H's.
        if x&~two:
            continue
        w=pack((x,y,t),D)
        assert x&mask==masked and not x&~two
        if checked<64:
            pairs=[(1<<(2*i),1<<(2*i+1)) for i in range(m)]
            enables=[t>>i&1 for i in range(m)]
            assert raw_amp(a,lambda z:f(z,y,t),x,pairs,[1<<i for i in range(b,a)],enables)[0]==U[w]
            assert raw_amp(b,lambda z:g(x,z,t),y,pairs,[],enables)[0]==V[w]
            checked+=1
        assert (U[w]>0)==((V[w]>0)^bool(r(t)))
        assert abs(U[w])==1<<(a-(t&((1<<m)-1)).bit_count())
        assert abs(V[w])==1<<(b-(t&((1<<m)-1)).bit_count())
        seen[w]=seen.get(w,0)+1
        nu+=1;sig+=(1-2*r(t))
    for w,ct in seen.items():
        x,y,t=unpack(w,D)
        kap=2*(m-(t&((1<<m)-1)).bit_count())
        assert ct==1<<kap
    assert F(nu,N)==F(1,1<<extras)
    assert scale(power(extras),F(sig,N))==actual
    assert F(nu*(1<<extras),N)==1
    print('PASS shared independent pair switches',m,'imbalance',extras,'physical overlap',actual,
          'parameter coverage',F(nu,N),'unique coordinates',len(seen))

if __name__=='__main__':
    random_test()
    switched(2,0)
    switched(2,1)
    switched(1,4)
