#!/usr/bin/env python3
"""Independent small finite-free norms, formal products and Kummer quotients."""
from itertools import combinations, product
from math import gcd, lcm
from random import Random


def det(M, p):
    M = [row[:] for row in M]
    z = 1
    for j in range(len(M)):
        i = next((i for i in range(j,len(M)) if M[i][j] % p), None)
        if i is None:
            return 0
        if i != j:
            M[i], M[j] = M[j], M[i]
            z = -z
        w = M[j][j] % p
        z = z*w % p
        z0 = pow(w,-1,p)
        for i in range(j+1,len(M)):
            a = M[i][j]*z0 % p
            if a:
                M[i][j:] = [(u-a*v)%p for u,v in zip(M[i][j:],M[j][j:])]
    return z % p


def norm_poly_at(F, c, U, V, p):
    basis = list(product(range(c),repeat=2))
    ix = {x:i for i,x in enumerate(basis)}
    M = [[0]*len(basis) for x in basis]
    for j,(a,b) in enumerate(basis):
        for (x,y),v in F.items():
            t,r = divmod(a+x,c)
            u,s = divmod(b+y,c)
            i = ix[r,s]
            M[i][j] = (M[i][j]+v*pow(U,t,p)*pow(V,u,p))%p
    return det(M,p)


def evaluate(F,x,y,p):
    return sum(a*pow(x,u,p)*pow(y,v,p) for (u,v),a in F.items())%p


def norm_controls():
    rng = Random(9724)
    norms = nilpotent = pull_controls = 0
    for p,c in ((13,2),(13,3),(13,4),(19,3),(19,6)):
        mu = [i for i in range(1,p) if pow(i,c,p)==1]
        assert len(mu)==c
        polys = [{(0,0):1,(1,0):1,(0,1):1},{(0,0):1,(1,1):3,(3,0):2}]
        polys += [{(a,b):rng.randrange(p) for a,b in product(range(3),repeat=2)}]
        for P,(u,v) in product(polys,product((0,1,2,4),repeat=2)):
            U,V = pow(u,c,p),pow(v,c,p)
            expected = 1
            for a,b in product(mu,repeat=2):
                expected = expected*evaluate(P,a*u%p,b*v%p,p)%p
            assert norm_poly_at(P,c,U,V,p)==expected
            norms += 1
            nilpotent += not (u and v)
            pull = {(a*c,b*c):z for (a,b),z in P.items()}
            assert norm_poly_at(pull,c,U,V,p)==pow(evaluate(P,U,V,p),c*c,p)
            pull_controls += 1
    return norms,nilpotent,pull_controls


S = 42
ONE = [1]+[0]*(S-1)


def embed(A):
    return A+[0]*(S-len(A))


def mul(A,B,p):
    C = [0]*S
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B[:S-i]):
                if b:
                    C[i+j] += a*b
    return [a%p for a in C]


def inv(A,p):
    assert A[0]==1
    B = [1]+[0]*(S-1)
    for k in range(1,S):
        B[k] = -sum(A[j]*B[k-j] for j in range(1,k+1))%p
    return B


def power(A,n,p):
    if n<0:
        return power(inv(A,p),-n,p)
    U = ONE
    B = A
    while n:
        if n&1:
            U = mul(U,B,p)
        n >>= 1
        if n:
            B = mul(B,B,p)
    return U


def dilation(A,b):
    return [A[k//b] if k%b==0 else 0 for k in range(S)]


def series_product(A,b,w,p):
    Z = ONE
    j,t = 1,1
    while j<S:
        Z = mul(Z,power(dilation(A,j),t,p),p)
        j *= b
        t *= w
    return Z


def group_signature(u,n,D):
    N = lcm(*n)
    return tuple(sum((N//ni)*uj*v[h] for uj,ni,v in zip(u,n,D))%N for h in (0,1))


def pure_controls():
    group_panels = res_checks = formal_panels = 0
    for p,radix,weights,D in (
        (2,2,(2,5),((1,0),(1,0))),
        (2,4,(1,2),((2,3),(1,-1))),
        (2,2,(1,2,4),((2,0),(3,-3),(1,1))),
        (3,3,(1,2,3),((1,2),(2,3),(4,0))),
        (3,9,(1,2),((-2,3),(3,-2))),
        (5,5,(1,2),((2,2),(2,1))),
        (7,7,(1,2),((1,1),(1,-2)))):
        n = [radix*w-1 for w in weights]
        N = lcm(*n)
        columns = [(N//ni*v[0],N//ni*v[1]) for ni,v in zip(n,D)]+[(N,0),(0,N)]
        d = gcd(*(a*d-b*c for (a,b),(c,d) in combinations(columns,2)))
        seen = set()
        counts = 0
        for u in product(*(range(i) for i in n)):
            seen.add(group_signature(u,n,D))
            counts += 1
        assert N*N//abs(d)==len(seen)
        group_panels += 1
        res_checks += counts
        F = embed([1,1])
        G = embed([1,2]) if p==3 else embed([1,1,1])
        A = [mul(power(F,a,p),power(G,b,p),p) for a,b in D]
        Ys = [series_product(Ai,radix,w,p) for Ai,w in zip(A,weights)]
        for Z,C,ni in zip(Ys,A,n):
            assert mul(power(Z,ni,p),C,p)==ONE
            formal_panels += 1
        rgen = [tuple(int(i==j)*n[j] for i in range(len(n))) for j in range(len(n))]
        if p==radix==2 and weights==(2,5):
            rgen += [(-1,3)]
        for u in rgen+list(product((-2,-1,0,1),repeat=len(n))):
            sig = group_signature(u,n,D)
            P = ONE
            for Zi,v in zip(Ys,u):
                P = mul(P,power(Zi,v,p),p)
            if sig==(0,0):
                a,b = [-sum((N//ni)*uj*v[h] for uj,ni,v in zip(u,n,D))//N for h in (0,1)]
                expected = mul(power(F,a,p),power(G,b,p),p)
                assert P==expected
                formal_panels += 1
    return group_panels,res_checks,formal_panels


def mixed_controls():
    count = rewritten = 0
    for p,b,tau in product((2,3,5),(3,6,10),(1,2,3,6)):
        if b in (3,5) and b==p:
            continue
        L = embed([1,1,2,1])
        U = mul(embed([1,1]),inv(embed([1,0,1]),p),p)
        L2 = mul(mul(L,L,p),mul(U,power(dilation(U,b),-tau,p),p),p)
        T = series_product(L,b,tau,p)
        T2 = series_product(L2,b,tau,p)
        assert T2 == mul(mul(T,T,p),U,p)
        assert T2 == mul(L2,power(dilation(T2,b),tau,p),p)
        wp,radix = tau,b
        while wp%p==0:
            wp //= p
            radix *= p
        if wp != tau:
            assert series_product(L,radix,wp,p)==T
            rewritten += 1
        count += 1
    return count,rewritten


if __name__ == "__main__":
    print("Bivariate finite-free norm / degenerate fibres / pull-push controls:", *norm_controls())
    print("Pure Kummer quotient panels / residue tuples / formal equalities:", *pure_controls())
    print("Nonpure formal witness panels / absorbed weight Frobenius:", *mixed_controls())
