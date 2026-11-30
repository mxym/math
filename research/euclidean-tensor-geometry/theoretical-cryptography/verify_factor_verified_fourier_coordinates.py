#!/usr/bin/env python3
"""Exact normalized partial-Fourier overlap tests with verified pivot coordinates."""
from fractions import Fraction as F
from random import Random
from verify_factor_central_pauli_readout import bdot, ids, solve

if not __debug__:
    raise RuntimeError("Run without -O.")

def pack(I,D):
    s=m=0
    for x,d in zip(I,D):
        assert 0<=x<1<<d
        s|=x<<m
        m+=d
    return s
def unpack(x,D):
    a=[]
    for d in D:
        a.append(x&((1<<d)-1))
        x>>=d
    return tuple(a)

def dot(A,x):
    return sum(bdot(r,x)<<i for i,r in enumerate(A))

def invertible(A):
    h=len(A)
    q=solve(h,[(r,0) for r in A])
    return not q[1]

def identity(n):
    return [1<<i for i in range(n)]

def adjugate(A):
    h=len(A)
    if h==1:
        return [1]
    assert h==2
    a,b=A
    return [((b>>1)&1)|(a&2),(b&1)|((a&1)<<1)]

def product(A,B):
    # A treated as rows, B as columns only through matrix-vector evaluation.
    d=len(B)
    return tuple(dot(A,dot(B,1<<j)) for j in range(d))

def evalpoly(S,x):
    return sum((u&x)==u for u in S)&1

def wh(a,subset):
    a=list(a)
    for j in subset:
        h=1<<j
        for k in range(0,len(a),2*h):
            for i in range(k,k+h):
                u,v=a[i],a[i+h]
                a[i],a[i+h]=u+v,u-v
    return a

def explicit(a,b,c,Ff,Gg):
    A,l,qf=Ff;B,m,qg=Gg
    D=(a,a,b,b,c)
    N=1<<sum(D)
    ff=[];gg=[]
    for z in range(N):
        x,v,y,w,t=unpack(z,D)
        p=bdot(x,dot(A(y,w,t),v)^l(y,w,t))^qf(v,y,w,t)
        q=bdot(y,dot(B(x,v,t),w)^m(x,v,t))^qg(w,x,v,t)
        ff.append(1-2*p);gg.append(1-2*q)
    alpha=wh(ff,range(2*a))
    gamma=wh(gg,range(2*a,2*a+2*b))
    sign=F(sum(x*y for x,y in zip(alpha,gamma)),N*(1<<(a+b)))
    assert sum(x*x for x in alpha)==N*(1<<(2*a))
    assert sum(x*x for x in gamma)==N*(1<<(2*b))
    return alpha,gamma,sign

def section(a,b,c,Ff,Gg,decode,choices,verify_small=False,dual=None):
    A,l,qf=Ff;B,m,qg=Gg
    D=(a,a,b,b,c)
    n=sum(D); N=1<<n
    coord_set=set();count=0;sig=0;dup=0
    for code in range(N):
        raw=unpack(code,D)
        local=set()
        for T in choices:
            U,p,q=T(raw)
            x,v,y,w,t=U
            AX=A(y,w,t);BY=B(x,v,t)
            if verify_small:
                inv=(product(AX,adjugate(AX))==tuple(identity(a)) and
                     product(BY,adjugate(BY))==tuple(identity(b)))
                assert inv==(invertible(AX) and invertible(BY))
            else:
                inv=invertible(AX) and invertible(BY)
            if not inv or decode(U,p,q)!=raw:
                continue
            if (dot(AX,p)^l(y,w,t))!=x or (dot(BY,q)^m(x,v,t))!=y:
                continue
            word=pack(U,D)
            if word in local:
                dup+=1
                continue
            local.add(word)
            assert word not in coord_set
            coord_set.add(word)
            phase=bdot(v,p)^qf(p,y,w,t)^bdot(w,q)^qg(q,x,v,t)
            atom=1-2*phase
            count+=1
            sig+=atom
            if dual is not None:
                alpha,gamma,_=dual
                assert abs(alpha[word])==1<<a and abs(gamma[word])==1<<b
                assert alpha[word]*gamma[word]==atom*(1<<(a+b))
    mu,part=F(count,N),F(sig,N)
    if dual is not None:
        phase=dual[2]
        assert abs(phase-part)<=1-mu
    return mu,part,dup

def standard(U,p,q):
    x,v,y,w,t=U
    return p,v,q,w,t

def polish(Ff,Gg,it,seed=0):
    A,l,q_f=Ff;B,m,q_g=Gg
    def candidate(z):
        p,v,q,w,t=z
        x=seed
        y=0
        for _ in range(it):
            x=dot(A(y,w,t),p)^l(y,w,t)
            y=dot(B(x,v,t),q)^m(x,v,t)
        return (x,v,y,w,t),p,q
    return candidate

