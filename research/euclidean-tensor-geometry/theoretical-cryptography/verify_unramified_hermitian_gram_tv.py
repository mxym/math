#!/usr/bin/env python3
"""Exact finite replay for the unramified Hermitian Gram comparison."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod

# Finite quotients of the unramified quadratic extensions of Q_2 and Q_3.
# Encode x+yw as x+Qy.  w^2=-w-1 for q=2, and w^2=-1 for q=3.
class Ring:
    def __init__(self, q, e):
        self.q, self.e, self.Q = q,e,q**e
        self.E = list(range(self.Q**2))
        self.f = int(q==2)
        self.lifts = {r:[x for x in self.E if self.red(x)==r]
                      for r in range(q*q)}
        if self.Q**2 <= 64:
            self._add=[[self._op(a,b,0) for b in self.E] for a in self.E]
            self._mul=[[self._op(a,b,1) for b in self.E] for a in self.E]
        else:
            self._add=self._mul=None
        self._star=[self.enc((a % self.Q)-self.f*(a//self.Q),-(a//self.Q))
                    for a in self.E]
        self._norm=[self.norm_direct(a) for a in self.E]

    def enc(self,a,b):
        return a%self.Q + self.Q*(b%self.Q)

    def red(self,a):
        return (a % self.Q)%self.q + self.q*((a//self.Q)%self.q)

    def _op(self,a,b,p):
        x,y=a%self.Q,a//self.Q
        z,t=b%self.Q,b//self.Q
        if not p:
            return self.enc(x+z,y+t)
        return self.enc(x*z-y*t,x*t+y*z-self.f*y*t)

    def add(self,a,b):
        return self._add[a][b] if self._add is not None else self._op(a,b,0)

    def neg(self,a):
        return self.enc(-(a%self.Q),-(a//self.Q))

    def mul(self,a,b):
        return self._mul[a][b] if self._mul is not None else self._op(a,b,1)

    def star(self,a):
        return self._star[a]

    def norm_direct(self,a):
        x,y=a%self.Q,a//self.Q
        return (x*x-self.f*x*y+y*y)%self.Q

    def scale(self,a,s):
        return self.enc((a%self.Q)*s,(a//self.Q)*s)

    def v(self,n):
        if not n:
            return 10**6
        a=0
        while n % self.q == 0:
            a+=1
            n//=self.q
        return a

    def vx(self,n):
        return min(self.v(n%self.Q),self.v(n//self.Q))

def f_rank(M,R,n):
    M = [list(row) for row in M]
    j=0
    for i in range(n):
        t=next((t for t in range(j,len(M)) if M[t][i]),None)
        if t is None:
            continue
        M[t],M[j]=M[j],M[t]
        inv=next(x for x in R.E if R.mul(M[j][i],x)==1)
        for s in range(j+1,len(M)):
            p=R.mul(M[s][i],inv)
            if p:
                M[s]=[R.add(z,R.neg(R.mul(p,w))) for z,w in zip(M[s],M[j])]
        j+=1
    return j

def gram(A,R,n):
    d=[sum(R._norm[row[i]] for row in A)%R.Q for i in range(n)]
    off=[]
    for i in range(n):
        for j in range(i+1,n):
            z=0
            for row in A:
                z=R.add(z,R.mul(R.star(row[i]),row[j]))
            off.append(z)
    return tuple(d+off)

def gram_as_rows(vals,R,n):
    M=[[0]*n for _ in range(n)]
    for i in range(n):
        M[i][i]=vals[i]
    for k,(i,j) in enumerate((i,j) for i in range(n) for j in range(i+1,n)):
        M[i][j]=vals[n+k]
        M[j][i]=R.star(vals[n+k])
    return M

def rank_herm(vals,R,n):
    return f_rank(gram_as_rows(vals,R,n),R,n)

def smith_small(vals,R,n):
    if n==0:
        return ()
    if n==1:
        j=min(R.e,R.v(vals[0]))
        return (j,) if j else ()
    assert n==2
    a,b,z=vals
    j=min(R.v(a),R.v(b),R.vx(z),R.e)
    if j==R.e:
        return (j,j)
    z0,z1=z%R.Q,z//R.Q
    N=z0*z0-R.f*z0*z1+z1*z1
    k=min(R.e,R.v(a*b-N)-j)
    assert j<=k
    return tuple(x for x in (j,k) if x)

def norm_histogram_check():
    checks=0
    for q,maxe in [(2,6),(3,4)]:
        for e in range(1,maxe+1):
            R=Ring(q,e)
            counts=Counter(R._norm)
            # Reduce the character exponential sum at a primitive root of
            # unity by Phi_(q^e), without floating point.
            b=R.Q//q
            top=(q-1)*b
            reduced=[counts[i]-counts[top+(i%b)] for i in range(top)]
            assert reduced==[(-q)**e]+[0]*(top-1)
            checks+=len(R.E)
    return checks

def wprod(Q,i):
    return prod((1-Fraction(1,Q**j) for j in range(1,i+1)),start=Fraction(1))

def uprod(q,i):
    return prod((1-Fraction((-1)**j,q**j) for j in range(1,i+1)),start=Fraction(1))

def ph(q,n,b):
    return Fraction(1,q**(b*b))*wprod(q*q,n)/(wprod(q*q,b)*uprod(q,n-b))

def pr(q,m,n,a):
    Q=q*q
    return (Fraction(1,Q**(a*(m-n+a)))*wprod(Q,m)*wprod(Q,n)
            /(wprod(Q,a)*wprod(Q,m-n+a)*wprod(Q,n-a)))

def pure_herm_set(R,n):
    return product(*([range(R.Q)]*n+[R.E]*(n*(n-1)//2)))

def residue_rank_counts():
    checked=0
    for q in (2,3):
        R=Ring(q,1)
        for n in range(1,4):
            hist=Counter(n-rank_herm(g,R,n) for g in pure_herm_set(R,n))
            for b in range(n+1):
                assert ph(q,n,b)==Fraction(hist[b],q**(n*n))
            checked+=q**(n*n)
    for q in (2,3):
        R=Ring(q,1)
        for m,n in [(1,1),(1,2),(2,1),(2,2),(3,2)]:
            hist=Counter(n-f_rank([a[i*n:(i+1)*n] for i in range(m)],R,n)
                         for a in product(R.E,repeat=m*n))
            for a in range(max(0,n-m),n+1):
                assert pr(q,m,n,a)==Fraction(hist[a],q**(2*m*n))
            checked+=q**(2*m*n)
    return checked

def reduced_mixture(R,h,b,a):
    zero=[0]*(h*b)
    assert h>=2*b
    # For q=2, (1,1) in each disjoint coordinate pair is isotropic.
    assert R.q==2
    for j in range(b):
        zero[(2*j)*b+j] = zero[(2*j+1)*b+j] = 1
    def sample_lists():
        yield from (R.lifts[v] for v in zero)
        yield from (R.lifts[0] for _ in range(h*a))
    counts=Counter()
    for x in product(*sample_lists()):
        arr=[x[i*b:(i+1)*b]+x[h*b+i*a:h*b+(i+1)*a] for i in range(h)]
        counts[smith_small(gram(arr,R,a+b),R,a+b)]+=1
    return counts

def reductions():
    count=branches=0
    for q,e,m,n in [(2,1,3,2),(2,1,1,2),(2,2,1,2),(2,2,2,1),
                     (2,2,2,2),(2,3,2,1),(2,3,1,2),(2,4,1,1)]:
        R,F=Ring(q,e),Ring(q,1)
        hists=defaultdict(Counter)
        for xs in product(R.E,repeat=m*n):
            rows=[xs[i*n:(i+1)*n] for i in range(m)]
            gr=gram(rows,R,n)
            a=n-f_rank([[R.red(x) for x in row] for row in rows],F,n)
            b=n-a-rank_herm(tuple(map(R.red,gr)),F,n)
            hists[a,b][smith_small(gr,R,n)]+=1
        for (a,b),obs in hists.items():
            h=m-n+a+b
            theo=reduced_mixture(R,h,b,a)
            assert {k:Fraction(v,obs.total()) for k,v in obs.items()} == \
                   {k:Fraction(v,theo.total()) for k,v in theo.items()}
            branches+=1
        count+=len(R.E)**(m*n)
        U=defaultdict(Counter)
        for vals in pure_herm_set(R,n):
            b=n-rank_herm(tuple(map(R.red,vals)),F,n)
            U[b][smith_small(vals,R,n)]+=1
        if e>=2:
            T=Ring(q,e-1)
            for b,obs in U.items():
                theo=Counter(tuple(sorted((1,)*(b-len(x))+tuple(j+1 for j in x)))
                             for x in (smith_small(v,T,b) for v in pure_herm_set(T,b)))
                assert {k:Fraction(v,obs.total()) for k,v in obs.items()} == \
                       {k:Fraction(v,theo.total()) for k,v in theo.items()}
                branches+=1
    return count,branches

def tv_and_first_term():
    tests=0
    for q,e,n in [(2,1,1),(2,1,2),(2,2,1),(2,2,2),(3,1,1),(3,1,2)]:
        R,F=Ring(q,e),Ring(q,1)
        increments=Counter(gram([row],R,n) for row in product(R.E,repeat=n))
        target=list(pure_herm_set(R,n))
        num=len(target)
        leading=Fraction(0)
        for mu in target:
            c=n-rank_herm(tuple(map(R.red,mu)),F,n)
            leading += abs((-1)**(n-c)*q**c-Fraction(1,q**n))
        leading /= (2*(q+1)*num)
        counts={tuple(0 for _ in target[0]):1}
        N=1
        for m in range(1,n+8):
            new=Counter()
            for u,nu in counts.items():
                for v,nv in increments.items():
                    t=tuple(R.add(x,y) for x,y in zip(u,v))
                    new[t]+=nu*nv
            counts=new
            N*=len(R.E)**n
            assert counts.total()==N
            s=m-n
            if s>=1:
                tv=Fraction(sum(abs(counts.get(mu,0)*num-N) for mu in target),2*N*num)
                assert abs(tv-leading/Fraction(q**s)) <= Fraction(1,q**(2*s))
                tests+=1
    return tests

def strictness():
    for q in range(2,30):
        assert uprod(q,20)>1
        for j in range(1,21):
            assert (1+Fraction(1,q**(2*j-1)))*(1-Fraction(1,q**(2*j))) >1
    return 28*20

if __name__ == "__main__":
    print("PASS norm phases:",norm_histogram_check())
    print("PASS residue rank cells:",residue_rank_counts())
    print("PASS conditional Smith inputs/branches:",*reductions())
    print("PASS exact TV and paired unitary factors:",tv_and_first_term(),strictness())
