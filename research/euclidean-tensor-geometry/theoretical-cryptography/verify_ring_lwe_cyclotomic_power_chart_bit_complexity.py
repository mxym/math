"""Replay exact basis, mean and degree identities for fully supplied toy laws.
The chirp fixture is a floating sign/index sanity check, not a precision proof.
No Gaussian sampler, inverse procedure or deployed parameters.
"""
from cmath import exp
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, pi


def conv(a,b,q=None):
    c = [0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            c[i+j] += v*w
    return c if q is None else [x%q for x in c]


def divrem(a,b):
    n = len(b)-1
    m = len(a)-n-1
    assert b[-1] == 1 and m >= 0
    s, t = list(a), [0]*(m+1)
    for i in range(m,-1,-1):
        t[i] = s[i+n]
        for j,v in enumerate(b):
            s[i+j] -= t[i]*v
    return tuple(t),tuple(s[:n])


@lru_cache(None)
def cyclo(M):
    a = (-1,) + (0,)*(M-1) + (1,)
    for d in range(1,M):
        if M%d == 0:
            a,r = divrem(a,cyclo(d))
            assert not any(r)
    return a


def factors(M):
    a,j = [],2
    while j*j <= M:
        while M%j == 0:
            a.append(j)
            M //= j
        j += 1
    return a+([M] if M>1 else [])


def prime_powers(M):
    out=[]
    for p in sorted(set(factors(M))):
        mi=p**factors(M).count(p)
        out.append((mi,p))
    return out


def serdiv(a,b,k,q):
    assert gcd(b[0],q) == 1
    c = []
    for j in range(k):
        c.append(((a[j] if j<len(a) else 0) -
                  sum(b[i]*c[j-i] for i in range(1,min(j,len(b)-1)+1))) *
                 pow(b[0],-1,q)%q)
    return c


def fast_cyclo_formula(M,q):
    m,f=1,[(-1)%q,1]
    for p in factors(M):
        g=[0]*((len(f)-1)*p+1)
        g[::p]=f
        f=g if m%p==0 else serdiv(g,f,(len(f)-1)*(p-1)+1,q)
        m *= p
    return f


def to_power(a,M):
    pp=prime_powers(M)
    exps=list(product(*(range(mi-mi//p) for mi,p in pp)))
    arr = [0]*M
    for x,t in zip(a,exps):
        idx=sum((M//mi)*k for (mi,p),k in zip(pp,t))%M
        arr[idx]+=x
    f=cyclo(M)
    n=len(f)-1
    if M == n:
        return tuple(arr)
    return divrem(arr,f)[1]


def to_powerful(a,M):
    pp=prime_powers(M)
    arr = {}
    for k,b in enumerate(a):
        t = tuple((k*pow(M//mi,-1,mi))%mi for mi,p in pp)
        arr[t] = arr.get(t,0)+b
    sizes=[mi for mi,p in pp]
    for j,(mi,p) in enumerate(pp):
        u=mi//p
        sizes[j]-=u
        arr={t:arr.get(t,0)-
             arr.get(t[:j]+((p-1)*u+t[j]%u,)+t[j+1:],0)
             for t in product(*(range(sz) for sz in sizes))}
    return tuple(arr[t] for t in product(*(range(sz) for sz in sizes)))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def exact_tests():
    mod=mean=chart=0
    for M in list(range(1,44))+[48,60,63,70,72,84,90,105,120,210]:
        f=cyclo(M)
        n=len(f)-1
        assert M<=2*n*n
        e=[i*i-2*i-3 for i in range(n)]
        assert to_power(to_powerful(e,M),M)==tuple(e)
        assert to_powerful(to_power(e,M),M)==tuple(e)
        cols=[to_powerful([int(j==i) for j in range(n)],M) for i in range(n)]
        ell=[(-1)**j*(j+1) for j in range(n)]
        assert dot(ell,to_powerful(e,M))==dot([dot(ell,column) for column in cols],e)
        chart+=2*n+1
        for q in (2,4,6,9,15,21,25,37,2**37+6):
            modular=fast_cyclo_formula(M,q)
            assert modular==[x%q for x in f]
            mod+=1
            s=[(-1)**j*(j*j+11)%q for j in range(n)]
            a=[(15*j*j-2*j+7)%q for j in range(n)]
            U=serdiv(conv(modular[::-1],s,q)[:n],modular[::-1],2*n-1,q)
            for j,k in enumerate(conv(a[::-1],U,q)[n-1:2*n-1]):
                c=[0]*j+a
                r=c+[0]*(n-len(c)) if len(c)<n+1 else divrem(c,f)[1]
                assert k==dot(s,r)%q
                mean+=1
    return mod,mean,chart


def chirp_tests():
    count=0
    for M in (1,2,3,8,9,15,20,21,25,31,54,65,105,210):
        x=[0j]*M
        for j in range(M):
            if gcd(j,M)==1 and j<=(-j)%M:
                x[j]=complex((21*j+14)%17-8,0 if j==(-j)%M else j%11-6)
                x[-j%M]=x[j].conjugate()
        c=lambda j:exp(1j*pi*((j*j)%(2*M))/M)
        L=conv([v*c(k) for k,v in enumerate(x)],
               [c(j).conjugate() for j in range(-M+1,M)])
        for j in range(M):
            y=c(j)*L[M-1+j]
            z=sum(v*exp(2j*pi*((k*j)%M)/M) for k,v in enumerate(x))
            assert abs(y-z)<5e-11*M
            assert abs(y.imag)<5e-11*M
            count+=1
    return count


def guard_tests():
    count=0
    for M,J,frac,P,L0,L1 in product((1,15,30,105),(1,31),(0,9),(1,47),(0,19),(0,9)):
        n=sum(gcd(j,M)==1 for j in range(M))
        D=P+(16*J*n+15).bit_length()+8
        # Use 16*2^L1*(D+1) for V+1, rather than the sharper square root.
        z=J*n*M*(D+1)+2
        W=P+frac+L0+L1+(z-1).bit_length()+32
        delta=F(256*M*(D+1)*2**L1,2**W)
        assert J*n*2**(frac+1)*(1+2**L0)*delta <= F(1,2**(P+3))
        count+=1
    return count


if __name__=='__main__':
    print('PASS modular polys / means / charts; chirp entries; guard cells:',
          exact_tests(),chirp_tests(),guard_tests())
