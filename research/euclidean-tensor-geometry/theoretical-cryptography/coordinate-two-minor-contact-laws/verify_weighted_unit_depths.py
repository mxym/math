"""Compare exact heterogeneous principal indices with independent finite tests."""
from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random


def vp(x,p):
    assert x
    x=Fraction(x)
    def nz(n):
        k=0
        while n%p==0:
            n//=p
            k+=1
        return k
    return nz(x.numerator)-nz(x.denominator)


def dv(A):
    n=len(A)
    return sum((-1)**sum(j>k for b,j in enumerate(s) for k in s[b+1:]) *
               pm(A[i][j] for i,j in enumerate(s))
               for s in permutations(range(n)))


def pm(xs):
    n=1
    for x in xs:
        n*=x
    return n


def ell(A,t,p):
    h=len(A[0])
    B=[list(map(Fraction,b)) for b in A]+[
        [Fraction(i==j) for i in range(h)] for j in range(h)]
    d=list(t)+[0]*h
    ans=0
    for _ in range(h):
        val,i,j=min((vp(b,p)-t0,i,j)
                    for i,(a,t0) in enumerate(zip(B,d))
                    for j,b in enumerate(a) if b)
        assert val<=0
        T=B.pop(i); d.pop(i)
        B=[[a[k]-a[j]*T[k]/T[j] for k in range(len(T)) if k!=j] for a in B]
        ans-=val
    return ans


def enum_ell(A,t,p):
    n=len(A[0])
    B=[*A,*[tuple(int(i==j) for j in range(n)) for i in range(n)]]
    B=list(map(tuple,B))
    d=[*t,*([0]*n)]
    return max(sum(d[i] for i in k)-vp(v,p)
               for k in combinations(range(len(B)),n)
               if (v:=dv([B[i] for i in k])))


def count_brute(A,t,p):
    n=len(A[0])
    m=p**max(t)
    G=[(a,p**v) for a,v in zip(A,t)]
    good=sum(all(sum(a0*x for a0,x in zip(a,X))%s==0 for a,s in G)
             for X in product(range(m),repeat=n))
    return m**n,good


def jump(A,t,p):
    return ell(A,t,p)-ell(A,[max(0,v-1) for v in t],p)


def t_at(d,k,p):
    t=0
    while k<d:
        k*=p
        t+=1
    return t


def breaks(d,p,cap=None):
    z={0}
    for n in d:
        k,level=1,0
        while k<n and (cap is None or level<cap):
            z.add((n-1)//k)
            k*=p
            level+=1
    return sorted(z)


def compressed(A,d,p,H):
    cap=(len(A)+1)*(H+1)
    z=breaks(d,p,cap)
    return sum((b-a)*jump(A,[min(cap,t_at(D,b,p)) for D in d],p)
               for a,b in zip(z,z[1:]))


def direct_witt(A,d,p):
    z=breaks(d,p)
    return sum((b-a-b//p+a//p)*ell(A,[t_at(D,b,p) for D in d],p)
               for a,b in zip(z,z[1:]))


def matrix_tests():
    rng=Random(122609)
    modular=weighted=capped=witt=0
    for p in (2,3,5):
        for i in range(90):
            m,h=rng.randrange(1,5),rng.randrange(1,4)
            A=[tuple(rng.randrange(-7,8) for _ in range(h)) for _ in range(m)]
            t=[rng.randrange(0,3 if p==5 else 4) for _ in range(m)]
            u,v=count_brute(A,t,p)
            assert u==p**ell(A,t,p)*v
            modular+=1
            H=max([0]+[vp(d,p) for k in range(1,min(m,h)+1)
                       for I in combinations(range(m),k)
                       for J in combinations(range(h),k)
                       if (d:=dv([[A[i][j] for j in J] for i in I]))])
            C=(m+1)*(H+1)
            for t in ([rng.randrange(0,80) for _ in range(m)],
                      [rng.randrange(0,10**80) for _ in range(m)],
                      [k*(C+10)+rng.randrange(0,H+4) for k in range(m)]):
                assert ell(A,t,p)==enum_ell(A,t,p)
                assert jump(A,t,p)==jump(A,[min(C,v) for v in t],p)
                weighted+=1; capped+=1
            for d in ([rng.randrange(1,44) for _ in range(m)],
                      [rng.randrange(10**12,10**16) for _ in range(m)]):
                assert compressed(A,d,p,H)==direct_witt(A,d,p)
                witt+=1
    return modular,weighted,capped,witt


def finite_equal_char():
    # Actual polynomial ring multiplication; no Witt coordinates.
    rng=Random(913)
    panels=checked=0
    for p,q,L in ((2,2,3),(2,2,4),(3,3,3),(2,4,3)):
        def f4(a,b):
            u=0
            while b:
                if b&1: u^=a
                a=(a<<1)^(7 if a&2 else 0)
                b//=2
            return u
        def mul(a,b):
            c=[0]*L
            for i,x in enumerate(a):
                for j,y in enumerate(b[:L-i]):
                    if q==4: c[i+j]^=f4(x,y)
                    else: c[i+j]=(c[i+j]+x*y)%p
            return tuple(c)
        units=[(1,*a) for a in product(range(q),repeat=L-1)]
        pref=(1,)+(0,)*(L-1)
        qlen=len(units)
        power={u:[pref,u,mul(u,u),mul(mul(u,u),u)] for u in units}
        for _ in range(36):
            m,h=rng.randrange(1,4),rng.randrange(1,3 if q==4 else 4)
            A=[[rng.randrange(0,4) for _ in range(h)] for _ in range(m)]
            d=[rng.randrange(1,L+1) for _ in range(m)]
            good=0
            for xs in product(units,repeat=h):
                ok=True
                for a,D in zip(A,d):
                    y=pref
                    for c,x in zip(a,xs): y=mul(y,power[x][c])
                    if any(y[1:D]): ok=False; break
                good+=ok
            checked+=qlen**h
            assert good*q**compressed(A,d,p,3*h)==qlen**h
            panels+=1
    return panels,checked


if __name__=="__main__":
    print("Modular brute / weighted minors / exact capped jumps / direct Witt comparisons:", *matrix_tests())
    print("Literal equal-characteristic ring panels / raw principal tuples:", *finite_equal_char())
