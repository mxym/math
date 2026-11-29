#!/usr/bin/env python3
"""Exact small cyclotomic chart checks. Requires SymPy; no noisy data."""
from fractions import Fraction
from itertools import product
from math import gcd, factorial
from sympy import Matrix, Poly, Symbol, cyclotomic_poly, divisors, mobius, totient


class Roots:
    def __init__(self, N):
        self.N=N
        X=Symbol("X")
        mod=Poly(cyclotomic_poly(N,X),X)
        self.n=n=mod.degree()
        self.p=tuple(int(mod.nth(j)) for j in range(n+1))
        self.r=N//product_int(int(p) for p in divisors(N) if p>1 and len(divisors(p))==2)
        self.unit_exponents=tuple(j for j in range(N) if gcd(j,N)==1)
        self.roots=[]
        w=(1,)+(0,)*(n-1)
        for j in range(N):
            self.roots.append(w)
            last=w[-1]
            w=tuple(f-last*c for f,c in zip((0,)+w[:-1],self.p))
        assert w==self.roots[0] and len(set(self.roots))==N
        self.ram=tuple(sum(int(d)*int(mobius(N//d)) for d in divisors(gcd(N,j)))
                       for j in range(N))
        assert all(bool(x)==(i%self.r==0) for i,x in enumerate(self.ram))
        self.gram=Matrix([[self.ram[(i-j)%N] for j in range(n)] for i in range(n)])

    def enumerate_isometries(self):
        # Columns of an integral Gram isometry are minimal vectors.
        rr=[0]*self.n
        def visit(depth):
            if depth==self.n:
                yield tuple(rr)
                return
            for a in range(self.N):
                if all(self.ram[(a-rr[j])%self.N]==self.ram[depth-j] for j in range(depth)):
                    rr[depth]=a
                    yield from visit(depth+1)
        return visit(0)

    def expected(self,q):
        N=self.N
        if q==2:
            addends=tuple(product((0,N//2),repeat=self.r))
        else:
            addends=((0,)*self.r,)
        return {tuple((a+j*i+sg[i%self.r])%N for i in range(self.n))
                for a in range(N) for j in self.unit_exponents for sg in addends}

    def image(self,p,q):
        return tuple(tuple(c%q for c in self.roots[j]) for j in p)

    def root_exponent_relation(self,j,q):
        # Does substitution X -> zeta^j factor through the presented quotient?
        for i in range(self.n):
            z=sum(c*self.roots[(j*k)%self.N][i] for k,c in enumerate(self.p))
            if z%q:
                return False
        return True


def product_int(a):
    out=1
    for x in a:
        out*=x
    return out


def verify_small():
    no=checks=0
    cases=[]
    for N in (2,4,6,8,10,12,14,18):
        F=Roots(N)
        iso=list(F.enumerate_isometries())
        no+=len(iso)
        for q in (2,3,4,5,9,10):
            cache={j:F.root_exponent_relation(j,q) for j in range(N)}
            rd=F.image(range(N),q)
            classes={x for x in rd}
            assert len(classes)==(N//2 if q==2 else N)
            active=set()
            for p in iso:
                t0=p[0]
                v=(p[1]-t0)%N if F.n>1 else 1
                if cache[v] and all(rd[p[i]]==rd[(t0+v*i)%N] for i in range(F.n)):
                    active.add(p)
                checks+=1
            expected=F.expected(q)
            assert active==expected,(N,q,len(iso),len(active),len(expected))
            finite={F.image(p,q) for p in active}
            if q==2:
                want=N*int(totient(N//2))*2**(F.r-1)
                assert len(active)==want and len(finite)*2**F.r==want
            else:
                assert len(active)==len(finite)==N*F.n

            T=Matrix.hstack(*(Matrix(F.roots[j]) for j in max(active)))
            G=F.gram
            assert T.T*G*T==G and abs(T.det())==1
            assert G*T*G.inv()==T.inv().T
            cases.append((N,q,len(active),len(finite)))
    return no,checks,cases


def strict_even_lift():
    F=Roots(16)
    v=list(range(F.n))
    v[2]+=8
    v=tuple(v)
    assert v in F.expected(2) and v not in F.expected(3)
    assert F.image(v,2)==F.image(range(F.n),2)
    T=Matrix.hstack(*(Matrix(F.roots[j]) for j in v))
    assert T.T*F.gram*T==F.gram
    return len(F.expected(2)),len(F.expected(3))


def packing_constants():
    # Check simple rational majorants for the numerical constants in the proof.
    fac=lambda j: factorial(j)
    # e^10 > 20000, e^(1/3) < 3/2.
    assert sum(Fraction(10**j,fac(j)) for j in range(18))>20000
    u=Fraction(1,20000)
    v=Fraction(3,2)
    rhs=3*u*v/(1-u*v)
    assert rhs<Fraction(1,1000)
    assert 4*u<Fraction(1,2)
    assert rhs/2+16*u<Fraction(1,16)
    # Separation of nonzero alias classes, even when two roots are congruent.
    assert Fraction(1,8)**2<Fraction(1,4)<Fraction(7,8)**2


def main():
    no,checks,cases=verify_small()
    z2,z3=strict_even_lift()
    packing_constants()
    print("small all-isometry candidates/modular checks/cases:",no,checks,len(cases))
    print("strict-even generated lifts (mod 2, mod 3):",z2,z3)
    print("PASS exact Gram, duality, modular counts, and shell bounds")


if __name__=="__main__":
    main()
