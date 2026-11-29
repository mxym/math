#!/usr/bin/env python3
"""Exact signed-Bell verification of the three-colouring syndrome gadget."""
from itertools import combinations, product
from fractions import Fraction
from verify_factor_redundant_magic_checks import comm, mul, single
from verify_factor_product_magic_width import rr

C=(0,1,2)
W=(1,2,1,0)   # bit a (XX) is the least significant; bit b (ZZ) is next.
g=(2,0,1,3)
gg=tuple(g[g[u]] for u in range(4))


def parity(a):
    return a.bit_count()%2


def compile_rows(n,E):
    M=n+len(E)
    R=[]
    for t in range(M):
        j=6*t
        for u,f in enumerate((g,gg),1):
            for k in (0,1):
                m=1<<(j+2*u+k)
                for i in (0,1):
                    m|=(((f[1<<i]^f[0])>>k)&1)<<(j+i)
                R.append((m,(f[0]>>k)&1))
    for j,(s,t) in enumerate(E):
        for k in (0,1):
            m=sum(1<<(6*a+k) for a in (s,t,n+j))
            R.append((m,1))
    assert rr([q for q,b in R])==len(R)==4*M+2*len(E)
    return R


def word(R):
    L=[]
    for a,b in R:
        x,z=0,0
        for k in range(a.bit_length()):
            if not a>>k&1: continue
            p=3<<(2*(k//2))
            if k%2: z|=p
            else: x|=p
        P=x,z,2*b
        assert (x|z).bit_count()<=6 and not any(comm(P,Q) for Q in L)
        L.append(P)
    return L


def fourier(n,L):
    H=[(0,0,0)]
    for p in L: H += [mul(p,h) for h in H]
    N=[single(n,p,0,0) for p in H]
    assert not any(b for a,b in N)
    return Fraction(sum(a for a,b in N),1<<((n+1)//2+len(L)))


def test_graph(n,E,check_fourier=False):
    M=n+len(E)
    R=compile_rows(n,E)
    L=word(R)
    if M<=10:
        legal=[]
        for c in product(C,repeat=M):
            a=sum((z|g[z]<<2|gg[z]<<4)<<(6*j) for j,z in enumerate(c))
            if all(parity(a&r)==b for r,b in R):
                val=1
                for z in c: val*=W[z]*W[g[z]]*W[gg[z]]
                assert val==2**M
                legal.append(c)
        eq=[z[:n] for z in legal]
        assert len(set(eq))==len(eq)
        calc=sum(all(z[i]!=z[j] for i,j in E) for z in product(C,repeat=n))
        assert len(eq)==calc
    else:
        raise AssertionError("finite replay size")
    if check_fourier:
        assert fourier(6*M,L)==Fraction(calc,32**M)
    return calc


def main():
    bell=[fourier(2,[(3,0,2*(s&1)),(0,3,2*(s>>1))]) for s in range(4)]
    assert bell==[Fraction(a,4) for a in W]
    n1=0
    for n in range(1,5):
        E=list(combinations(range(n),2))
        for z in range(1<<len(E)):
            F=[q for i,q in enumerate(E) if z>>i&1]
            test_graph(n,F,n+len(F)<=3)
            n1+=1
    assert test_graph(4,list(combinations(range(4),2)))==0
    assert test_graph(4,[(0,1),(1,2),(2,3),(3,0)])==18
    print(f"PASS exact signed Bell distribution and all {n1} labelled graph gadgets through four vertices")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