def random_phase():
    rr=Random(354)
    witnessed=bad=improved=0
    for case in range(72):
        a=rr.randrange(1,3);b=rr.randrange(1,3);c=rr.randrange(1,3)
        def pq(n,d,q):
            allowed=[i for i in range(1<<n) if i.bit_count()<=d]
            return rr.sample(allowed,min(len(allowed),q))
        def setup(a,b,c):
            bit_n=2*b+c
            entries=[[pq(bit_n,1,rr.randrange(1,3)) for _ in range(a)] for i in range(a)]
            l=[pq(bit_n,2,rr.randrange(1,4)) for _ in range(a)]
            p=pq(a+bit_n,3,rr.randrange(2,9))
            def A(y,w,t):
                z=pack((y,w,t),(b,b,c))
                return [sum(evalpoly(L,z)<<i for i,L in enumerate(r)) for r in entries]
            def lin(y,w,t):
                z=pack((y,w,t),(b,b,c))
                return sum(evalpoly(L,z)<<i for i,L in enumerate(l))
            def Q(x,y,w,t):
                return evalpoly(p,pack((x,y,w,t),(a,b,b,c)))
            return A,lin,Q
        Ff=setup(a,b,c);Gg=setup(b,a,c)
        D=explicit(a,b,c,Ff,Gg)
        one=[polish(Ff,Gg,1)]
        more=one+[polish(Ff,Gg,i,seed=j) for i,j in ((2,0),(3,0),(2,1))]
        u,v,z=section(a,b,c,Ff,Gg,standard,one,True,D)
        x,y,k=section(a,b,c,Ff,Gg,standard,more,True,D)
        assert x>=u
        witnessed+=bool(x)
        bad += x<1
        improved += x>u
    assert witnessed and bad and improved
    print('PASS partial FWHT/random singular pencils:',72,'nonzero witnesses',witnessed,
          'partial cover',bad,'candidate-list improvement',improved)

def rank_failure(m):
    I=lambda y,w,t:identity(m)
    a=lambda t:t&1
    b=lambda t:t>>1&1
    Ff=(I,lambda y,w,t:a(t)*y,lambda p,y,w,t:bdot(w,y^(b(t)*p)))
    Gg=(I,lambda x,v,t:b(t)*x,lambda q,x,v,t:bdot(v,x^(a(t)*q)))
    def T(z):
        p,v,q,w,t=z
        return (p^a(t)*q,v,q^b(t)*p,w,t),p,q
    dual=explicit(m,m,2,Ff,Gg)
    b0=F(3,4)+F(1,1<<(2*m+2))
    assert dual[-1]==b0
    got=section(m,m,2,Ff,Gg,standard,[T],False,dual)
    assert got==(b0,b0,0)
    print('PASS coupled singular-cell rank defect',m,'preimage count',1<<m,'physical bias',b0)

def bidiagonal(m,t):
    return [(1<<i)|(((t>>i)&1)<<(i+1)) if i<m-1 else 1<<i for i in range(m)]

def high_inverse(m):
    c=max(m-1,3)
    A=lambda y,w,t:bidiagonal(m,t)
    Tdelta=lambda x,v,t:dot(A(0,0,t),x)^x
    Ff=(A,lambda y,w,t:y,
        lambda p,y,w,t:bdot(w,p^dot(A(0,0,t),p)^y)^int(t&7==7))
    Gg=(A,Tdelta,lambda q,x,v,t:bdot(v,q^x))
    def T(z):
        p,v,q,w,t=z
        x=p^q
        y=dot(A(0,0,t),p)^x
        return (x,v,y,w,t),p,q
    dual=explicit(m,m,c,Ff,Gg)
    assert dual[-1]==F(3,4)
    cert=section(m,m,c,Ff,Gg,standard,[T],False,dual)
    assert cert==(1,F(3,4),0)
    print('PASS high inverse degree',m-1,'but exact full candidate coverage, physical bias 3/4')

def fiber(m):
    c=max(m-1,1)
    A=lambda y,w,t:bidiagonal(m,t)
    same=lambda y,w,t:y
    Q=lambda p,y,w,t:bdot(p,w)
    C=(A,same,Q);D=(A,same,Q)
    dual=explicit(m,m,c,C,D)
    assert dual[-1]==1
    # Parameter contains one pivot (both pivots agree) and one fiber address.
    def decoder(U,p,q):
        x,v,y,w,t=U
        return p,v,x,w,t
    def T(z):
        p,v,x,w,t=z
        return (x,v,dot(A(0,0,t),p)^x,w,t),p,p
    cert=section(m,m,c,C,D,decoder,[T,T],False,dual)
    assert cert==(1,1,1<<(4*m+c))
    def unaugmented(z):
        p,v,q,w,t=z
        return (0,v,dot(A(0,0,t),p),w,t),p,q
    cert0=section(m,m,c,C,D,standard,[unaugmented],False,dual)
    assert cert0==(F(1,1<<m),F(1,1<<m),0)
    print('PASS need fiber address: ordinary coverage',cert0[0],'tagged recovery',cert[0])

if __name__=='__main__':
    random_phase()
    for m in (1,2,3):
        rank_failure(m)
    for m in (2,3):
        high_inverse(m)
        fiber(m)
