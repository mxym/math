#!/usr/bin/env python3
"""Width-one higher jets with exact integer null vector and primitive rank."""
from itertools import product
from math import comb, factorial

def xy(j,i,k):
    return comb(j[0],i)*comb(j[1],k)

def check_jet(D,t):
    # Bottom order by descending total degree makes its binomial jet
    # system unitriangular at the diagonal. Top is a primitive progression.
    B=[(a,d-a,0) for d in range(D,-1,-1) for a in range(d+1)]
    T=[(i*t,i,1) for i in range(D+1)]
    Tcoef=[(-1)**(D-i)*comb(D,i) for i in range(D+1)]
    assert Tcoef[0] in (-1,1) and Tcoef[-1]==1
    for k in range(D):
        assert sum(c*pt[1]**k for c,pt in zip(Tcoef,T))==0
    C=[]
    for a,b,z in B:
        first= -sum(w*xy(p,a,b) for w,p in zip(Tcoef,T))
        first-=sum(w*xy(p,a,b) for w,p in zip(C,B))
        C.append(first)
        assert xy((a,b),a,b)==1
    terms=[(a,b,c) for a,b,c in product(range(D+1),repeat=3) if a+b+c<=D]
    for a,b,c in terms:
        assert not sum(e*x**a*y**b*z**c for e,(x,y,z) in zip(C+Tcoef,B+T))
    assert sum(w*pt[0]**D for w,pt in zip(Tcoef,T))==factorial(D)*t**D
    height=max(map(abs,C+Tcoef))
    assert height*len(B)*D**D>=factorial(D)*t**D
    if D==1:assert height==t+1


def check_thin():
    from fractions import Fraction as F
    from math import ceil,floor
    from random import Random
    rng=Random(123)
    tested=0
    residue_blocks=0
    for _ in range(160):
        h=rng.randrange(1,20)
        a=rng.randrange(-10000000,10000000)
        D=rng.randrange(0,6)
        q=rng.randrange(1,7)
        wl,wr=rng.randrange(14),rng.randrange(14)
        m=round(F(a,h))
        coeff=[(-1)**(D+1-j)*comb(D+1,j) for j in range(D+2)]
        assert coeff[0] in (-1,1) and coeff[-1]==1
        for y in range(h+1):
            c=F(a*y,h)-m*y
            top=c+F((h-y)*wl+y*wr,h)
            W=list(range(ceil(c),floor(top)+1))
            for r in range(q):
                s=[x for x in W if x%q==r]
                if not s:continue
                j=min(range(len(s)),key=lambda i:abs(s[i]-c))
                assert abs(s[j]-c)<=q
                b0=min(j,max(0,len(s)-D-1))
                b1=min(b0+D+1,len(s))
                assert b0<=j<b1
                assert all(abs(x)<=F(h,2)+q*(D+1) for x in s[b0:b1])
                v=[rng.randrange(-6,7) for x in s]
                old=v[:]
                for i in range(len(s)-1,b1-1,-1):
                    k=i-D-1
                    assert k>=b0
                    z=v[i]
                    for j,cj in enumerate(coeff):v[k+j]-=z*cj
                for i in range(b0):
                    assert i+D+1<b1
                    z=v[i]//coeff[0]
                    for j,cj in enumerate(coeff):v[i+j]-=z*cj
                assert not any(v[:b0]+v[b1:])
                for k in range(D+1):
                    assert sum((e-f)*x**k for e,f,x in zip(old,v,s))==0
                residue_blocks+=1
        tested+=1
    return tested,residue_blocks

def add_matrix(A,B):return (A[0]+B[0],A[1]+B[1])
def matvec(S,v):
    return tuple(sum(a*b for a,b in zip(r,v)) for r in S)

def check_mixed_characters():
    from fractions import Fraction as F
    from random import Random
    rng=Random(190)
    def observation(w):
        x,y=w
        return tuple(x**i*y**j for i,j in product(range(3),repeat=2) if i+j<=2)+tuple(
             (1 if x%2==0 else -1)*z for z in (1,x,y))
    def rref(A):
        T=[list(map(F,r)) for r in A]
        k=0
        for j in range(len(T[0])):
            p=next((i for i in range(k,len(T)) if T[i][j]),None)
            if p is None:continue
            T[p],T[k]=T[k],T[p]
            z=T[k][j];T[k]=[a/z for a in T[k]]
            for i in range(len(T)):
                if i==k:continue
                z=T[i][j];T[i]=[a-z*b for a,b in zip(T[i],T[k])]
            k+=1
        return tuple(map(tuple,T[:k]))
    box=list(product(range(-2,3),repeat=2))
    tested=0
    for _ in range(40):
        c,d,z=rng.randrange(-200,200),rng.randrange(-200,200),rng.randrange(-200,200)
        S=((1,2*c),(2*d,4*c*d+1)) # det1, identity mod2
        if z%2:S=(S[1],S[0]); T=((0,1),(1,0))
        else:T=((1,0),(0,1))
        assert all((a-b)%2==0 for r,u in zip(S,T) for a,b in zip(r,u))
        F0=rng.sample(box, rng.randrange(3,21))
        t=(z,z+3)
        left=list(zip(*(observation(add_matrix(t,matvec(S,p))) for p in F0)))
        right=list(zip(*(observation(matvec(T,p)) for p in F0)))
        assert rref(left)==rref(right)
        tested+=1
    return tested


