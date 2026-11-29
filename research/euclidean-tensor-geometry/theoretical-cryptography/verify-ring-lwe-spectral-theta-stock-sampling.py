#!/usr/bin/env python3
"""Check exact Gaussian identities and sufficient-bound fixtures, not a sampler."""
from fractions import Fraction as F
from itertools import product
import random

def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]
def diag(vals):
    return [[F(v if j==i else 0) for j in range(len(vals))] for i,v in enumerate(vals)]
def tr(A): return [list(u) for u in zip(*A)]
def msum(A,B,c=1):
    return [[x+c*y for x,y in zip(a,b)] for a,b in zip(A,B)]
def mul(a,A): return [[a*x for x in row] for row in A]
def mm(A,B):
    BT=tr(B); return [[sum(x*y for x,y in zip(a,b)) for b in BT] for a in A]
def mv(A,x): return [sum(u*v for u,v in zip(row,x)) for row in A]
def dot(x,y): return sum(u*v for u,v in zip(x,y))
def qform(A,x): return dot(x,mv(A,x))
def diff(x,y): return [u-v for u,v in zip(x,y)]

def inverse_det(A):
    n=len(A)
    R=[list(map(F,row))+e for row,e in zip(A,eye(n))]
    determinant=F(1)
    for j in range(n):
        i=next(k for k in range(j,n) if R[k][j])
        if i!=j: R[i],R[j]=R[j],R[i]; determinant*=-1
        a=R[j][j]; determinant*=a
        R[j]=[x/a for x in R[j]]
        for k in range(n):
            if k!=j:
                q=R[k][j]
                R[k]=[x-q*y for x,y in zip(R[k],R[j])]
    return [r[n:] for r in R],determinant

def psd(A):
    R=[list(map(F,row)) for row in A]
    for i in range(len(A)):
        if R[i][i]<0: return False
        if R[i][i]==0:
            if any(R[i][j] for j in range(i+1,len(A))): return False
        else:
            for j in range(i+1,len(A)):
                for k in range(i+1,len(A)): R[j][k]-=R[j][i]*R[i][k]/R[i][i]
    return True

def ceil_log2(v):
    assert v>1
    k=v.numerator.bit_length()-v.denominator.bit_length()
    return max(0,k+int(F(2)**k<v))

def rational_envelope(d,V):
    L0=40+ceil_log2(2+sum(V[i][i] for i in range(len(V))))
    return F(256,2**min(L0,int(4/d))) if d<=1 else 256*d*d

def certificate(Q,ds):
    D=diag(ds); Di=diag([1/d for d in ds]); Qi,_=inverse_det(Q)
    V=msum(Qi,Di,-1)
    up=diag([3/rational_envelope(d,V) for d in ds])
    assert psd(msum(D,Q,-1)) and psd(V) and psd(msum(up,V,-1))
    return V

def scalar_certificates():
    rt=F(1,16); pmax=F(22,7)
    phi_min=1-2*rt/(1-rt)
    assert (4*pmax/(1-rt)**2)/phi_min < 32
    assert 8*pmax*pmax/((1-rt)**2*(1-rt*rt)) < 256
    assert 32**2*rt < 64*8*3**2
    # The shifted-centered positive Gaussian tail at d>=1.
    u1=rt/(1-rt); u2=rt/(1-rt)**2; u3=rt*(1+rt)/(1-rt)**3
    tail=u3+u2+u1/4-F(9,4)*rt
    assert F(1,4)+F(9,2)+2*tail < 5
    assert 4*pmax*pmax*5+2*pmax < 256
    assert pmax*pmax < 64*F(1,4)
    # Exact sufficient bounds on e^{-pi}: all rational enclosures.
    term=F(1); sum_lower=term
    for j in range(1,9):
        term*=F(3,j);sum_lower+=term
    assert sum_lower>16
    term=F(1); total=term
    for j in range(1,12):
        term*=pmax/j;total+=term
    assert total+term*(pmax/12)/(1-pmax/13)<32
    return 8

