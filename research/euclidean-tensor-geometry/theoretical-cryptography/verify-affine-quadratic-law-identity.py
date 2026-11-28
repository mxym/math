"""Exact small checks for explicit affine quadratic value laws.

Square queries are evaluated only on tiny manufactured moduli in this file.
The large-power check concerns solely the deterministic two-part procedure.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def identity(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def quadratic(A,x):
    return dot(x,[dot(row,x) for row in A])


def transform(A,b,V,m):
    # V is a list of new columns.
    U=[[dot(row,x) for row in A] for x in V]
    return [[dot(x,u)%m for x in V] for u in U],[dot(b,x)%m for x in V]


def crt(a,m,b,n):
    if n==1:
        return a%m
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)


def sat(M,a):
    return gcd(M,pow(a,M.bit_length(),M))


def odd_diag(A,b,m):
    n=len(b)
    g=gcd(m,*(a for row in A for a in row))
    if not n or g==m:
        return [0]*n,[x%m for x in b]
    f=sat(m,m//g)
    def split(f):
        h=m//f
        assert gcd(f,h)==1
        p,u=odd_diag([[a%f for a in row] for row in A],[x%f for x in b],f)
        q,v=odd_diag([[a%h for a in row] for row in A],[x%h for x in b],h)
        return [crt(x,f,y,h) for x,y in zip(p,q)],[crt(x,f,y,h) for x,y in zip(u,v)]
    if f!=m:
        return split(f)
    for i in range(n):
        for j in range(i,n):
            value=A[i][i] if i==j else A[i][i]+2*A[i][j]+A[j][j]
            f=m//sat(m,value//g)
            if f==1:
                continue
            if f!=m:
                return split(f)
            e=identity(n)
            v=e[i][:]
            if j!=i:
                v[j]=1
            W=[v]+e[:i]+e[i+1:]
            B,c=transform(A,b,W,m)
            u=pow(B[0][0]//g,-1,m//g)
            C=identity(n)
            for k in range(1,n):
                C[k][0]=-(B[0][k]//g*u%(m//g))
            B,c=transform(B,c,C,m)
            assert all(B[0][k]==B[k][0]==0 for k in range(1,n))
            p,t=odd_diag([row[1:] for row in B[1:]],c[1:],m)
            return [B[0][0]]+p,[c[0]]+t
    raise AssertionError("nonzero active branch without candidate")


def normal_odd(A,b,c,m):
    if m==1:
        return 1,0,[0]*len(b)
    a,b=odd_diag(A,b,m)
    g0=[gcd(m,x) for x in a]
    assert all(y%x==0 for x,y in zip(g0,g0[1:]))
    P=m
    for x,y in zip(a,b):
        if P==1:
            break
        g=gcd(P,x)
        h=gcd(g,y)
        s=sat(P,g//h)
        P=(P//s)*gcd(s,h)
    for x,y in zip(a,b):
        g=gcd(P,x)
        assert y%g==0
        ell=P//g
        t=0 if ell==1 else (y//g)*pow(2*x//g,-1,ell)%ell
        assert (2*x*t-y)%P==0
        c-=x*t*t
    return P,c%P,[x%P for x in a]


def grouped_queries(a,b,P):
    n=len(a)
    g=[gcd(P,x) for x in a]
    if g!=[gcd(P,y) for y in b]:
        return None
    out=[]
    for l in range(n):
        m,u=1,0
        for r in range(l,n):
            d=gcd(sat(P,P//g[r]),P//sat(P,g[r]//g[l]))
            if l:
                d=gcd(d,sat(P,g[l]//g[l-1]))
            if r+1<n:
                d=gcd(d,sat(P,g[r+1]//g[r]))
            if d==1:
                continue
            v=1
            for k in range(l,r+1):
                v=v*(a[k]//g[k])*pow(b[k]//g[k],-1,d)%d
            assert gcd(m,d)==1
            u=crt(u,m,v,d)
            m*=d
        if m>1:
            assert P%m==0 and gcd(m,u)==1
            out.append((m,u))
    return out


def odd_compare(form,other,m):
    P,c,a=normal_odd(*form,m)
    Q,d,b=normal_odd(*other,m)
    if (P,c)!=(Q,d):
        return False
    if P==1:
        return True
    qs=grouped_queries(a,b,P)
    return qs is not None and all(any(x*x%k==u for x in range(k)) for k,u in qs)


def v2(x,e):
    return min(e,(x&-x).bit_length()-1) if x else e


def solve(U,b,m):
    if len(U)==1:
        return [b[0]*pow(U[0][0],-1,m)%m]
    (a,r),(s,d)=U
    f=pow(a*d-r*s,-1,m)
    return [f*(d*b[0]-r*b[1])%m, f*(a*b[1]-s*b[0])%m]


def two_blocks(A,b,e):
    n=len(b); m=1<<e
    if not n:
        return []
    v=min(v2(a,e) for row in A for a in row)
    if v==e:
        return [(e,[[0]],[x]) for x in b]
    ix=next(((i,) for i in range(n) if v2(A[i][i],e)==v),None)
    if ix is None:
        ix=next((i,j) for i in range(n) for j in range(i+1,n) if v2(A[i][j],e)==v)
    E=identity(n)
    B,c=transform(A,b,[E[i] for i in ix]+[E[i] for i in range(n) if i not in ix],m)
    k=len(ix)
    U=[[B[i][j]>>v for j in range(k)] for i in range(k)]
    C=identity(n)
    for j in range(k,n):
        t=solve(U,[B[i][j]>>v for i in range(k)],m>>v)
        C[j][:k]=[-u for u in t]
    B,c=transform(B,c,C,m)
    assert all(B[i][j]==B[j][i]==0 for i in range(k) for j in range(k,n))
    return [(v,U,c[:k])]+two_blocks([row[k:] for row in B[k:]],c[k:],e)


def rootadd(d,x,w,m):
    x%=m
    if x>=m//2:
        x-=m//2
        w=-w
    d[x]+=w
    if not d[x]:
        del d[x]


def block_phase(U,b,v,j):
    m=1<<j
    if j<=v:
        return {0:F(1)} if all(x%m==0 for x in b) else {}
    if any(x%(1<<v) for x in b):
        return {}
    s=j-v
    b=[x>>v for x in b]
    offset=0
    if s>=2:
        if any(x&1 for x in b):
            return {}
        t=solve(U,[x//2 for x in b],1<<s)
        offset=-quadratic(U,t)*(m>>s)
        b=[0]*len(b)
    d=Counter()
    h=s
    while h>=4:
        h-=2
    scale=F(1,1<<((h+(s-h)//2)*len(b)))
    for x in product(range(1<<h),repeat=len(b)):
        r=(quadratic(U,x)+dot(b,x))*(m>>h)+offset
        rootadd(d,r,scale,m)
    return d


def twosig(A,b,c,e):
    Bs=two_blocks(A,b,e)
    out=[]
    for j in range(1,e+1):
        m=1<<j
        P=Counter()
        rootadd(P,c,F(1),m)
        for v,U,w in Bs:
            Q=block_phase(U,w,v,j)
            R=Counter()
            for x,a in P.items():
                for y,z in Q.items():
                    rootadd(R,x+y,a*z,m)
            P=R
        out.append(dict(P))
    return out


def hist(A,b,c,m):
    P=[0]*m
    for x in product(range(m),repeat=len(b)):
        y=(quadratic(A,x)+dot(b,x)+c)%m
        P[y]+=1
    return P


def norm_h(P):
    z=sum(P)
    return tuple(F(t,z) for t in P)


def two_compare_exact(A,b,c,e):
    P=hist(A,b,c,1<<e)
    V=twosig(A,b,c,e)
    for j,value in enumerate(V,1):
        D=Counter()
        for k,u in enumerate(P):
            rootadd(D,k,F(u,sum(P)),1<<j)
        assert value==dict(D)


def random_form(n,m,r):
    A=[r.choices(range(m),k=n) for i in range(n)]
    for i in range(n):
        for j in range(i):
            A[i][j]=A[j][i]
    return A,r.choices(range(m),k=n),r.randrange(m)


def odd_replay():
    rng=Random(81794)
    tests=equal=queries=0
    for m in (3,5,9,15,21,25,45,63):
        n=2
        group=[random_form(n,m,rng) for _ in range(38)]
        for a in range(m):
            group.append(([[a,0],[0,0]],[0,0],0))
        for h,form in enumerate(group):
            A,b,c=form
            W=identity(n)
            W[0][1]=rng.randrange(m)
            U,v=transform(A,b,W,m)
            P=norm_h(hist(*form,m))
            expected=next(d for d in range(1,m+1) if m%d==0 and all(P[i]==P[(i+d)%m] for i in range(m)))
            assert normal_odd(*form,m)[0]==expected
            for cmp in ((U,v,c),rng.choice(group), (A,b,(c+1)%m)):
                Q=norm_h(hist(*cmp,m))
                answer=odd_compare(form,cmp,m)
                assert answer==(P==Q)
                equal+=answer
                tests+=1
                p,d,a=normal_odd(*form,m)
                q,t,b2=normal_odd(*cmp,m)
                if p==q and p>1:
                    qq=grouped_queries(a,b2,p)
                    if qq is not None:
                        assert len(qq)<=n
                        queries+=len(qq)
    # Different primes have visibly different break points.
    m=3**3*5**2*7
    a=[1,3,45,675,m]; b=[2,3,45*2,675*2,m]
    out=grouped_queries(a,b,m)
    assert out is not None and len(out)<=len(a) and any(k!=m for k,u in out)
    return tests,equal,queries


def even_replay():
    rng=Random(6112)
    tests=0
    # Random and many singular forms, including primitive binary blocks.
    for e in range(1,8):
        m=1<<e
        for i in range(36):
            n=2 if e>=5 else 2+i%2
            A,b,c=random_form(n,m,rng)
            if i%4==0:
                A=[[x//2*2 for x in row] for row in A]
            if i%5==0:
                A[0][0]=A[1][1]=0
            two_compare_exact(A,b,c,e)
            tests+=1
    A=[[2,0,0],[0,1,0],[0,0,0]]
    B=[[2,0,0],[0,1,0],[0,0,1]]
    assert twosig(A,[0]*3,0,2)==twosig(B,[0]*3,0,2)==[{},{}]
    # Very large numerical modulus; a uniform linear coordinate kills all
    # nontrivial coefficients without enumerating that modulus.
    e=512
    assert twosig([[0,0],[0,3]],[1,2],7,e)==[{}]*e
    return tests,e


def mixed_replay():
    rng=Random(47677)
    count=0
    for N in (6,10,12,15,20,24,45):
        M=2*N
        e=v2(M,M.bit_length())
        odd=M>>e
        def integral_hist(U,b,c):
            H=[0]*N
            for x in product(range(N),repeat=len(b)):
                H[(quadratic(U,x)+dot(b,x)+c)%N]+=1
            return H
        def doubled(U,b,c):
            return [[U[i][j]+U[j][i] for j in range(len(b))] for i in range(len(b))],[2*x for x in b],2*c
        for it in range(24):
            G=rng.randrange(N),rng.randrange(N),rng.randrange(N),rng.randrange(N),rng.randrange(N),rng.randrange(N)
            U=[[G[0],G[1]],[0,G[2]]]
            B=[G[3],G[4]]; c=G[5]
            if it%2:
                t=[rng.randrange(N),rng.randrange(N)]
                C=[B[i]+sum((U[i][j]+U[j][i])*t[j] for j in range(2)) for i in range(2)]
                V=U
                d=c+quadratic(U,t)+dot(B,t)
            else:
                V,C,d=random_form(2,N,rng)
            X=doubled(U,B,c); Y=doubled(V,C,d)
            assert (odd_compare(X,Y,odd) and twosig(*X,e)==twosig(*Y,e)) == (integral_hist(U,B,c)==integral_hist(V,C,d))
            count+=1
    return count


if __name__=="__main__":
    print("PASS exact full odd laws / equal / batch tests:",*odd_replay())
    print("PASS exact two-part conductor checks / large exponent:",*even_replay())
    print("PASS mixed-modulus doubled polynomial laws:",mixed_replay())
