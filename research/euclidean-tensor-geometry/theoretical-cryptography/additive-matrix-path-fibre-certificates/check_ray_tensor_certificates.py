#!/usr/bin/env python3
"""Exact affine-ray truncation, tensor restart, and binary witness controls."""
import itertools as it
import math
import random
from fractions import Fraction as Q

def solve(C,b):
    n=len(C[0]); R=[[Q(x) for x in r]+[Q(y)] for r,y in zip(C,b)]
    h=0
    for j in range(n):
        i=next((i for i in range(h,len(R)) if R[i][j]),None)
        if i is None:
            return None
        R[h],R[i]=R[i],R[h]
        z=R[h][j]; R[h]=[x/z for x in R[h]]
        for k in range(len(R)):
            if k!=h:
                z=R[k][j]; R[k]=[x-z*y for x,y in zip(R[k],R[h])]
        h+=1
    if any(row[-1] for row in R[h:]):
        return None
    return tuple(row[-1] for row in R[:h])

def mv(A,x):
    return tuple(sum(a*y for a,y in zip(r,x)) for r in A)

def decomp():
    rng=random.Random(47201)
    total=raycount=positive=removed=readjust=0
    for q in range(1,5):
        for trial in range(45):
            n=rng.randrange(1,q+2)
            C=[tuple(rng.randint(-4,4) for j in range(q)) for _ in range(n)]
            z=tuple(rng.randrange(80) for j in range(q))
            if trial%2==0:
                for i,rr in enumerate(C):
                    C[i]=(0,)+rr[1:]   # always a homogeneous zero-column ray
            b=mv(C,z); A=[r+(-y,) for r,y in zip(C,b)]; rays=[]
            for h in range(1,q+2):
                for S in it.combinations(range(q+1),h):
                    agg=solve([tuple(r[j] for j in S[:-1]) for r in A],[-r[S[-1]] for r in A])
                    if agg is None or not all(a>0 for a in agg):
                        continue
                    D=math.lcm(*(a.denominator for a in agg)); V=[0]*(q+1)
                    for j,s in zip(S,agg+(Q(1),)):
                        V[j]=int(s*D)
                    assert not any(mv(A,V)) and math.gcd(*V)==1
                    rays.append(tuple(V))
            H=max(1,*(abs(x) for r in A for x in r)); M=math.factorial(q+1)*H**(q+1)
            assert all(max(v)<=M for v in rays)
            raycount+=len(rays)
            found=False
            for h in range(1,q+2):
                for v in it.combinations(rays,h):
                    p=solve(list(zip(*v)),z+(1,))
                    if p is None or min(p)<0:
                        continue
                    w=list(z)
                    for r,k in zip(v,p):
                        if r[-1]:
                            assert k<=1
                            positive+=k>0
                        else:
                            k=int(k); removed+=k>0
                            for i in range(q):
                                w[i]-=k*r[i]
                    assert mv(C,w)==b and min(w)>=0 and max(w)<=(q+1)*M
                    for r,k in zip(v,p):
                        if not r[-1]:
                            test=tuple(x+7*y for x,y in zip(w,r))
                            assert mv(C,test)==b and min(test)>=0
                            readjust+=1
                    found=True
                    break
                if found:
                    break
            assert found
            total+=1
    print("Affine cone panels / primitive rays / positive-height terms / stripped terms / reconstructed:",
          total,raycount,positive,removed,readjust)

P=101
def mm(A,B):
    cols=tuple(zip(*B))
    return tuple(tuple(sum(a*b for a,b in zip(r,c))%P for c in cols) for r in A)
def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def mp(A,n):
    B=eye(len(A))
    while n:
        if n&1:
            B=mm(B,A)
        A=mm(A,A);n//=2
    return B
def direct(A,B):
    s,t=len(A),len(B)
    return tuple(tuple((A[i][j] if i<s and j<s else
                        B[i-s][j-s] if i>=s and j>=s else 0)
                       for j in range(s+t)) for i in range(s+t))
def tensor(A,B):
    return tuple(tuple(a*b%P for a in row for b in br)
                 for row in A for br in B)
def tr(A):
    return sum(r[i] for i,r in enumerate(A))%P
