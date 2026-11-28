"""Exact normalized row spaces, polynomial plateau and fixed-prefix tail diagnostics."""
from fractions import Fraction as F
from itertools import product
from random import Random

def eye(d):return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
def va(a,b):return tuple(x+y for x,y in zip(a,b))
def rref(A,d):
    B=[list(map(F,r)) for r in A];p=0
    for j in range(d):
        q=next((i for i in range(p,len(B)) if B[i][j]),None)
        if q is None:continue
        B[p],B[q]=B[q],B[p];z=B[p][j];B[p]=[x/z for x in B[p]]
        for i in range(len(B)):
            if i!=p and B[i][j]:
                z=B[i][j];B[i]=[x-z*y for x,y in zip(B[i],B[p])]
        p+=1
    return tuple(map(tuple,B[:p]))
def inv(A):
    d=len(A);B=rref(tuple(r+s for r,s in zip(A,eye(d))),2*d)
    assert tuple(r[:d] for r in B)==eye(d)
    return tuple(r[d:] for r in B)
def ut(d,M):
    return tuple(tuple(int(i==j)+(M.get((i,j),0) if i<j else 0) for j in range(d)) for i in range(d))
def powm(A,n):
    if n<0:A=inv(A);n=-n
    P=eye(len(A))
    for _ in range(n):P=mm(P,A)
    return P
def modesprod(A,w):
    P=eye(len(A[0]))
    for i in w:P=mm(A[i],P)
    return P
def next_rows(R,A,d):
    return rref([r for a in A for r in mm(R,a)],d)

# For t=0,...,d-3 the normalized row is fixed, then a new last
# coordinate appears at t=d-2. A single early plateau cannot certify.
late=0
for d in range(3,12):
    A0=ut(d,{(i,i+1):1 for i in range(d-1)})
    A1=mm(ut(d,{(d-2,d-1):1}),A0)
    L=(eye(d)[0],);R=L
    for t in range(d+3):
        V=rref(mm(R,powm(A0,-t)),d)
        assert len(V)==(1 if t<=d-2 else 2)
        if t<d-1: assert V==L
        R=next_rows(R,(A0,A1),d);late+=1
print("sharp temporary-plateau dimensions and exact lengths:",9,late)

rng=Random(20261201);pans=detpaths=recurs=0
for d in range(2,6):
    for r in range(5):
        A=[ut(d,{(i,j):rng.randrange(-2,3) for i in range(d) for j in range(i+1,d)})
           for _ in range(2)]
        L=tuple(eye(d)[i] for i in range(1+r%(d-1)))
        R=rref(L,d);V=R;flat=0;p=None
        for m in range(1,4*d*d+1):
            R2=next_rows(R,A,d)
            if m<=5:
                exact=[row for w in product(range(len(A)),repeat=m) for row in mm(L,modesprod(A,w))]
                assert R2==rref(exact,d);recurs+=1
            R=R2;VV=rref(mm(R,powm(A[0],-m)),d)
            flat=flat+1 if V==VV else 0;V=VV
            if flat>=max(1,d-1):
                p=m;Vstar=V;Rp=R;break
        assert p is not None and p<=(d-len(L)+1)*max(1,d-1)
        for t in range(-4,2*p+6):
            for a in A:
                B=mm(mm(powm(A[0],t),a),powm(A[0],-t-1))
                assert rref(mm(Vstar,B),d)==Vstar
        R=Rp
        for jump in range(1,8):
            R=next_rows(R,A,d)
            for _ in range(4):
                w=tuple(rng.randrange(2) for __ in range(jump))
                P=modesprod(A,w)
                assert R==rref(mm(Rp,P),d)
                assert Vstar==rref(mm(R,powm(A[0],-p-jump)),d)
                detpaths+=1
        pans+=1
print("random row-space panels, literal-word checks, fixed-prefix identities:",pans,recurs,detpaths)
