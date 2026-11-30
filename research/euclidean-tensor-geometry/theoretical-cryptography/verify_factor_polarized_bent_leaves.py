"""Exact polarized direct-sum leaf costs and gap-separated bent-overlap circuits."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from random import Random

from verify_factor_fixed_affine_guard_search import (
    affine, affine_forms, average, contraction, echelon, gauss, ix, odd, out,
    rank, space, spaces, subst,
)
from verify_factor_single_gauss_leaf_search import degree, find
from verify_factor_gauss_leaf_walsh_parity import fwht, int_anf, measure

def xor(Z):
    r=0
    for z in Z:r^=z
    return r

def mul(x,y):
    z=0
    while y:
        if y&1:z^=x
        y>>=1;x<<=1
        if x&8:x^=11
    return z

def power(x,k):
    z=1
    for _ in range(k):z=mul(x,z)
    return z

def tr(x):
    y=x^power(x,2)^power(x,4)
    assert y in (0,1)
    return y

def mc(x,e):
    return tr(mul(x&7,power(x>>3,e)))

def dot(a,b):
    return tr(mul(a&7,b&7)^mul(a>>3,b>>3))

def dual(y):
    return mc(((y&7)<<3)|(y>>3),5)

def sign(b):
    return 1-2*b

def anf(vals,n):
    return {i for i,z in enumerate(int_anf(vals,n)) if z&1}

def phase(n,F):
    return anf([F(x) for x in range(1<<n)],n)

def apply(B,s):
    return xor(B[i] for i in ix(s))

def bilinear_cost(a,b,rank_table):
    def beta(x,y):
        return xor(rank_table[i][j] for i in ix(x) for j in ix(y))
    return min(b-d+rank(beta(x,y) for x in B for y in B)
               for d in range(b+1) for B in spaces(b,d))

def table_from_blocks(B):
    dim=sum(len(M) for _,M in B);off=uo=0
    T=[[0]*dim for i in range(dim)]
    for a,M in B:
        for i in range(len(M)):
            for j in range(len(M)):
                T[off+i][off+j]=M[i][j]<<uo
        uo+=a;off+=len(M)
    return uo,T

def polynomial(a,rows):
    h=len(rows)
    return {1<<u|1<<(a+i)|1<<(a+j) for j in range(h) for i in range(j) for u in ix(rows[i][j])}

def algebra():
    rng=Random(395);hist=Counter()
    for k in range(45):
        B=[]
        for b in ([2,2] if k%3==0 else [3,2]):
            a=1
            M=[[0]*b for _ in range(b)]
            for i in range(b):
                for j in range(i):
                    M[i][j]=M[j][i]=rng.randrange(1<<a)
            B.append((a,M))
        a,T=table_from_blocks(B)
        h=len(T);n=a+h;P=polynomial(a,T)
        # An arbitrary quadratic perturbation can mix the two block inputs and multipliers.
        P^={1<<i|1<<j for i in range(n) for j in range(i) if rng.randrange(3)==0}
        K=sum(bilinear_cost(x,len(M),M) for x,M in B)
        assert K==bilinear_cost(a,h,T)
        assert find(P,n,K) is not None and (K==0 or find(P,n,K-1) is None)
        hist[K]+=1
    return dict(hist)

def physical():
    D=[[dot(a,b) for a in range(64)] for b in range(64)]
    a0=[sign(mc(a,3)) for a in range(64)]
    b0=[sign(dual(b)) for b in range(64)]
    coeffs=[sum(a0[a]*sign(D[b][a]) for a in range(64)) for b in range(64)]
    assert coeffs==[8*m for m in b0]
    assert all(power(power(v,3),5)==v and power(power(v,5),3)==v for v in range(8))
    for e in (3,5):
        for v in range(1,8):
            assert {w for w in range(8) if not (power(v^w,e)^power(v,e)^power(w,e))}=={0,v}
        P=phase(6,lambda x:mc(x,e))
        R={t for t in P if t.bit_count()==3}
        assert R and all(contraction(R,x) for x in range(1,64))
    checks=[]
    for eps in (0,1):
        def Fpath(t):
            x,y=t&63,t>>6
            pp,qq=y&7,y>>3
            return mc(x,3)^D[y][x]^dual(y)^(eps*tr(pp)*tr(qq))
        P=phase(12,Fpath)
        assert degree(P)==3
        A=F(1,2)**eps
        assert 8*average(P,12)==A
        assert sum(coeffs[y]*b0[y]*sign(eps*tr(y&7)*tr(y>>3)) for y in range(64))==512*A
        G=[1<<i for i in (4,5,7,8)]
        t,W=affine(tuple((g,0) for g in G),12)
        Q=subst(P,affine_forms(t,W,0,12))
        assert gauss(Q)==A/2 and degree(Q)<=2
        # The real experiment phase can be matched after aggregation by a very
        # different globally quadratic surrogate. This is an output equality,
        # not a pointwise approximation.
        Sh={3<<(2*j) for j in range(3+eps)}
        assert gauss(Sh)==A/8 and sum(out(P,t)!=out(Sh,t) for t in range(4096))>=512
        if not eps:
            assert find(P,12,3) is None and find(P,12,4,True) is not None
            assert measure([sign(Fpath(x)) for x in range(4096)],12)==(5,4)
        checks.append((eps,A,A*A,gauss(Q)))
    return checks

if __name__=="__main__":
    print("mixed-coordinate exact small direct-sum optima:",algebra(),flush=True)
    print("genuine bent-normalized amplitudes, probabilities, conditional biases:",physical(),flush=True)
    print("polarized direct-sum quadratic-leaf minima: exact PASS")
