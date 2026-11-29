#!/usr/bin/env python3
"""Exact toy checks for the toroidal binary forward-law factorization.

No observations or cryptographic parameters enter this program. The
Kac--Ward checks use integer arithmetic in Z[zeta_16].
"""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm, prod


def mul(x, y, n):
    z = 0
    while y:
        v = (y & -y).bit_length() - 1
        z ^= ((x << v) | (x >> (n-v))) & ((1 << n)-1)
        y ^= 1 << v
    return z


def val(f, n):
    if not f:
        return n
    k = 0
    while f.bit_count() % 2 == 0:
        f = divp(f)
        k += 1
    return k


def divp(f):
    g = 0
    while f > 1:
        j = f.bit_length()-2
        g ^= 1 << j
        f ^= 3 << j
    assert f == 0
    return g


def invpmod(f, bits):
    # Compute the quotient in the (1+X)-adic basis, then substitute back.
    def flip(a):
        b = 0
        while a:
            h = (a & -a).bit_length() - 1
            v = h
            while True:
                b ^= 1 << v
                if v == 0:
                    break
                v = (v-1) & h
            a ^= 1 << h
        return b
    f = flip(f)
    z = 1
    j = 1
    while j < bits:
        k = z
        r = 0
        while k:
            k0 = (k & -k).bit_length()-1
            r ^= f << k0
            k ^= 1 << k0
        if (r >> j) & 1:
            z |= 1 << j
        j += 1
    return flip(z)


