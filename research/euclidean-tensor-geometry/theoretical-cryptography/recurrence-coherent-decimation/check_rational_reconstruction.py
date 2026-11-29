#!/usr/bin/env python3
"""Exact algebra checks for the constructive rational decimation argument."""
from fractions import Fraction as Q
from math import comb, gcd, lcm

def trim(v):
    v=list(v)
    while v and not v[-1]:v.pop()
    return v

def iprod(v,w):
    q=[0]*(len(v)+len(w)-1)
    for i,a in enumerate(v):
        for j,b in enumerate(w):q[i+j]+=a*b
    return q

def idiv(a,b):
    a=list(a)
    d=[0]*(len(a)-len(b)+1)
    for i in range(len(d)-1,-1,-1):
        z=a[i+len(b)-1];d[i]=z
        for j,x in enumerate(b):a[i+j]-=z*x
    assert not any(a)
    return d

cyclos={}

def cyclo(n):
    if n not in cyclos:
        a=[-1]+[0]*(n-1)+[1]
        for m in range(1,n):
            if n%m==0:a=idiv(a,cyclo(m))
        cyclos[n]=a
    return cyclos[n]

def polynomial(source):
    a,n=source
    p=cyclo(n);d=len(p)-1
    return [x*a**(d-k) for k,x in enumerate(p)]

def echel(rows,cols):
    piv={}
    for row in rows:
        y=[Q(x) for x in row]
        for j in range(cols):
            z=y[j]
            if not z:continue
            if j not in piv:
                piv[j]=[a/z for a in y]
                break
            r=piv[j]
            y=[x-z*a for x,a in zip(y,r)]
        else:assert not any(y[cols:])
    return piv

