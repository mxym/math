"""Output-only invariant quotients and last-reset physical signed cells."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random

from verify_factor_fixed_affine_guard_search import affine,delta,echelon,ix,odd,out,rank,space

def masks(n,d):
    return [sum(1<<i for i in C) for k in range(d+1) for C in combinations(range(n),k)]

def xor(S):
    r=0
    for x in S:r^=x
    return r

def apply(B,x):
    return xor(B[i] for i in ix(x))

def fresh(n,d,rng):
    return {a for a in masks(n,d) if rng.randrange(4)==0}

def period_basis(P,nz,nx):
    B=[1<<(nz+i) for i in range(nx)]
    for d in range(max((x.bit_count() for x in P),default=0)-1,-1,-1):
        eq=defaultdict(int)
        for i,v in enumerate(B):
            dp=delta(P,v)
            assert all(p.bit_count()<=d for p in dp)
            for p in dp:
                if p.bit_count()==d:eq[p]^=1<<i
        _,Q=affine(tuple((u,0) for u in eq.values()),len(B))
        B=[apply(B,q) for q in Q]
    return tuple(B)

def rowact(v,A):
    return sum(odd(x&v)<<i for i,x in enumerate(A))

def obs(L,coeffs):
    W=echelon(L)
    while True:
        V=echelon(list(W)+[rowact(w,A) for w in W for A in coeffs])
        if len(V)==len(W):return W
        W=V

def solve(A,b,p,deg):
    S=masks(p,deg);N=len(S);rows=defaultdict(int)
    for i,row in enumerate(A):
        for j,P in enumerate(row):
            for l,e in enumerate(S):
                for a in P:rows[i,e|a]^=1<<(j*N+l)
    rhs={(i,k) for i,P in enumerate(b) for k in P}
    ans=affine(tuple((rows[u],int(u in rhs)) for u in (set(rows)|rhs)),len(A[0])*N)
    if ans is None:return None
    t,V=ans
    return [{u for i,u in enumerate(S) if t>>(j*N+i)&1} for j in range(len(A[0]))]

def period_trials():
    R=Random(400)
    size=Counter()
    for j in range(81):
        p=1+j%3;n=1+(j//3)%4
        P=fresh(n+p,min(n+p,4),R)
        got=set(space(period_basis(P,p,n)))
        want={t<<p for t in range(1<<n)
              if all(out(P,w)==out(P,w^(t<<p)) for w in range(1<<(n+p)))}
        assert got==want
        size[len(got).bit_length()-1]+=1
    return dict(sorted(size.items()))

def pivot_trials():
    N=[]
    for m in range(2,9):
        qdim=m
        p=m # m-1 switches and 1 exposed tau
        I=[1<<i for i in range(2*m)]
        coeffs=[I]
        for j in range(m-1):
            I0=[0]*(2*m)
            I0[j]=1<<(j+1);I0[j+m]=1<<(j+m+1)
            coeffs.append(I0)
        L=(1<<(m-1))|(1<<(2*m-1))
        W=obs([L],coeffs)
        assert set(W)=={(1<<j)|(1<<(j+m)) for j in range(m)}
        T=[[({0} if i==j else set())|({1<<j} if i==j+1 else set())
              for j in range(m)] for i in range(m)]
        A=[[T[i%m][j%m] if i//m==j//m else set() for j in range(2*m)] for i in range(2*m)]
        b=[{0} if i in (0,m) else {1<<(m-1)} if i==2*m-1 else set() for i in range(2*m)]
        bq=[set() for i in range(m-1)]+[{1<<(m-1)}]
        assert solve(T,bq,p,0) is None and solve(T,bq,p,1)==bq
        d=m-2
        if m<=5:
            AT=[list(r) for r in zip(*A)]
            target=[{0} if L>>i&1 else set() for i in range(2*m)]
            assert solve(A,b,p,d) is None and solve(AT,target,p,d) is None
        for z in range(1<<p):
            want=[int((z&((1<<i)-1))==((1<<i)-1)) for i in range(m)]
            x=want+[v^int(i==m-1)*(z>>(m-1)&1) for i,v in enumerate(want)]
            assert all(xor(out(P,z)&v for P,v in zip(row,x))==out(q,z) for row,q in zip(A,b))
            assert x[m-1]^x[-1]==z>>(m-1)&1
        N.append((m,len(W),m-1))
    return N

def linear(P):
    return xor(u for u in P if u)

def reset_trials():
    R=Random(4001);res=[]
    for j in range(84):
        p=1+j%5;N=1+(j%11)
        A=[fresh(p,1,R) for _ in range(N)]
        B=[fresh(p,2,R) for _ in range(N)]
        D=fresh(p,2,R);Fphase=fresh(p+1,3,R)
        signed=0
        words=Counter()
        for z in range(1<<p):
            state=out(D,z)
            for a,b in zip(A,B):state=(out(a,z)&state)^out(b,z)
            signed+=1-2*out(Fphase,z|(state<<p))
        check=F(0);cells=0
        for last in range(-1,N):
            eq=[(linear(A[i]),1^int(0 in A[i])) for i in range(last+1,N)]
            if last>=0:eq.append((linear(A[last]),int(0 in A[last])))
            S=affine(tuple(eq),p)
            if S is None:continue
            off,Q=S
            U=D.copy() if last<0 else set()
            for i in range(max(0,last),N):U^=B[i]
            V=0
            for v in space(Q):
                z=off^v
                words[z]+=1
                V+=1-2*out(Fphase,z|(out(U,z)<<p))
            assert len(Q)==p-rank([a for a,b in eq])
            check+=F(V,1<<p);cells+=1
        assert words==Counter({i:1 for i in range(1<<p)})
        assert F(signed,1<<p)==check
        res.append(cells)
    return len(res),sum(res)

def physical_one():
    # Two genuine two-wire return blocks with independent exposed tau,s.
    totals=[]
    for theta in (0,1):
        v=0
        for a in range(16):
            for b in range(16):
                for w in range(4):
                    phase=odd(a&b)
                    for j in (0,2):
                        phase^=(a>>j&1)*(a>>(j+1)&1)^(b>>j&1)*(b>>(j+1)&1)
                    phase^=theta*(w&1)*(a>>1&1)
                    v+=1-2*phase
        A=F(4*v,1024)
        assert A==(F(1,2)**theta)
        totals.append((A,A*A))
    return totals

if __name__=="__main__":
    print("exact period-space truth comparisons:",period_trials(),flush=True)
    print("observable chain quotients and true latent degrees:",pivot_trials(),flush=True)
    print("correlated affine last-reset signed cells:",reset_trials(),flush=True)
    print("original physical amplitude and all-zero probability:",physical_one(),flush=True)
    print("observable-only pivot contraction: exact PASS")
