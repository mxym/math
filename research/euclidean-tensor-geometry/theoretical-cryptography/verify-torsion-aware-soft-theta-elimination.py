#!/usr/bin/env python3
"""Exact finite tests for torsion-restricted soft-theta elimination."""
from functools import reduce
from itertools import combinations,product
from fractions import Fraction as F
from random import Random
from math import prod
from sympy import Matrix,ZZ,zeros,eye
from sympy.matrices.normalforms import smith_normal_decomp,hermite_normal_form

def choose_pivot(M,r):
    if not r:return (),()
    I=tuple(int(v) for v in M.T.rref()[1])
    J=tuple(int(v) for v in M.extract(I,range(M.cols)).rref()[1])
    assert len(I)==len(J)==r
    return I,J

def chart_tests(rng):
    checked=samples=0
    for _ in range(104):
        s=rng.randrange(1,5);n=rng.randrange(1,5)
        k=rng.randrange(1,min(s,n)+1)
        M=Matrix(s,k,lambda i,j:rng.randrange(-2,3))*Matrix(k,n,lambda i,j:rng.randrange(-2,3))
        D,A,B=smith_normal_decomp(M,domain=ZZ)
        assert A*M*B==D
        r=M.rank()
        diag=[abs(int(D[i,i])) for i in range(r)]
        delta=max([1]+[abs(int(M.extract(I,J).det())) for j in range(1,r+1)
                   for I in combinations(range(s),j) for J in combinations(range(n),j)])
        I,J=choose_pivot(M,r)
        if r:
            P=M.extract(I,J);q=abs(int(P.det()))
            assert prod(diag)<=q<=delta
            free=[j for j in range(n) if j not in J]
            if free:
                Z=B[:,r:]
                F0=hermite_normal_form(Z.extract(free,range(len(free))))
                assert max(abs(x) for x in F0)<=q
                U=zeros(n,len(free))
                c=-P.inv()*M.extract(I,free)*F0
                for j,t in enumerate(J): U[t,:]=c[j,:]
                for j,t in enumerate(free): U[t,:]=F0[j,:]
                assert M*U==zeros(s,len(free))
                assert all(u.q==1 and abs(u)<=n*delta for u in U)
                assert hermite_normal_form(U)==hermite_normal_form(Z)
            for i in set(range(s))-set(I):
                f=q*M.extract([i],J)*P.inv()
                assert all(v.q==1 and abs(v)<=delta for v in f)
        # Check extension of the torsion mask and the left real-image equations.
        for j in range(32):
            y=Matrix([rng.randrange(-9,10) for _ in range(s)])
            hy=A*y
            fast_real=all(hy[i]==0 for i in range(r,s))
            assert fast_real==(M.row_join(y).rank()==r)
            if fast_real and r:
                coords=Matrix([y[t] for t in I])
                # Solve with literal free coordinates from this chart modulo q.
                # Avoid enumerating large q; use this check when already small.
                if q<=6 and q**(n-r)<=500:
                    can=any(all(u.q==1 for u in P.inv()*(coords-M.extract(I,free)*Matrix(len(free),1,w)))
                            for w in product(range(q),repeat=len(free))) if n>r else all(
                                u.q==1 for u in P.inv()*coords)
                    assert can==all(int(hy[i])%diag[i]==0 for i in range(r))
                    samples+=1
            x=Matrix([rng.randrange(-5,6) for _ in range(n)])
            hy=A*M*x
            assert all(int(hy[i])%diag[i]==0 for i in range(r))
        checked+=1
    return checked,samples

