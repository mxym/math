"""Replay sharp six-column contacts against literal masks and exact sums."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def fixture_formula(q,L):
    powq=[q**k for k in range(3*L+1)]
    norm=powq[3*L]-powq[3*L-3]
    def root(b):
        return powq[3*L-2*b]-powq[3*L-1-2*max(1,b)]
    def leaf(b):
        if b>=L: return norm
        return (powq[2*L]-powq[2*L-2])*powq[b]
    def child(b,S,T):
        w=L-b
        z=max(S,T,w)
        if not b:
            a=z+S+T
            c=max(z,1)+max(1,S)+max(1,T)
        else:
            a=z+max(S,T)+max(min(S,T)-b,0)
            s=max(S,1)
            c=max(z,1)+max(s,T)+max(1,min(s,T)-b)
        return powq[3*L-a]-powq[3*L-c]
    ans=0
    leaves=[leaf(b) for b in range(L+1)]
    for b in range(L+1):
        mass=root(b)-(root(b+1) if b<L else 0)
        h=[[child(b,s,t) for t in range(L+1)]+[0] for s in range(L+1)]
        h.append([0]*(L+2))
        count=0
        for s,t in product(range(L+1),repeat=2):
            coord=h[s][t]-h[s+1][t]-h[s][t+1]+h[s+1][t+1]
            assert coord>=0
            count+=coord*leaves[s]*leaves[t]
        ans+=mass*leaves[b]*count
    return F(ans,norm**5)


class LiteralRing:
    def __init__(self,p,L,equal):
        self.p,self.L,self.m,self.equal=p,L,p**L,equal
        self.units=[i for i in range(1,self.m) if i%p]
        self.prim=[a for a in product(range(self.m),repeat=3) if any(i%p for i in a)]
    def add(self,x,y):
        if not self.equal: return (x+y)%self.m
        p=self.p
        return sum((x//p**i+y//p**i)%p*p**i for i in range(self.L))
    def scale(self,k,x):
        if not self.equal: return k*x%self.m
        p=self.p
        return sum(k*(x//p**i)%p*p**i for i in range(self.L))
    def mul(self,x,y):
        if not self.equal: return x*y%self.m
        p=self.p
        z=[0]*self.L
        for i in range(self.L):
            for j in range(self.L-i):
                z[i+j]+=(x//p**i%p)*(y//p**j%p)
        return sum(v%p*p**i for i,v in enumerate(z))
    def v(self,a):
        if not a: return self.L
        z=0
        while a%self.p==0: a//=self.p; z+=1
        return z
    def cross(self,U,V):
        X,Y,Z=U; a,b,c=V
        def minor(x,y,u,v):
            return self.add(self.mul(x,v),self.scale(-1,self.mul(y,u)))
        return minor(Y,Z,b,c),minor(Z,X,c,a),minor(X,Y,a,b)
    def w2(self,U,V):
        return min(self.v(a) for a in self.cross(U,V))
    def det(self,U,V,W):
        x,y,z=[self.mul(a,b) for a,b in zip(self.cross(U,V),W)]
        return self.add(self.add(x,y),z)


def fixture_ring(R):
    # Enumerate actual root-child vectors and complementary determinants,
    # and enumerate actual choices of a leaf for each normalized edge.
    p,L=R.p,R.L
    U=(1,0,0)
    edge=[(0,1,0)]+[(1,p**b%R.m,0) for b in range(1,L+1)]
    leaf=[sum(not R.det(U,V,W) for W in R.prim) for V in edge]
    h=[0]*(L+1)
    for V in R.prim: h[R.w2(U,V)]+=1
    ans=0
    for b,V in enumerate(edge):
        C=0
        for W in R.prim:
            if R.det(U,V,W): continue
            C+=leaf[R.w2(U,W)]*leaf[R.w2(V,W)]
        ans+=h[b]*leaf[b]*C
    return F(ans,len(R.prim)**5)


def whole_fixture_F2():
    R=LiteralRing(2,1,True)
    T=((0,1,2),(0,1,3),(1,2,4),(0,2,5))
    tab={x:not R.det(*x) for x in product(R.prim,repeat=3)}
    good=sum(all(tab[tuple(V[i] for i in e)] for e in T)
             for V in product(R.prim,repeat=6))
    return good,len(R.prim)**6


def check_fixture():
    g,n=whole_fixture_F2()
    assert F(g,n)==fixture_formula(2,1)
    comparisons=scale=0
    for q,L in ((2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3)):
        for equal in (False,True):
            assert fixture_ring(LiteralRing(q,L,equal))==fixture_formula(q,L)
            comparisons+=1
    for q,L in product((2,3,5,8),range(1,26)):
        P=fixture_formula(q,L)
        v=P*q**(3*L+(L+1)//2)
        assert F(1,100)<=v<=F(100)
        scale+=1
    # The printed two-dimensional bound, optimized independently.
    checks=0
    for L in range(1,101):
        E=lambda a,b: 2*b+a+max(a,L-b)+max(0,L-b)+2*max(0,L-a)
        assert min(E(a,b) for b in range(2*L+1) for a in range(b+1))==3*L+(L+1)//2
        checks+=1
    return n,g,comparisons,scale,checks


def half_integral():
    rng=Random(82919)
    good=total=0
    for k in range(1,7):
        def row(i,j=None,s=1,x=0):
            a=[F(0)]*(k+1)
            a[i]=F(1)
            if j is not None: a[j]=F(s)
            a[-1]=F(x)
            return a
        equations=[row(i,x=x) for i in range(k) for x in (0,1)]
        for i,j in combinations(range(k),2):
            equations.extend([row(i,j,-1),row(i,j,1,1)])
        for _ in range(512):
            A=[a[:] for a in rng.sample(equations,k)]
            total+=1
            for i in range(k):
                z=next((j for j in range(i,k) if A[j][i]),None)
                if z is None: break
                A[i],A[z]=A[z],A[i]
                u=A[i][i]; A[i]=[v/u for v in A[i]]
                for j in range(k):
                    if j!=i:
                        u=A[j][i]; A[j]=[x-u*y for x,y in zip(A[j],A[i])]
            else:
                assert all(r[-1] in (0,F(1,2),1) for r in A)
                good+=1
    return total,good


if __name__=="__main__":
    print("All F2 six-tuples / successes / ring comparisons / scaled tails / cost minima:", *check_fixture())
    print("Active systems / exact half-integral full-rank systems:", *half_integral())