class Field:
    def __init__(self,p):
        self.p=tuple(map(Q,p));self.d=len(p)-1
        self.zero=tuple([Q(0)]*self.d)
        self.one=self.const(1)
        self.gen=self.red([0,1])
    def const(self,a):
        return (Q(a),)+tuple([Q(0)]*(self.d-1))
    def red(self,p):
        v=list(map(Q,p));n=self.d
        for i in range(len(v)-1,n-1,-1):
            z=v[i]
            if z:
                for j,c in enumerate(self.p[:-1]):v[i-n+j]-=z*c
        return tuple((v[:n]+[Q(0)]*n)[:n])
    def plus(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def neg(self,a):return tuple(-x for x in a)
    def sub(self,a,b):return tuple(x-y for x,y in zip(a,b))
    def scale(self,a,z):return tuple(z*x for x in a)
    def times(self,a,b):return self.red(iprod(a,b))
    def power(self,a,n):
        y=self.one
        while n:
            if n&1:y=self.times(y,a)
            n//=2
            if n:a=self.times(a,a)
        return y
    def inv(self,a):
        cs=[self.times(a,self.red([0]*i+[1])) for i in range(self.d)]
        m=echel([list(row)+[self.one[j]] for j,row in enumerate(zip(*cs))],self.d)
        assert len(m)==self.d
        x=[Q(0)]*self.d
        for j in reversed(range(self.d)):
            y=m[j]
            x[j]=y[-1]-sum(y[k]*x[k] for k in range(j+1,self.d))
        return tuple(x)
    def pt(self,p):
        z=list(p)
        while z and z[-1]==self.zero:z.pop()
        return z
    def padd(self,a,b):
        out=[self.zero]*max(len(a),len(b))
        for w in (a,b):
            for i,z in enumerate(w):out[i]=self.plus(out[i],z)
        return self.pt(out)
    def pmul(self,a,b):
        if not a or not b:return []
        out=[self.zero]*(len(a)+len(b)-1)
        for i,z in enumerate(a):
            if z==self.zero:continue
            for j,y in enumerate(b):
                if y!=self.zero:out[i+j]=self.plus(out[i+j],self.times(z,y))
        return self.pt(out)
    def prem(self,a,b):
        a=list(a)
        n=len(b)-1
        inverse=self.one if b[-1]==self.one else self.inv(b[-1])
        for i in range(len(a)-1,n-1,-1):
            if a[i]!=self.zero:
                z=self.times(a[i],inverse)
                for j,x in enumerate(b):
                    a[i-n+j]=self.sub(a[i-n+j],self.times(z,x))
        return self.pt(a[:n])
    def gcd(self,a,b):
        while b:a,b=b,self.prem(a,b)
        i=self.inv(a[-1]);return [self.times(x,i) for x in a]

def powered(X,s):
    a=[X.one]
    while len(a)<=s:
        a.append(X.times(a[-1],X.gen))
    return a

def monomial_trace(E,G,k):
    degree=len(G)-1
    if degree==0:return E.zero
    y=E.zero
    for i in range(degree):
        z=E.prem([E.zero]*(i+k)+[E.one],G)
        if i<len(z):y=E.plus(y,z[i])
    return y

def kernel_sums(ref,src,s,orders):
    E=Field(polynomial(ref))
    P=[E.const(c) for c in polynomial(src)]
    C=[E.one]
    for m in orders:
        if s%m:continue
        T=[E.neg(E.power(E.gen,m))]+[E.zero]*(m-1)+[E.one]
        C=E.prem(E.pmul(C,T),P)
        if not C:break
    G=E.gcd(P,C)
    return E,[monomial_trace(E,G,k) for k in range(len(P)-1)],len(G)-1

def test_fixture(sensors,candidates,truth,J):
    ind=[(a,j,k) for a in candidates for j in range(J)
         for k in range(len(polynomial(a))-1)]
    Tor=lcm(*(r for a,r in candidates))
    orders=[m for m in range(1,Tor+1) if Tor%m==0]
    split=Field(cyclo(Tor))
    powers=powered(split,Tor)
    rows=[]
    checked=0
    for s in sensors:
        for ref in candidates:
            a0,t=ref
            sums={}
            for src in candidates:
                a,r=src
                E,recovered,count=kernel_sums(ref,src,s,orders)
                roots=[u for u in range(1,r+1)
                       if gcd(u,r)==1 and a==a0 and
                       (s*(u*(Tor//r)-(Tor//t)))%Tor==0]
                assert count==len(roots)
                for k,el in enumerate(recovered):
                    expected=split.zero
                    for u in roots:
                        expected=split.plus(expected,split.scale(powers[(u*(Tor//r)*k)%Tor],a**k))
                    actual=split.zero
                    for f,c in enumerate(el):
                        actual=split.plus(actual,split.scale(powers[((Tor//t)*f)%Tor],c*a0**f))
                    assert actual==expected,(ref,src,k)
                    checked+=1
                sums[src]=recovered
            for l in range(J):
                def bt(j,l):
                    # Exact finite differences of binom(s n,j), independent
                    # of the triangular power-series derivation.
                    return sum((-1)**(l-u)*comb(l,u)*comb(s*u,j) for u in range(l+1))
                cols=[tuple(x*bt(j,l) for x in sums[src][k]) for src,j,k in ind]
                for row in zip(*cols):
                    rhs=sum(z*truth.get(k,0) for k,z in zip(ind,row))
                    rows.append([*row,rhs])
                if (ref==(2,1) and sensors==(5,7)) or (a0>1 and s>10**20):
                    # The centre root in the first fixture is never visible.
                    # In the second fixture all huge-step non-torsion bins
                    # are zero even though the small-step data see the roots.
                    assert all(sum(z*truth.get(k,0) for k,z in zip(ind,row))==0
                               for row in zip(*cols))
    piv=echel(rows,len(ind))
    assert len(piv)==len(ind)
    sol=[Q(0)]*len(ind)
    for j in reversed(range(len(ind))):
        row=piv[j]
        sol[j]=row[-1]-sum(row[k]*sol[k] for k in range(j+1,len(ind)))
    assert sol==[truth.get(k,0) for k in ind]
    return len(ind),len(rows),checked

def reconstruction_panels():
    t={}
    for j,w in enumerate((3,5)):
        t[(2,1),j,0]=w
        t[(2,5),j,0]=-Q(w,4)
        t[(2,7),j,0]=-Q(w,6)
    a=test_fixture((5,7),[(2,1),(2,5),(2,7),(1,2),(3,1),(1,5),(3,7)],t,2)
    H=7**160
    b=test_fixture((5,H),[(2,7),(1,2),(2,1),(2,5),(1,1),(3,7)],
          {((2,7),0,1):Q(1,2),((2,7),0,2):-Q(1,4),((1,2),0,0):Q(1)},2)
    # Nontrivial relative fields, including prime-power torsion orders.
    c=test_fixture((7,11),[(2,2),(2,3),(3,5),(3,3),(1,9)],
          {((2,3),1,1):Q(5,13)},2)
    return a,b,c


def cap_search(S,D,pair):
    def primes(n):
        t=[True]*(n+1)
        for j in range(2,n+1):
            if t[j]:
                if j>2: yield j
                for k in range(j*j,n+1,j):t[k]=False
    allmask=(1<<len(S))-1
    mask=lambda q:sum((n%q==0)<<i for i,n in enumerate(S))
    weights=[(q-1,mask(q)) for q in primes(D+1)]
    z=0
    def walk(n,prod,flag):
        nonlocal z
        z+=1
        if flag==allmask:return True
        for j,(a,b) in enumerate(weights[n:],n):
            if prod*a>D:break
            if walk(j+1,prod*a,flag|b):return True
        return False
    y=(walk(0,1,mask(2)) if pair else
        walk(0,1,0) or (D>=2 and walk(0,2,mask(2))))
    assert z<=6*D*D
    return y,z

def check_caps():
    from itertools import combinations
    from random import Random
    rr=Random(676231)
    ps=[2,3,5,7,11,13,17,19,37]
    C=0; N=0; W=0
    for _ in range(112):
        marks=[[p for p in ps if rr.randrange(3)==0] for j in range(rr.randrange(7))]
        S=[]
        for L in marks:
            a=1
            for p in L:a*=p**rr.randrange(1,55)
            S.append(a)
        for mode in (False,True):
            vals=[]
            for k in range(len(ps)+1):
                for J in combinations(ps,k):
                    if all(set(J).intersection(A) for A in marks):
                        val=1
                        for q in J:val*=q-1 if q>2 else (1 if mode else 2)
                        vals.append(val)
            threshold=min(vals) if vals else 10**10
            for D in (1,2,4,7,16,31,72):
                got,n=cap_search(S,D,mode)
                assert got==(threshold<=D)
                N+=n;W+=int(got);C+=1
    return C,N,W

if __name__=="__main__":
    print("Full-rank trace equations for invisible centre, huge zero bins and extra relative fields:",
          *reconstruction_panels())
    print("Written-period threshold cap tests / visited products / small witnesses:",*check_caps())
