#!/usr/bin/env python3
"""Exact checks of abstract dyadic residue geometry and public rank identities."""
from fractions import Fraction
from itertools import combinations, product
from math import prod
import warnings
from sympy import Matrix, Poly, Symbol, factor_list
from sympy.matrices.normalforms import hermite_normal_form
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)


def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b))%p


def rank(a,p):
    if not a:
        return 0
    a=[list(x) for x in a]
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]%p),None)
        if i is None:
            continue
        a[r],a[i]=a[i],a[r]
        a[r]=[(x*pow(a[r][j],-1,p))%p for x in a[r]]
        for i in range(r+1,len(a)):
            w=a[i][j]
            a[i]=[(x-w*y)%p for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):
            break
    return r


def coset_geometry():
    t=Symbol("T")
    fields=chars=blocks=lines=0
    for n,p in product((2,4,8,16),(3,5,7,17)):
        _,fac=factor_list(Poly(t**n+1,t,modulus=p))
        for g,multiplicity in fac:
            f=g.degree()
            if p**f>1600:
                continue
            fields+=1
            assert multiplicity==1
            coeff=[int(g.nth(i)) for i in range(f)]
            one=(1,)+(0,)*(f-1)
            x=one
            powers=[]
            for j in range(2*n):
                powers.append(x)
                x=tuple((z-x[-1]*c)%p for z,c in zip((0,)+x[:-1],coeff))
            assert x==one and len(set(powers))==2*n
            assert tuple(-a%p for a in one)==powers[n]
            assert p**f%(2*n)==1
            v=powers[:n]
            assert len(set(v+ [tuple(-x%p for x in a) for a in v]))==2*n
            for j in range(n-f+1):
                assert rank(v[j:j+f],p)==f
                blocks+=1

            def squared_energy(a):
                vv=[dot(a,b,p) for b in v]
                return sum(min(u,p-u)**2 for u in vv)

            # All nonzero directions; explicitly compute their one-dimensional
            # subgroup means, without presuming the claimed division by p.
            for a in product(range(p),repeat=f):
                if not any(a):
                    continue
                chars+=1
                nonzero=sum(bool(dot(a,b,p)) for b in v)
                assert nonzero>=n//f
                acc=sum(squared_energy(tuple(h*x%p for x in a)) for h in range(p))
                assert Fraction(acc,p**3)==nonzero*Fraction(p*p-1,12*p*p)
                assert Fraction(acc,p**3)>Fraction(n,100*f)
                lines+=1

    return fields,chars,blocks,lines


def cofactors(col,p,s):
    # col is the s by s-1 anchor block.
    if s==1:
        return (1,)
    return tuple(((-1)**j*int(Matrix(col[:j]+col[j+1:]).det()))%p
                 for j in range(s))


def all_anchors():
    total=bad=checked=0
    for p,r,m in ((3,1,2),(3,2,3),(2,2,3),(2,3,4)):
        for a in product(range(p),repeat=r*m):
            A=[list(a[i*m:(i+1)*m]) for i in range(r)]
            total+=1
            if rank(A,p)==r:
                continue
            bad+=1
            cols=list(zip(*A))
            kernel=[u for u in product(range(p),repeat=r)
                    if any(u) and all(dot(u,v,p)==0 for v in cols)]
            u=min(kernel,key=lambda x:sum(bool(i) for i in x))
            S=[j for j,w in enumerate(u) if w]
            s=len(S)
            B=[A[j] for j in S]
            assert rank(B,p)==s-1
            for J in combinations(range(m),s-1):
                C=[[row[j] for j in J] for row in B]
                if rank(C,p)!=s-1:
                    continue
                f=cofactors(C,p,s)
                assert all(f)
                assert all(dot(f,v,p)==0 for v in zip(*B))
                test=set(range(m))-set(J)
                assert len(test)>=m-r+1
                checked+=1
    return total,bad,checked


def binary_probability():
    count=0
    for r,m in ((1,2),(2,3),(3,4)):
        good=0
        for z in product((0,1),repeat=r*m):
            good+=rank([z[i*m:(i+1)*m] for i in range(r)],2)==r
            count+=1
        product_formula=prod(1-Fraction(2**j,2**m) for j in range(r))
        assert Fraction(good,2**(r*m))==product_formula
    return count


def public_hnf():
    n=4
    def mm(x,j):
        y=[0]*n
        for i,a in enumerate(x):
            v=i+j
            y[v%n]+=a*(1 if v<n else -1)
        return y
    rows=(((1,0,0,0),(5,3,0,-1),1),
          ((2,0,0,0),(1,-1,0,0),2),
          ((2,0,0,0),(3,0,0,0),1),
          ((3,0,0,0),(3,0,0,0),81))
    for a,b,index in rows:
        M=Matrix.hstack(*(Matrix(mm(x,j)) for x in (a,b) for j in range(n)))
        H=hermite_normal_form(M)
        assert H.shape==(n,n) and H.det()==index
    return len(rows)


if __name__=="__main__":
    print("declared residue fields/nonzero characters/basis blocks/subgroup means:",*coset_geometry())
    print("residue matrices/bad matrices/cofactor anchors:",*all_anchors())
    print("binary rank matrices/public HNF fixtures:",binary_probability(),public_hnf())
    print("PASS")
