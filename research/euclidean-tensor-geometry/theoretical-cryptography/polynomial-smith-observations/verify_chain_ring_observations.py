#!/usr/bin/env python3
"""Actual chain-ring arithmetic and matrix Smith diagonal elimination."""
from itertools import product
from random import Random

class Ring:
    def __init__(self, p, e, mixed):
        self.p, self.e, self.mixed = p, e, mixed
        self.N = p**e
    def add(self, a, b):
        if self.mixed:
            return (a+b) % self.N
        if self.p == 2:
            return a ^ b
        p=self.p
        return sum(((a//p**k+b//p**k)%p)*p**k for k in range(self.e))
    def neg(self, a):
        if self.mixed:
            return -a % self.N
        return sum((-(a//self.p**k) % self.p)*self.p**k for k in range(self.e))
    def mul(self,a,b):
        p=self.p
        if self.mixed:
            return a*b % self.N
        if p==2:
            c=0
            while b:
                if b&1: c^=a
                a<<=1
                b>>=1
            return c % self.N
        return self.mul_generic(a,b)
    def mul_generic(self,a,b):
        p=self.p
        c=0
        for k in range(self.e):
            s=sum((a//p**i%p)*(b//p**(k-i)%p) for i in range(k+1))
            c+=(s%p)*p**k
        return c
    def v(self,a):
        if a==0: return self.e
        k=0
        while a%self.p==0:
            a//=self.p
            k+=1
        return k
    def shift(self,a,k):
        assert k>=0
        return a*self.p**k % self.N
    def inv(self,a):
        if self.mixed:
            return pow(a,-1,self.N)
        b=pow(a%self.p,-1,self.p)
        two=self.add(1,1)
        for _ in range(self.e.bit_length()):
            b=self.mul(b,self.minus(two,self.mul(a,b)))
        assert self.mul(a,b)==1
        return b
    def minus(self,a,b):
        return self.add(a,self.neg(b))

def mm(R,A,B):
    n=len(A)
    C=[[0]*n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if A[i][k]:
                for j in range(n):
                    C[i][j]=R.add(C[i][j],R.mul(A[i][k],B[k][j]))
    return C

def comp(R,P,h):
    n=len(P)-1
    A=[[0]*n for _ in range(n)]
    for j in range(n-1):
        A[j+1][j]=R.shift(1,h)
    for j in range(n):
        A[j][n-1]=R.shift(R.neg(P[j]),h)
    return A

def horner(R,f,A):
    n=len(A)
    B=[[0]*n for _ in range(n)]
    for c in reversed(f):
        B=mm(R,B,A)
        for i in range(n):
            B[i][i]=R.add(B[i][i],c)
    return B

def smith(R,B):
    B=[r[:] for r in B]
    n=len(B)
    out=[]
    for k in range(n):
        v,i,j=min((R.v(B[i][j]),i,j) for i in range(k,n) for j in range(k,n))
        if v==R.e:
            return tuple(out+[R.e]*(n-k))
        out.append(v)
        B[i],B[k]=B[k],B[i]
        for row in B:
            row[k],row[j]=row[j],row[k]
        p=R.p**v
        inv=R.inv(B[k][k]//p)
        for i in range(k+1,n):
            m=R.mul(B[i][k]//p,inv)
            for j in range(k,n):
                B[i][j]=R.minus(B[i][j],R.mul(m,B[k][j]))
            assert B[i][k]==0
        # Column elimination clears the remaining pivot row with no effect on the trailing block.
    return tuple(out)

def table(R,h,labels,f):
    return tuple(smith(R,horner(R,f,comp(R,P,h))) for P in labels)

def poly_mul(R,a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=R.add(c[i+j],R.mul(x,y))
    return c

def targets_to_f(R,h,Ps,a,ts):
    f=[0]*((R.e-1)//h+1)
    for b in range(a,R.e):
        H=[1]
        for P,v in zip(Ps,ts):
            if v>b:
                H=poly_mul(R,H,P)
        for j,z in enumerate(H):
            f[j]=R.add(f[j],R.shift(z,b-h*j))
    return tuple(f)

def modpoly(R,a,P):
    n=len(P)-1
    a=list(a)+[0]*max(0,n-len(a))
    for i in range(len(a)-1,n-1,-1):
        x=a[i]
        if x:
            for j in range(n):
                a[i-n+j]=R.minus(a[i-n+j],R.mul(x,P[j]))
    return tuple(a[:n])

def baseline(R,h,f):
    return min([R.e]+[min(R.e,R.v(c)+h*j) for j,c in enumerate(f)])

def validate(R,h,Ps,f,ans):
    n=len(Ps[0])-1
    a=baseline(R,h,f)
    for P,t in zip(Ps,ans):
        g=tuple(R.shift(c,h*j) for j,c in enumerate(f))
        v=min(map(R.v,modpoly(R,g,P)))
        assert t==(v,)*n
        assert v>=a
    assert sum(t[0]>a for t in ans)<=a//(h*n)

def main():
    rng=Random(0x5A17)
    samples, designs, precision, prefix, boundary = 0,0,0,0,0
    # Irreducible residues: two cubics over F2; three quadratics over F3.
    sets={
        2: ((1,1,0,1),(1,0,1,1)),
        3: ((1,0,1),(2,1,1),(2,2,1)),
    }
    for mixed in (False,True):
        for p in (2,3):
            n=len(sets[p][0])-1
            for h,e in ((1,n),(1,n+1),(1,n+3),(2,2*n+4)):
                R=Ring(p,e,mixed)
                Ps=tuple(tuple(c+R.p*rng.randrange(R.N//R.p) for c in P[:-1])+(1,) for P in sets[p])
                for _ in range(59):
                    f=tuple(rng.randrange(R.N) for _ in range(3+e//h))
                    validate(R,h,Ps,f,table(R,h,Ps,f))
                    samples+=1
                for a in range(e):
                    deg=a//(n*h)
                    for ts in product(range(a,e+1),repeat=len(Ps)):
                        if sum(t>a for t in ts)<=deg:
                            f=targets_to_f(R,h,Ps,a,ts)
                            assert table(R,h,Ps,f)==tuple((t,)*n for t in ts)
                            designs+=1
                u=max(0,e-h*n)
                for P in Ps:
                    for t in range(e):
                        B=(R.add(P[0],R.p**t),)+P[1:]
                        if B[0]==P[0]: raise AssertionError
                        if t==0 and u>0: continue  # May leave irreducible-residue promise.
                        if t==0: continue
                        for _ in range(7):
                            f=tuple(rng.randrange(R.N) for _ in range(1+e//h))
                            if t>=u:
                                vals=table(R,h,(P,B),f)
                                assert vals[0]==vals[1]
                                precision+=1
                        if u>0:
                            f=tuple(R.shift(c,(n-i)*h) for i,c in enumerate(P))
                            a,b=table(R,h,(P,B),f)
                            assert a==(e,)*n and b==(h*n+min(u,t),)*n
                            precision+=1

        # A 2-level lift tree, with 8 choices at each digit, and two residues.
        p,h,n,e=2,1,3,6
        R=Ring(p,e,mixed)
        Ps=tuple(tuple(z+2*d for z,d in zip(P[:-1],digits))+(1,)
                 for P in sets[p] for digits in product(range(4),repeat=n))
        for _ in range(24):
            P=rng.choice(Ps)
            f=tuple(R.shift(c,n-i) for i,c in enumerate(P))
            got=table(R,h,Ps,f)
            for B,vals in zip(Ps,got):
                v=min(R.v(R.minus(x,y)) for x,y in zip(P,B))
                assert vals==(n+min(e-n,v),)*n
                prefix+=1
        # Random nonmonic queries, including exactly normalized one-hit baselines and extra terms.
        for _ in range(48):
            P=rng.choice(Ps)
            a=rng.choice((n,n+1,n+2))
            f=[0]*(e+1)
            H=poly_mul(R,[rng.choice(tuple(range(1,R.N,2)))],P)
            for j,c in enumerate(H):
                f[j]=R.shift(c,a-j)
            for j in range(e):
                f[j]=R.add(f[j],R.shift(rng.randrange(R.N),max(a+1-j,0)))
            out=tuple(v[0] for v in table(R,h,Ps,f))
            matches=[]
            for Q in Ps:
                expected=tuple(a+min(e-a,min(R.v(R.minus(x,y)) for x,y in zip(Q,B))) for B in Ps)
                if expected==out:
                    matches.append(Q)
            assert matches
            prefix+=len(Ps)

        # Immediately above 2hn a single query can hit two residue classes.
        R=Ring(2,7,mixed)
        P,Q=sets[2]
        W=poly_mul(R,P,Q)
        f=tuple(R.shift(c,2*n-i) for i,c in enumerate(W))
        assert table(R,h,(P,Q),f)==((7,)*n,)*2
        boundary+=1

        # At e=2hn+3 product probes can split two first lift digits against two.
        R=Ring(2,7,mixed)
        P=(1,1,1)
        Q=(3,1,1)
        W=poly_mul(R,P,Q)
        f=tuple(R.shift(c,4-i) for i,c in enumerate(W))
        lifts=tuple((1+2*x,1+2*y,1) for x,y in product(range(8),repeat=2))
        for U,v in zip(lifts,table(R,1,lifts,f)):
            assert v==((7,7) if U[1]%4==1 else (6,6))
            boundary+=1
    print("Smith matrices / assigned outcomes / lift precision:",samples,designs,precision)
    print("prefix evaluations / beyond-band product evaluations:",prefix,boundary)
    print("PASS ring replay")

if __name__=="__main__":
    main()
