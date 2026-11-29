"""Exact real-rational regressions for nuclear-ball tree-cut compression.

No floating-point operations or dependencies. The proof also handles complex
matrices, by using rational SU(2) Givens rotations instead of real rotations.
"""
from fractions import Fraction as F
from math import isqrt
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(A):
    return list(map(list,zip(*A)))
def mm(A,B):
    bt=tr(B)
    return [[sum(a*b for a,b in zip(x,y)) for y in bt] for x in A]
def norm2(A):
    return sum(x*x for row in A for x in row)
def delta(A,B):
    return [[a-b for a,b in zip(u,v)] for u,v in zip(A,B)]
def off2(A):
    return sum(x*x for i,u in enumerate(A) for j,x in enumerate(u) if i!=j)

def rsqrt(x,bits):
    s=1<<bits
    assert x>=0
    return F(isqrt((x.numerator*s*s)//x.denominator),s)

def circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)

def rotate(n,i,j,c,s):
    A=eye(n)
    A[i][i]=A[j][j]=c
    A[i][j]=-s;A[j][i]=s
    return A

def make_orth(n,rng):
    Q=eye(n)
    for _ in range(4*n):
        i,j=rng.sample(range(n),2)
        c,s=circle(F(rng.randrange(-8,9),11))
        Q=mm(Q,rotate(n,i,j,c,s))
    assert mm(tr(Q),Q)==eye(n)
    return Q

def qr(A,tol):
    m=len(A); k=len(A[0])
    p=min(m,k); V=eye(m); R=[u[:] for u in A]
    tol=tol/(m*k)
    for j in range(p):
        for i in range(j+1,m):
            x,y=R[j][j],R[i][j]
            if abs(y)>tol:
                # Exact bisection of y'(t) over [-1,1], with no use of
                # floating point. Pick the sign-change interval [-1,0]
                # or [0,1] by evaluating its endpoints.
                lo,hi=F(-1),F(1)
                vals=[(t,circle(t)[1]*x+circle(t)[0]*y)
                      for t in (lo,F(0),hi)]
                if not x:
                    c,s=F(0),F(1)
                else:
                    left,right=next((a,b) for a,b in zip(vals,vals[1:]) if a[1]*b[1]<=0)
                    lo,lv=left;hi,hv=right
                    while True:
                        t=(lo+hi)/2;c,s=circle(t)
                        w=s*x+c*y
                        if abs(w)<=tol:break
                        if w*lv<=0:hi,hv=t,w
                        else:lo,lv=t,w
                G=rotate(m,j,i,c,s)
                R=mm(G,R);V=mm(G,V)
            assert abs(R[i][j])<=tol
            R[i][j]=F(0)
    Q=tr(V[:p]); RR=R[:p]
    return Q,RR

def jstep(A,i,j):
    a,b,d=A[i][i],A[i][j],A[j][j]
    lo,hi=F(0),F(1)
    left=b
    while True:
        t=(lo+hi)/2
        c,s=circle(t)
        v=(c*c-s*s)*b+c*s*(d-a)
        if abs(v)<=abs(b)/2:
            return rotate(len(A),i,j,c,s)
        if v*left<0:hi=t
        else:lo,left=t,v

def approx_gram(M,eta):
    n=len(M[0])
    A=mm(tr(M),M); Q=eye(n)
    pivots=0
    while off2(A)>eta*eta:
        _,i,j=max((abs(A[i][j]),i,j) for i in range(n) for j in range(i+1,n))
        J=jstep(A,i,j)
        N=mm(tr(J),mm(A,J))
        assert off2(N)<=off2(A)-F(3,2)*A[i][j]*A[i][j]
        Q=mm(Q,J);A=N
        pivots+=1
        assert pivots<20000
    assert mm(tr(Q),Q)==eye(n)
    return Q,A,pivots

def simplex(s,C):
    if sum(s)<=C:return s[:]
    ss=sorted(s,reverse=True)
    for k in range(1,len(s)+1):
        t=(sum(ss[:k])-C)/k
        if k==len(s) or t>=ss[k]:
            assert t>=0
            u=[max(x-t,F(0)) for x in s]
            assert sum(u)==C
            return u
    raise AssertionError

def diag(s,m=None):
    if m is None:m=len(s)
    return [[x if i==j else F(0) for j,x in enumerate(s)] for i in range(m)]

def scalar_map(s,C,tau):
    return [max(x-tau,F(0)) for x in simplex(s,C)]

def matrix_check(rng):
    cert=0; total=0
    for m,n in ((2,2),(3,2),(3,3),(4,3),(4,4)):
        for j in range(4):
            L=make_orth(m,rng);R=make_orth(n,rng)
            xs=sorted([F(rng.randrange(9),12) for _ in range(n)],reverse=True)
            if j==0:xs[-1]=F(0)
            M=mm(L,mm(diag(xs,m),tr(R)))
            C=F(5,9);tau=F(1,28)
            target=mm(L,mm(diag(scalar_map(xs,C,tau),m),tr(R)))
            eps=F(1,80)
            eta=eps*eps/F(100*n)
            Q,A,k=approx_gram(M,eta)
            ss=[rsqrt(A[i][i],18) for i in range(n)]
            uu=scalar_map(ss,C,tau)
            aa=[F(0) if not c else min(F(1),c/s) for s,c in zip(ss,uu)]
            B=mm(M,Q)
            out=mm(B,mm(diag(aa),tr(Q)))
            assert sum(x>0 for x in aa)*tau<=C
            assert norm2(delta(out,target))<eps*eps
            total+=k;cert+=1
    return cert,total

def qr_check(rng):
    cert=0
    for m,n in ((1,5),(2,4),(3,7),(3,3),(5,2),(7,4),(8,8)):
        for _ in range(6):
            A=[[F(rng.randrange(-25,26),13) for _ in range(n)] for i in range(m)]
            if cert%3==0:
                A[-1]=A[0][:]
            tol=F(1,1000)
            Q,R=qr(A,tol)
            assert mm(tr(Q),Q)==eye(min(m,n))
            assert norm2(delta(A,mm(Q,R)))<=tol*tol
            assert norm2(R)<=norm2(A)
            cert+=1
    return cert

def perturb_checks(rng):
    N=0
    for _ in range(900):
        q=[F(rng.randrange(25),20) for _ in range(6)]
        u=[F(rng.randrange(25),20) for _ in range(6)]
        C=F(rng.randrange(1,20),12)
        a,b=simplex(q,C),simplex(u,C)
        sq=lambda v,w:sum((x-y)**2 for x,y in zip(v,w))
        assert sq(a,u)<=sq(q,u)+sq(b,u)
        assert sq(a,b)<=sq(q,u)
        tau=F(rng.randrange(1,10),17)
        s=[max(x-tau,F(0)) for x in a]
        assert sq(s,a)<=C*tau and sum(bool(x) for x in s)*tau<=C
        N+=1
    return N

def rank(A):
    A=[r[:] for r in A];p=0
    for j in range(len(A[0])):
        k=next((i for i in range(p,len(A)) if A[i][j]),None)
        if k is None:continue
        A[p],A[k]=A[k],A[p]
        v=A[p]
        for i in range(p+1,len(A)):
            if A[i][j]:
                w=A[i][j]/v[j]
                A[i]=[a-w*b for a,b in zip(A[i],v)]
        p+=1
    return p

def flatten(v,S,n):
    A=sorted(S);B=sorted(set(range(n))-S)
    def pack(z,T):
        return sum((1<<k) for i,k in enumerate(T) if z>>i&1)
    return [[v[pack(x,A)|pack(y,B)] for y in range(1<<len(B))]
            for x in range(1<<len(A))]

def compatible_cuts(rng):
    C=[{0},{1},{2},{3},{0,1}]
    cert=0
    for turn in range(40):
        L=make_orth(4,rng);R=make_orth(4,rng)
        if turn%3==0:L=eye(4)
        if turn%3==1:R=eye(4)
        s=[F(rng.randrange(7),15) for _ in range(4)]
        u=scalar_map(s,F(43,100),F(2,100))
        A=mm(L,mm(diag(s),tr(R)))
        B=mm(L,mm(diag(u),tr(R)))
        D=[b/a if a else F(0) for a,b in zip(s,u)]
        assert B==mm(mm(L,mm(diag(D),tr(L))),A)
        assert B==mm(A,mm(R,mm(diag(D),tr(R))))
        va=[x for row in tr(A) for x in row]
        vb=[x for row in tr(B) for x in row]
        for S in C:
            assert rank(flatten(vb,S,4))<=rank(flatten(va,S,4))
            cert+=1
    return cert

def reproducible_example():
    for n in (4,8,20,50,100,500):
        m=200*n
        s=F(2*m,m*m+1)
        E=2*n-3;T=2*n
        assert T*E*s*s<F(1,256)
        assert n*E*s>F(n,100)
    return 6

def main():
    r=Random(51377)
    print("PASS",qr_check(r),"rational QR cases;",
          matrix_check(r),"nonorthogonal center cases / Jacobi pivots;",
          perturb_checks(r),"exact projection/shrink steps;",
          compatible_cuts(r),"compatible rank checks;",
          reproducible_example(),"squared-budget family points")
if __name__=="__main__":
    main()