def ch(A):
    c=[1]; S=[tr(mp(A,i+1)) for i in range(len(A))]
    for k in range(1,len(A)+1):
        c.append((-sum(c[k-i]*S[i-1] for i in range(1,k+1))*pow(k,-1,P))%P)
    return c

def tensor_restart():
    rng=random.Random(283)
    checks=recur=0
    def draw(singular):
        a,b,c,d=(rng.randrange(P) for _ in range(4))
        if singular:
            c,d=2*a%P,2*b%P
        return ((a,b),(c,d))
    for k in range(90):
        A,B,C,D,J=(draw((a+k)%3==0) for a in range(5))
        M=direct(tensor(A,B),tensor(C,D)); coeff=ch(M); seq=[]
        for n in range(19):
            U=mp(M,n)
            left=mm(mm(mp(A,n),J),mp(B,n))[0][0]
            right=mm(mp(C,n),mp(D,n))[0][0]
            # With row index (0,j), column index (i,0), this contracts A_{0i} B_{j0}.
            l=sum(U[j][2*i]*J[i][j] for i in range(2) for j in range(2))%P
            r=sum(U[4+i][4+2*i] for i in range(2))%P
            assert (left,right)==(l,r)
            seq.append((left-right)%P)
            checks+=1
        for n in range(8,len(seq)):
            assert sum(c*seq[n-i] for i,c in enumerate(coeff))%P==0
            recur+=1
        if any(seq):
            assert any(seq[:8])
    delayed=0
    for r in range(1,12):
        A=tuple(tuple(int(i==j or i+1==j) for j in range(r+1)) for i in range(r+1))
        assert [mp(A,i)[0][-1] for i in range(r+1)]==[0]*r+[1]
        delayed+=1
    print("Tensor contractions / recurrence positions / delayed-first-entry panels:",
          checks,recur,delayed)

def hard_and_lengths():
    rng=random.Random(572)
    checks=witnesses=0
    for _ in range(130):
        c=[rng.randrange(1,30) for i in range(rng.randrange(2,9))]
        S=[sum(a*b for a,b in zip(c,I)) for I in it.product((0,1),repeat=len(c))]
        T=rng.randint(0,sum(c)+4)
        # A square-zero shear is represented by its two t,t^2 coefficients.
        graph=[(x,0) for x in S]+[(T,1)]
        different=any(x==u and y!=v for (x,y),(u,v) in it.combinations(graph,2))
        assert different==(T in S)
        checks+=len(graph); witnesses+=different
    for b in range(1,145):
        T=1<<b
        A=mp(((1,1),(0,1)),T)
        B=((1,(T+1)%P),(0,1))
        assert A!=B and A[0][1]==T%P
    print("DAG paths / subset witnesses / exponential-length modular panels:",checks,witnesses,144)


def rem2(f,g):
    while f.bit_length()>=g.bit_length():
        f^=g<<(f.bit_length()-g.bit_length())
    return f

def gf_mul(a,b,P):
    ans=0
    while b:
        if b&1:
            ans^=a
        a<<=1;b//=2
    return rem2(ans,P)

def gf_pow(a,e,P):
    out=1
    while e:
        if e&1:
            out=gf_mul(out,a,P)
        a=gf_mul(a,a,P);e//=2
    return out

def binary_extensions():
    panels=base_zero=nonzero=0
    for j in range(1,10):
        h=j+1
        poly=next(f for f in range((1<<h)+1,1<<(h+1),2)
                  if all(rem2(f,g) for d in range(1,h//2+1)
                         for g in range(1<<d,1<<(d+1))))
        assert all(gf_pow(x,1<<j,poly)^x==0 for x in (0,1))
        v=gf_pow(2,1<<j,poly)^2
        assert v and gf_mul(v,gf_pow(v,(1<<h)-2,poly),poly)==1
        panels+=1;base_zero+=2;nonzero+=1
    print("Sparse Frobenius polynomials / base-field zeros / extension witnesses:",
          panels,base_zero,nonzero)

if __name__=="__main__":
    decomp()
    tensor_restart()
    hard_and_lengths()
    binary_extensions()