def covariance_checks(rng):
    tests=0
    for n in (1,2,3,4,6):
        for rank in range(n+1):
            for _ in range(14):
                D=diag([F(rng.randrange(1,40),rng.randrange(1,25)) for i in range(n)])
                L=[[F(rng.randrange(-9,10),11) if j<rank else F(0)
                    for j in range(n)] for i in range(n)]
                LT=tr(L)
                Di,detD=inverse_det(D)
                C=mm(L,LT)
                Q,detQi=inverse_det(msum(Di,C))
                DL=mm(D,L)
                J=msum(eye(n),mm(LT,DL))
                Ji,detJ=inverse_det(J)
                assert Q==msum(D,mm(mm(DL,Ji),tr(DL)),-1)
                assert detJ==detD*detQi
                u=[F(rng.randrange(-14,15),19) for i in range(n)]
                z=mv(Ji,mv(tr(DL),u))
                v=diff(u,mv(L,z))
                assert qform(Q,u)==qform(D,v)+dot(z,z)
                tests+=1
    return tests

def tangent_checks(rng):
    tests=0
    for n,h in product((1,2,4,6),(F(1,100),F(1,300),F(1,10000))):
        for _ in range(18):
            T=[[F(rng.randrange(-7,8),11*n) for j in range(n)] for i in range(n)]
            A=mm(T,tr(T)) # positive and norm at most 2.
            assert psd(A) and psd(msum(mul(2,eye(n)),A,-1))
            b=[F(rng.randrange(-8,9),13) for i in range(n)]
            y=[F(rng.randrange(-10,11),17) for i in range(n)]
            x=[F(rng.randrange(-10,11),19) for i in range(n)]
            grad=[u+v for u,v in zip(mv(A,y),b)]
            D=diff(x,y)
            Ffun=lambda u:qform(A,u)/2+dot(b,u)
            rem=Ffun(x)-Ffun(y)-dot(grad,D)
            assert rem==qform(A,D)/2 and 0<=rem<=dot(D,D)
            target=Ffun(x)+dot(D,D)/(2*h)
            De=diff(D,[-h*u for u in grad])
            proposal=dot(De,De)/(2*h)
            assert target-proposal==rem+Ffun(y)-h*dot(grad,grad)/2
            tests+=1
    return tests

def hadamard(n):
    if n==1: return [[1]]
    H=hadamard(n//2)
    return [r+r for r in H]+[r+[-x for x in r] for r in H]

def dense_fixtures():
    k=0
    for m in (1,2,4):
        n=m*m
        H=mul(F(1,m),hadamard(n))
        assert mm(H,H)==eye(n)
        Q=msum(mul(F(3,8),eye(n)),H,F(-1,16))
        V=certificate(Q,[F(1,2)]*n)
        assert len(V)==n
        k+=1
    return k

def negamulmat(a):
    n=len(a)
    M=[[F(0) for j in range(n)] for i in range(n)]
    for j in range(n):
        for k,w in enumerate(a):
            u=j+k
            M[u%n][j]=F(w if u<n else -w)
    return M

def known_shears():
    total=0
    for n in (2,4,8):
        M=negamulmat([1,0,-1,0,0,0,0,1][:n])
        # Its integer coefficient absolute sum is at most 3.
        be=16; eta=F(1,8*be)
        for q in (2,3,17,2**53+9,2**313+1):
            I=eye(n); low=mul(F(1,q),M)
            L=[list(mul(F(1,q),I)[j])+[F(0)]*n for j in range(n)]
            L+=[list(low[j])+list(I[j]) for j in range(n)]
            Q=mul(eta,mm(tr(L),L))
            ds=[eta*be/q**2]*n+[eta*be]*n
            V=certificate(Q,ds)
            assert psd(msum(diag([be*q*q/eta]*n+[be/eta]*n),V,-1))
            # The integer relations (-M^T e_i,e_i) lie in the exact
            # dual of the declared image chart, independently of q.
            for j in range(n):
                v=[-z for z in M[j]]+I[j]
                w=mv(tr(L),v)
                assert w[:n]==[0]*n and w[n:]==I[j]
                total+=1
    return total

def main():
    rng=random.Random(18679)
    print("PASS scalar rational bounds",scalar_certificates())
    print("PASS covariance completions",covariance_checks(rng))
    print("PASS quadratic tangent and acceptance algebra",tangent_checks(rng))
    print("PASS dense spectral certificates",dense_fixtures(),
          "; fixed-design shear-dual checks",known_shears())

if __name__=="__main__": main()