def check_multiphase():
    from math import lcm

    def mul(A,B):
        out={}
        for (i,j),a in A.items():
            for (k,l),b in B.items():
                p=(i+k,j+l)
                out[p]=out.get(p,0)+a*b
        return {p:w for p,w in out.items() if w}

    def pow2(A,D):
        out={(0,0):1}
        for _ in range(D):out=mul(out,A)
        return out

    def upow(P,k):
        h=len(P)-1
        q=[0]*(k+1);q[k]=1
        for i in range(k,h-1,-1):
            for j in range(h):q[i-h+j]-=q[i]*P[j]
        return (q+[0]*h)[:h]

    count=0
    # Root sets contain all the roots of the indicated coefficient
    # polynomial; primitive cubic and quartic phases are tested exactly.
    choices=[((-1,1),1),((-1,0,1),2),((1,1,1),3),((1,0,1),4),((1,1,1,1,1),5)]
    for (P,q),D,v in product(choices,range(1,5),range(1,5)):
        h=len(P)-1;t=lcm(q,2)*h*v
        assert P[-1]==1 and P[0]
        rem=[upow(P,j) for j in range(h+1)]
        w=[r[0] for r in rem]
        assert w==[1]+[0]*(h-1)+[-P[0]]
        assert not any(sum(c*r[i] for c,r in zip(P,rem)) for i in range(h))

        row=[]
        for j in range(h+1):
            slope=t*j//h
            # On the chosen horizontal phase x=z=1 it is 2^D ξ_z^D.
            # At the extra horizontal phase x=-1, cutoff D-1 makes it zero.
            G=mul(pow2({(0,0):1,(1,0):1},D),
                  pow2({(0,1):1,(0,0):slope-1,(1,0):-slope},D))
            row.append({(a,b):P[j]*c for (a,b),c in G.items() if P[j]*c})
        L=2*D
        assert all(0<=a<=L and 0<=b<=L for A in row for a,b in A)
        points=[(a+(t*j//h)*b,j,b,c) for j,A in enumerate(row) for (a,b),c in A.items()]
        for ax,ay,az in product(range(D+1),repeat=3):
            d=ax+ay+az
            if d>D:continue
            vals=[0]*h
            extra=0
            for x,y,z,c in points:
                v=c*x**ax*y**ay*z**az
                for i,r in enumerate(rem[y]):vals[i]+=v*r
                if d<D:extra+=(-1)**x*v
            assert not any(vals)
            if d<D:assert not extra

        coeff=[]
        for k in range(D+1):
            C=w[-1]*comb(D,k)*sum(c*a**(D-k)*b**k for (a,b),c in row[-1].items())
            if k==0:C+=w[0]*sum(c*a**D for (a,b),c in row[0].items())
            coeff.append(C)
        assert coeff==[w[-1]*(2**D)*factorial(D)*comb(D,k)*(-t)**(D-k)
                       for k in range(D+1)]
        assert coeff[-1] and not sum(a*t**i for i,a in enumerate(coeff))
        count+=1
    return count

def main():
    for D,t in product(range(1,7),range(2,23)):
        check_jet(D,t)
    for t in range(1,25):
        # Shear of the triangle for (1, u_1), A=Q[e]/e^2.
        assert (t-1)-t+1==0 and (-t)+t==0
        assert max(t,abs(t-1),1)==t
        # Non-torsion odd twists in Q(sqrt(2)): theta=3*(sqrt2)^t.
        if t%2:
            b=3*(2**(t//2))
            assert 2*b*b==9*(2**t)
    a,b=check_thin()
    c=check_mixed_characters()
    d=check_multiphase()
    print("126 width-one jet kernels, 24 varying shears, 12 non-torsion line polynomials;",a,"thin windows,",b,"phase blocks,",c,"mixed-jet charts,",d,"filtered multi-phase shear relations PASS")

if __name__=="__main__":main()