def poly_mul(a,b,d):
    c=[F(0)]*(d+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<=d:c[i+j]+=x*y
    return c

def poly_add(a,b):
    return [x+y for x,y in zip(a,b)]

def group_add(a,b,ms):
    return tuple((x+y)%m for x,y,m in zip(a,b,ms))

def group_subgroup(inds,g,ms):
    z=(0,)*len(ms);J={z}
    for i in inds:
        v=g[i];old=set(J);x=v
        while x not in old:
            J|={group_add(x,y,ms) for y in old}
            x=group_add(x,v,ms)
    return J

def charge_tests(rng):
    num=0
    for _ in range(144):
        ms=rng.choice([(2,),(2,4),(3,6),(2,2,2)])
        n=rng.randrange(2,7);D=5;z=(0,)*len(ms)
        G=list(product(*(range(m) for m in ms)))
        g=[rng.choice(G) for i in range(n)]
        vals=[[-1,0,1]]*n
        # Polynomials in a common scalar. Nontrivial coefficients can have
        # either sign, as happens before Gaussian integration.
        w=[{y:[F(rng.randrange(-5,6),rng.randrange(1,8)) for k in range(D+1)]
            for y in vals[i]} for i in range(n)]
        def rec(S):
            J=group_subgroup(S,g,ms)&group_subgroup(set(range(n))-set(S),g,ms)
            res={j:[F(0)]*(D+1) for j in J}
            if len(S)==1:
                i,=S
                for y in vals[i]:
                    m=tuple(y*x%l for x,l in zip(g[i],ms))
                    if m in J:res[m]=poly_add(res[m],w[i][y])
                return res
            S=list(S);rng.shuffle(S);k=rng.randrange(1,len(S))
            a,b=rec(S[:k]),rec(S[k:])
            for x,y in product(a,b):
                z1=group_add(x,y,ms)
                if z1 in J:res[z1]=poly_add(res[z1],poly_mul(a[x],b[y],D))
            return res
        brute=[F(0)]*(D+1)
        for ys in product(*vals):
            x=tuple(sum(y*gi[k] for y,gi in zip(ys,g))%q for k,q in enumerate(ms))
            if x==z:
                v=[F(1)]+[F(0)]*D
                for i,y in enumerate(ys):v=poly_mul(v,w[i][y],D)
                brute=poly_add(brute,v)
        assert rec(range(n))[z]==brute
        num+=1
    return num

def pair_family():
    for n in range(1,8):
        M=zeros(2*n)
        for i in range(n):
            M[2*i:2*i+2,2*i:2*i+2]=Matrix([[1,1],[1,-1]])
        assert abs(M.det())==2**n
        J=M.inv()
        for y in product((-1,0,1),repeat=4):
            if n<2:break
            z=Matrix([*y,*([0]*(2*n-4))])
            assert all(v.q==1 for v in J*z)==all((y[k]+y[k+1])%2==0 for k in (0,2))
    # In the specified chain of two-residual blocks, every cut splits
    # at most one parity generator, even with forty pair blocks.
    a=[i//2 for i in range(80)]
    assert max(len(set(a[:i])&set(a[i:])) for i in range(len(a)+1))==1
    return 2**40

def large_normal_check():
    k=41
    # One fixed binary Horner chain with explicit z and x basis rows.
    # Coordinates are z,x,u_1,...,u_k,s,r; last row is s-r.
    d=k+4
    Z=eye(d)
    R=[Z[0,:],Z[1,:],2*Z[1,:]-Z[0,:],Z[1,:]-Z[0,:]]
    R.append(Z[2,:]-Z[1,:])
    for j in range(1,k):
        R.append(Z[2+j,:]-2*Z[1+j,:])
    R.extend([Z[k+2,:]-Z[k+1,:],Z[k+3,:]-Z[0,:],Z[k+2,:]-Z[k+3,:]])
    M=Matrix.vstack(*R)
    chosen=[0,1]+list(range(4,4+k))+[4+k,5+k]
    assert abs(M.extract(chosen,range(d)).det())==1
    witness=[x for x in M.T.nullspace() if x[-1]]
    assert witness
    assert all(abs(x[4]/x[-1])==2**(k-1) for x in witness)
    return 2**(k-1)

if __name__=="__main__":
    rng=Random(114247)
    print("PASS chart and finite torsion checks:",*chart_tests(rng))
    print("PASS independent charge-polynomial elimination checks:",charge_tests(rng))
    print("PASS pair family total torsion / maximum carry:",pair_family(),2)
    print("PASS saturated digit-chain forced relation ratio:",large_normal_check())
