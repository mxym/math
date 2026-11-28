#!/usr/bin/env python3
"""Exact nonsplit middle-layer witnesses and independent profile arithmetic."""
from functools import lru_cache
from itertools import product
from random import Random

def Nu(m):
    return (m//2)**2+int(m>=3 and m%2==1)

def exponents(e,m):
    h,o=divmod(e,2)
    return (h*m*(2*m+1)+o*m*(m+1)//2,
            h*(m*m+1)+o*(m*m//4+1)-1,
            h*(m*m+1)+o*(Nu(m)+1)-1)

@lru_cache(None)
def profiles(e,q,n):
    if not n: return frozenset(((1,0),))
    ans=set()
    for a in range(1,n+1):
        choices=[(2,exponents(e,a)[0])]
        for f in range(1,a+1):
            if a%f: continue
            S,G,U=exponents(e,a//f)
            choices.extend(((q**f-1,f*G),(q**f+1,f*U)))
        for u,d in choices:
            ans.update((u*v,d+b) for v,b in profiles(e,q,n-a))
    return frozenset(ans)

cnt=0
for e,q,n in product(range(1,8),(3,5,9,27),range(1,10)):
    E=exponents(e,n)[0]
    Q=profiles(e,q,n)
    assert max(a for a,b in Q)==(q+1)**n
    assert max(b for a,b in Q)==E
    assert {(a,b) for a,b in Q if a*q**b>=2*q**E}=={(2,E)}
    cnt+=len(Q)
print("arithmetic order-profile witnesses",cnt)

c=lambda m:1+Nu(m)
rr=0
for a,b in product(range(1,100),repeat=2):
    assert c(a+b)>=c(a)+c(b)
    assert b*c(a)<=c(a*b)
    assert 2*b*(a*a//4+1)<=c(2*a*b)
    assert Nu(a)<=a*a//4
    rr+=1
print("nonsplit field partitions",rr)

def rank(A,p):
    A=[list(r) for r in A]
    j=0
    for k in range(len(A[0])):
        i=next((i for i in range(j,len(A)) if A[i][k]%p),None)
        if i is None: continue
        A[j],A[i]=A[i],A[j]
        den=pow(A[j][k],-1,p)
        for i in range(j+1,len(A)):
            t=A[i][k]*den%p
            A[i]=[(x-t*y)%p for x,y in zip(A[i],A[j])]
        j+=1
        if j==len(A): break
    return j

def unitary_witness(p,e,m,seed):
    # Work with explicit x+iy pairs over Z/p^e, i^2=-1, without
    # using the matrix or group-enumeration algorithms of the other replay.
    Q=p**e; h=e//2
    z=(0,0); u=(1,0); ii=(0,1)
    def add(x,y): return ((x[0]+y[0])%Q,(x[1]+y[1])%Q)
    def neg(x): return (-x[0]%Q,-x[1]%Q)
    def mul(x,y):
        a,b=x; c,d=y
        return ((a*c-b*d)%Q,(a*d+b*c)%Q)
    def conj(x): return (x[0],-x[1]%Q)
    def scale(a,x): return (a*x[0]%Q,a*x[1]%Q)
    def diag(x): return tuple(x if i==j else z for i in range(m) for j in range(m))
    zero=diag(z); I=diag(u)
    def plus(x,y): return tuple(add(a,b) for a,b in zip(x,y))
    def minus(x): return tuple(neg(a) for a in x)
    def times(x,y):
        L=[]
        for i,j in product(range(m),repeat=2):
            t=z
            for k in range(m):
                t=add(t,mul(x[i*m+k],y[k*m+j]))
            L.append(t)
        return tuple(L)
    def op(i,j,x):
        v=list(zero); v[i*m+j]=x; return tuple(v)
    def adj(a):
        return tuple(conj(a[(m-1-j)*m+(m-1-i)]) for i in range(m) for j in range(m))
    whole=[]; middle=[diag(ii)]; r=m//2
    for i,j in product(range(m),repeat=2):
        k,l=m-1-j,m-1-i
        if (i,j)>(k,l): continue
        a=op(i,j,ii)
        if (i,j)==(k,l):
            whole.append(a)
        else:
            whole += [plus(a,op(k,l,ii)),plus(op(i,j,u),op(k,l,neg(u)))]
    for i in range(r):
        middle.append(op(i,m-1-i,ii))
        for j in range(i+1,r):
            middle += [plus(op(i,m-1-j,u),op(j,m-1-i,neg(u))),
                       plus(op(i,m-1-j,ii),op(j,m-1-i,ii))]
    if m>=3 and m%2:
        middle.append(plus(op(0,r,u),op(r,m-1,neg(u))))
    assert len(whole)==m*m and len(middle)==c(m)
    assert rank([[z%p for p2 in x for z in p2] for x in whole],p)==m*m
    assert rank([[z%p for p2 in x for z in p2] for x in middle],p)==c(m)
    for x in (*whole,*middle):
        assert adj(x)==minus(x)
    for x in middle:
        for y in middle:
            assert times(x,y)==times(y,x)
    rng=Random(seed)
    def sample():
        A=zero
        gs=middle if e%2 else []
        for k,v in ((h,gs),(h if e%2==0 else h+1,whole)):
            for general in v:
                coef=p**k*rng.randrange(Q)
                A=plus(A,tuple(scale(coef,a) for a in general))
        return A
    def cayley(x):
        inv=I; power=I
        for _ in range(1,e):
            power=times(power,x)
            inv=plus(inv,power)
        assert times(plus(I,minus(x)),inv)==I
        return times(plus(I,x),inv)
    # On the suffix block, check the alternating trace form independently
    # on all real/imaginary basis pairs of the original bound form.
    def trace_alt(i,j):
        a,b=divmod(i,2); c,d=divmod(j,2)
        x=(u,ii)[b]; y=(u,ii)[d]
        return 2*mul(ii,mul(x,conj(y)))[0]%Q if a+c==m-1 else 0
    B=[[trace_alt(i,j) for j in range(2*m)] for i in range(2*m)]
    assert rank(B,p)==2*m and all(B[i][i]==0 for i in range(2*m))
    for _ in range(10):
        x,y=sample(),sample()
        a,b=cayley(x),cayley(y)
        assert times(a,adj(a))==I
        assert times(a,b)==cayley(plus(x,y))
        sc=cayley(diag((0,p*rng.randrange(Q)%Q)))
        assert times(sc,adj(sc))==I and times(sc,a)==times(a,sc)
        # Realification of the S-action induces the same alternating form.
        cols=[]
        for j in range(m):
            cols.extend([tuple(t for i in range(m) for t in (a[i*m+j] if k==0 else mul(ii,a[i*m+j])))
                         for k in range(2)])
        for i,j in product(range(2*m),repeat=2):
            val=sum(cols[i][t]*B[t][s]*cols[j][s]
                    for t,s in product(range(2*m),repeat=2))%Q
            assert val==B[i][j]
    return (len(middle),len(whole),10)

summary=[0]*3
for p,e,m in product((3,7),(2,3,4,5),range(1,8)):
    a=unitary_witness(p,e,m,17*p+100*e+m)
    summary=[x+y for x,y in zip(summary,a)]
print("unitary bases / ambient bases / exact Cayley products",*summary)

def unitary_candidates(e,q,n):
    for a in range(1,n+1):
        for f in range(1,a+1):
            if not a%f and f%2:
                exp=exponents(e,a//f)[2]
                yield a,q**f+1,f*exp
            if not a%(2*f):
                exp=exponents(e,a//(2*f))[1]
                yield a,q**(2*f)-1,2*f*exp

nn=0
for e,q in product(range(1,8),(3,5,7,9,27)):
    largest=[1]; primefree=[1]; pure_p_exp=[0]
    for n in range(1,41):
        plans=list(unitary_candidates(e,q,n))
        largest.append(max(t*q**v*largest[n-a] for a,t,v in plans))
        primefree.append(max(t*primefree[n-a] for a,t,v in plans))
        pure_p_exp.append(max(v+pure_p_exp[n-a] for a,t,v in plans))
        assert pure_p_exp[-1]==exponents(e,n)[2]
        assert primefree[-1]==(q+1)**n
        if e>=2:
            ans=(q+1)*q**exponents(e,n)[2]
        elif n<=3:
            ans=(q+1)**n
        else:
            ans=(q+1)**(1+n%2)*q**((n//2)**2)
        assert largest[-1]==ans, (e,q,n,largest[-1],ans)
        if e==1 and n>=5 and n%2:
            assert (q+1)*q**(n*n//4)>ans
        nn+=1
print("unitary unrestricted profile optimizations",nn)