def egcd(a,b):
    if not b:
        return a,1,0
    g,x,y = egcd(b,a%b)
    return g,y,x-(a//b)*y


def geom(n,a,b):
    # Connected quotient of the plane square grid plus one diagonal.
    assert gcd(gcd(n,a),b) == 1
    s = gcd(n,a)
    r = n//s
    h = 0 if r == 1 else (-b*pow(a//s,-1,r))%r
    gg,x,y = egcd(a,b)
    g,u,_ = egcd(gg,n)
    assert g == 1
    u,v = u*x,u*y
    assert (a*u+b*v)%n == 1%n
    out = []
    # Direction angles 0, pi/2, pi/4, in units pi/4.
    for i in range(n):
        for typ,(l,m,ang) in enumerate(((1,0,0),(0,1,2),(1,1,1))):
            j=(i+l*a+m*b)%n
            if i==j:
                continue
            ly=(i-j)*v+m
            assert ly%s==0
            t2=ly//s
            lx=(i-j)*u+l-t2*h
            assert lx%r==0
            out.append((typ,i,j,ang,lx//r,t2))
    return out


def zradd(dst, src, shift, scale):
    for i,v in enumerate(src):
        j = (i+shift)%16
        if v:
            dst[j%8] += scale*v*(1 if j<8 else -1)


def signed_even_kw(E, x):
    m=len(E)
    if m==0:
        return F(1)
    den=lcm(*(w.denominator for w in x))
    XX=[int(den*w) for w in x]
    dirs=[]
    for _,i,j,k,h,l in E:
        dirs.extend([(i,j,k,h,l),(j,i,(k+4)%8,-h,-l)])
    ans=F(0)
    for p,q in product(range(2),repeat=2):
        T=[[] for _ in dirs]
        for r,(_,j,k,h,l) in enumerate(dirs):
            for s,(i,_,kk,_,_) in enumerate(dirs):
                if j!=i or s==(r^1):
                    continue
                ang=(kk-k+4)%8-4
                assert ang!=-4
                T[r].append((s,ang,(-1)**((p*h+q*l)%2)*XX[r//2]))
        N=len(dirs)
        W=[[[int(i==j)]+[0]*7 for j in range(N)] for i in range(N)]
        tr=[0]
        coeff=[1]
        for j in range(1,m+1):
            V=[[[0]*8 for _ in range(N)] for _ in range(N)]
            for i in range(N):
                for k,shift,scale in T[i]:
                    for l in range(N):
                        zradd(V[i][l],W[k][l],shift,scale)
            W=V
            t=[sum(W[i][i][k] for i in range(N)) for k in range(8)]
            assert t[1:]==[0]*7
            tr.append(t[0])
            num=-sum(tr[k]*coeff[j-k] for k in range(1,j+1))
            v,rr=divmod(num,2*j)
            assert rr==0
            coeff.append(v)
        root=sum(F(v,den**j) for j,v in enumerate(coeff))
        ans+=(-root if p==q==0 else root)/2
    return ans


def term_set(n,E,D):
    # Checker may brute force a tiny graph to get an insertion chain.
    for Y in range(1 << len(E)):
        c=0
        for j,(_,a,b,*_) in enumerate(E):
            if (Y>>j)&1:
                c ^= (1<<a)^(1<<b)
        if c==D:
            return Y
    return None


def insertion_kw(n,E,D,uv):
    Y=term_set(n,E,D)
    if Y is None:
        return F(0)
    coeff=[]
    x=[]
    roots=0
    for j,(p,q) in enumerate(uv):
        a,b=(p+q)/2,(p-q)/2
        if (Y>>j)&1:
            a,b=b,a
        coeff.append((a,b))
        roots+=not a
    def calc(z):
        a=[u if u else z for u,_ in coeff]
        return prod(a)*signed_even_kw(E,[v/u for u,(_,v) in zip(a,coeff)])
    if not roots:
        return calc(F(1))
    return sum((-1)**(k-1)*comb(roots+1,k)*calc(F(k))
              for k in range(1,roots+2))


def insertion_spins(n,E,D,uv):
    ans=F(0)
    for m in range(1<<n):
        ans += (-1)**((m&D).bit_count()%2)*prod(
            vb[((m>>a)^(m>>b))&1] for (_,a,b,*_),vb in zip(E,uv))
    return ans/(1<<n)


def geometries():
    cases=((2,1,0),(2,1,1),(3,2,1),(4,1,0),(4,1,2),(4,1,1),
           (5,2,4),(6,2,3))
    checks=0
    for n,a,b in cases:
        E=geom(n,a,b)
        uv=[(F(2+i%3,3),F(4-i%4,5)) for i in range(len(E))]
        for D in (0,1,3,(1<<(n-1))|1):
            assert insertion_kw(n,E,D,uv)==insertion_spins(n,E,D,uv)
            checks+=1
    E=geom(3,1,0)
    uv=[(F(1),F(1)) if e[1]==0 else (F(2),F(1)) for e in E]
    for D in (0,3,5,6):
        assert insertion_kw(3,E,D,uv)==insertion_spins(3,E,D,uv)
        checks+=1
    return checks


def periods():
    c=0
    for n in (2,4,8):
        for k in range(n):
            dim=n-k
            L=1 << ((dim-1).bit_length())
            kk=L-dim
            g=sum(1<<j for j in range(0,n,L))
            p=1
            for _ in range(k):
                p = p ^ (p<<1)
            pp=1
            for _ in range(kk):
                pp = pp ^ (pp<<1)
            assert p==mul(g,pp,n)
            im0={mul(p,s,n) for s in range(1<<n)}
            im1={mul(g,mul(pp,s,L),n) for s in range(1<<L)}
            assert im0==im1 and len(im0)==1<<dim
            c+=1
    return c


def anchors():
    c=0
    for n in (2,4,8):
        for C in range(1,1<<n):
            k=val(C,n)
            for j,h in product(range(n),range(1,n)):
                B=mul(1<<j,1^(1<<h),n)
                A=mul(C,B,n)
                if not A:
                    continue
                v=val(A,n)
                b=val(B,n)
                assert v==k+b
                uu,bb=A,B
                for _ in range(v):
                    uu=divp(uu)
                for _ in range(b):
                    bb=divp(bb)
                U=mul(uu,invpmod(bb,n-v),n)
                P=1
                for _ in range(k):
                    P ^= P<<1
                C0=mul(P,U,n)
                # U can have irrelevant high polynomial coefficients in its
                # X-basis representative; its p-adic residue is what matters.
                assert mul(C0,B,n)==A
                assert val(C^C0,n)>=n-b
                for s in range(1,n):
                    B0=1^(1<<s)
                    if val(B0,n)>=b:
                        assert mul(C0,B0,n)==mul(C,B0,n)
                c+=1
    return c


def locality():
    count=0
    for n,g in ((4,2),(8,2),(8,4)):
        r=n//g
        for k in range(n):
            kk,bb=divmod(k,g)
            allowed0=[x for x in range(1<<r) if val(x,r)>=kk]
            def local_lift(x,i):
                return sum(((x>>j)&1)<<(j*g+i) for j in range(r))
            def expansion(z):
                b=0
                for j in range(n):
                    if (z>>j)&1:
                        v=j
                        while True:
                            b^=1<<v
                            if not v:
                                break
                            v=(v-1)&j
                return b
            def phase(z,mask):
                return (-1)**((mask & expansion(z)).bit_count()%2)
            def W(x,i):
                return F(1+(i+x)%7,1+((i+2*x)%5))
            brute=F(0)
            for z in range(1<<n):
                if val(z,n)<k:
                    continue
                brute+=prod(W(sum(((z>>(j*g+i))&1)<<j
                                  for j in range(r)),i) for i in range(g))
            brute/=1<<(n-k)
            split=F(0)
            for ss in range(1<<bb):
                s=ss<<(kk*g)
                split+=prod(sum(phase(local_lift(x,i),s)*W(x,i)
                                for x in allowed0)/len(allowed0)
                            for i in range(g))
            assert split==brute
            count+=1
    return count


if __name__=="__main__":
    print("PASS exact torus sector and source insertions:",geometries())
    print("PASS period quotients / anchor congruences:",periods(),anchors())
    print("PASS two-stage exact parity averaging:",locality())
