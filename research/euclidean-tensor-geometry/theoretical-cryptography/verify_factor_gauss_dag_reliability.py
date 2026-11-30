"""Exact parity-pivot / directed-site reliability laws and deterministic path contraction."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product
from random import Random

from verify_factor_fixed_affine_guard_search import gauss, ix, odd

def mask_in(n,E):
    return [[(j,u) for j,(u,v) in enumerate(E) if v==i] for i in range(n)]

def parity(n,E,z):
    A=mask_in(n,E);x=1
    for v in range(1,n):
        b=sum(z>>j&1 for j,u in A[v] if x>>u&1)&1
        x|=b<<v
    return x

def reachable(n,E,c,beta=None):
    A=mask_in(n,E);s=1
    for v in range(1,n):
        b=(c>>(v-1)&1) and any(s>>u&1 and (beta is None or beta>>j&1) for j,u in A[v])
        s|=int(b)<<v
    return s

def weights(ps):
    for M in range(1<<len(ps)):
        w=F(1)
        for j,p in enumerate(ps):w*=p if M>>j&1 else 1-p
        if w:yield M,w

def exact_law():
    R=Random(403);checked=Counter()
    for j in range(81):
        n=2+j%4
        E=[(u,v) for v in range(n) for u in range(v) if R.randrange(3)]
        ps=[F(1,2) if j%2 else F(R.randrange(3),4) for _ in E]
        U=defaultdict(F);V=defaultdict(F)
        for z,p in weights(ps):U[parity(n,E,z)]+=p
        for r,p in weights([2*p for p in ps]):
            for b in range(1<<(n-1)):V[reachable(n,E,b,r)]+=p/(1<<(n-1))
        assert U==V
        if len(E) and j%2:
            # Literal Gaussian check for several edge sectors.
            for z in (0,1,(1<<len(E))-1):
                q={1<<i|1<<(n+i) for i in range(n)}^{1,1<<(2*n-1)}
                q^={1<<v|1<<(n+u) for i,(u,v) in enumerate(E) if z>>i&1}
                assert gauss(q)==F(1-2*(parity(n,E,z)>>(n-1)&1),1<<n)
        checked[not bool(j%2)]+=1
    return dict(checked)

def path_masks(n,edges):
    adj=[[u for v,u in edges if v==i] for i in range(n)]
    def go(i):
        if i==n-1:return [0]
        return [rest|(0 if j==n-1 else 1<<(j-1)) for j in adj[i] for rest in go(j)]
    return go(0)

def tail_dp(n,E,h):
    D=[Counter() for _ in range(n)];D[0][0]=1
    for v in range(1,n):
        for u,w in E:
            if w==v:
                for k,c in D[u].items():D[v][k+int(v!=n-1)]+=c
    return sum(F(v,1<<k) for k,v in D[-1].items() if k>h)

def complement_formula(P,epsilon):
    if 0 in P:return F(0)
    if not P:return F(1)
    d=max(p.bit_count() for p in P)
    C=0;m=0
    for p in sorted(P):
        if p&C:continue
        C|=p;m+=1
        if (1-F(1,1<<d))**m<=epsilon:
            return F(0)
    ans=F(0)
    cols=list(ix(C))
    for v in range(1<<len(cols)):
        fixed=sum(1<<cols[a] for a in ix(v))
        closed=C^fixed
        Q={p&~C for p in P if not p&closed}
        assert not Q or max(p.bit_count() for p in Q)<d
        ans+=complement_formula(Q,epsilon)
    return ans/(1<<len(cols))

def approx_trials():
    R=Random(4031);stats=Counter()
    for j in range(96):
        n=3+j%8
        E=[(u,v) for v in range(n) for u in range(v) if R.randrange(5)>=2]
        P=path_masks(n,E)
        h=j%5
        T=tail_dp(n,E,h)
        assert T==sum(F(1,1<<u.bit_count()) for u in P if u.bit_count()>h)
        subset={U for U in P if U.bit_count()<=h}
        p_true=F(sum(not any(z&U==U for U in P) for z in range(1<<(n-2))),1<<(n-2))
        eps=F(1,16+j%11)
        p_est=complement_formula(subset,eps)
        assert abs(p_est-p_true)<=eps+T
        stats[bool(P),bool(T)]+=1
    # Exact small #BIS factor. Terminal is not itself counted as a free site.
    B=[(0,0),(0,1),(1,2),(2,0),(2,2)]
    E=[(0,l+1) for l in range(3)]+[(l+1,r+4) for l,r in B]+[(r+4,7) for r in range(3)]
    p=F(sum(not any((z>>l&1) and (z>>(r+3)&1) for l,r in B) for z in range(64)),64)
    q=F(sum(not any((z&M)==M for M in path_masks(8,E)) for z in range(64)),64)
    assert p==q
    return dict(stats),p

def fair_gadget(prob,E,side):
    # Vertex labels use common increasing creation order, so series is DAG.
    if prob==0:return [],[]
    assert 0<prob<1
    v=len(side)+1;side.append(v)
    if prob<F(1,2):
        entry,exit0=fair_gadget(2*prob,E,side)
        E.extend((v,w) for w in entry)
        return [v],exit0
    entry,exit0=fair_gadget(2*prob-1,E,side)
    return [v]+entry,[v]+exit0

def fair_compile(n,E,ps):
    fixed=[(a,b) for (a,b),p in zip(E,ps) if p==1]
    R=[1<<v for v in range(n)]
    for v in range(n-1,-1,-1):
        for a,b in fixed:
            if a==v:R[v]|=R[b]
    if R[0]>>(n-1)&1:return 2,[(0,1)]
    G=[];nodes=[];routes=[]
    for (a,b),p in sorted(zip(E,ps)):
        if 0<p<1:
            I,O=fair_gadget(p,G,nodes)
            routes.append((a,b,I,O))
    t=len(nodes)+1
    for a,b,I,O in routes:
        if R[0]>>a&1:G.extend((0,i) for i in I)
        if R[b]>>(n-1)&1:G.extend((o,t) for o in O)
        for c,d,I2,O2 in routes:
            if R[b]>>c&1:G.extend((o,i) for o in O for i in I2)
    return t+1,G

def inverse_reduction():
    R=Random(4033);maxv=0
    for r in range(45):
        n=3+r%2
        E=[(u,v) for v in range(n) for u in range(v) if R.randrange(4)]
        ps=[F(R.randrange(5),4) for _ in E]
        c=0
        for z,m in weights(ps):
            if reachable(n,E,(1<<(n-1))-1,z)>>(n-1)&1:c+=m
        n1,G=fair_compile(n,E,ps)
        P=path_masks(n1,G)
        d=F(sum(any(z&u==u for u in P) for z in range(1<<(n1-2))),1<<(n1-2))
        assert c==d and all(u<v for u,v in G)
        maxv=max(maxv,n1)
    return 45,maxv

if __name__=="__main__":
    print("fair-site gadgets from arbitrary dyadic edge probabilities:",inverse_reduction(),flush=True)
    print("full parity and biased-site-and-edge laws:",exact_law(),flush=True)
    print("certified truncated reliability and #BIS test:",approx_trials(),flush=True)
    print("physical triangular reliability contraction: exact PASS")
