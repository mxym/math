"""Exact reflection contact-basis compiler, real computational/X product projectors."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

# Product vector is four masks: |0>, |1>, (|0>+|1>), (|0>-|1>).
# The same tuple can describe a partial projector; missing mask bits mean I.


def bit_masks(types):
    M=[0]*4
    for i,t in enumerate(types):
        if 0<=t<4:
            M[t]|=1<<i
    return tuple(M)


def occupied(P):
    return P[0]|P[1]|P[2]|P[3]


def dot(P,Q):
    a,b,c,d=P
    e,f,g,h=Q
    if a&f or b&e or c&h or d&g:
        return 0
    sign=-1 if ((b&h).bit_count()+(d&f).bit_count())&1 else 1
    return sign<<( (c&g).bit_count()+(d&h).bit_count() )


def qrank(n,P,Q):
    if not dot(P,Q):
        return 0
    return 1<<(n-(occupied(P)|occupied(Q)).bit_count())


def scheme_size(n,Ps):
    return len(Ps)+sum(qrank(n,P,Q) for Q,P in combinations(Ps,2))


def bits(x):
    while x:
        b=x&-x
        yield b
        x^=b


def under(P,Q):
    """Partial product direction inside ran(PQ), after checking rank > 0."""
    rest=~occupied(P)
    return tuple(a|(b&rest) for a,b in zip(P,Q))


def product_basis(P,n):
    free=((1<<n)-1)^occupied(P)
    if not free:
        yield P
        return
    loc=list(bits(free))
    for j in range(1<<len(loc)):
        one=sum(x for bit,x in enumerate(loc) if j>>bit&1)
        yield (P[0]|(free^one),P[1]|one,*P[2:])


def pauli(P,idx,label):
    a,b,c,d=P
    W=1<<idx
    if label=="Z":
        if b&W:return -1,P
        if (c|d)&W:return 1,(a,b,c^W,d^W)
        return 1,P
    if label=="X":
        if d&W:return -1,P
        if (a|b)&W:return 1,(a^W,b^W,c,d)
        return 1,P
    raise ValueError(label)


def quantum_bias(n,Ps,t,axis="Z",cap=None):
    """All-plus product input; state common normalization 2^(-n/2)."""
    C=scheme_size(n,Ps)
    if cap is not None and C>cap:
        return None
    W=[]
    seed=(0,0,(1<<n)-1,0)
    # dipole sums w_i=P_i(phi-2 sum_{j<i}w_j)
    for i,P in enumerate(Ps):
        assert sum(x.bit_count() for x in P)==occupied(P).bit_count()
        curr={}
        def add(B,c):
            if c:curr[B]=curr.get(B,0)+c
        numerator=dot(P,seed)
        if numerator:
            add(under(P,seed),F(numerator,dot(P,P)))
        for j,Q in enumerate(Ps[:i]):
            if not W[j] or not qrank(n,P,Q):
                continue
            for B in product_basis(under(P,Q),n):
                v=sum((c*dot(B,A) for A,c in W[j].items()),F(0))
                if v:
                    add(B,-2*v/dot(B,B))
        W.append({B:c for B,c in curr.items() if c})
    physical={seed:F(1)}
    for Q in W:
        for B,c in Q.items():
            physical[B]=physical.get(B,0)-2*c
    physical=[(B,c) for B,c in physical.items() if c]
    ACT=[(*pauli(B,t,axis),c) for B,c in physical]
    val=F(0);norm=F(0)
    for A,a in physical:
        val+=a*sum((c*s*dot(A,B) for s,B,c in ACT),F(0))
        norm+=a*sum((c*dot(A,B) for B,c in physical),F(0))
    assert norm==1<<n
    return val/(1<<n),len(physical)


def plain_reference(n,Ps,t,axis):
    assert n<=8
    def amp(P,x):
        if x&P[0] or x&P[1]!=P[1]:
            return 0
        return (-1)**(x&P[3]).bit_count()
    v=[F(1)]*(1<<n)
    for P in Ps:
        K=occupied(P);rank=dot(P,P)
        w={}
        for x,u in enumerate(v):
            a=amp(P,x)
            if a:
                f=x&~K
                w[f]=w.get(f,0)+a*u
        v=[u-F(2*amp(P,x)*w.get(x&~K,0),rank) for x,u in enumerate(v)]
    if axis=="Z":
        return sum((-1)**(i>>t&1)*x*x for i,x in enumerate(v))/(1<<n)
    return sum(x*v[i^(1<<t)] for i,x in enumerate(v))/(1<<n)


def high_rank_family(r):
    k=1<<r
    n=2*k+r+1
    t=n-1
    Ps=[]
    for j in range(k):
        p=[-1]*n
        q=[-1]*n
        for i in range(r):
            p[i]=j>>i&1
            q[i]=2+(j>>i&1)
        for i in range(k):
            p[r+i]=1 if i==j else 2
            q[r+k+i]=1 if i==j else 2
        p[t]=1
        q[t]=2
        Ps.extend((bit_masks(p),bit_masks(q)))
    assert all(occupied(P).bit_count()==r+k+1 for P in Ps)
    for i,P in enumerate(Ps):
        for j,Q in enumerate(Ps[:i]):
            assert qrank(n,P,Q)==int((i-j)&1)
    return n,Ps,t


def frozen_matchings(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        seen,Ms=set(),[]
        for _ in range(3):
            q=list(range(n));rng.shuffle(q)
            T=[tuple(q[i:i+3]) for i in range(0,n,3)]
            ed={tuple(sorted(e)) for t in T for e in combinations(t,2)}
            if ed&seen:break
            seen|=ed
            Ms.append(T)
        if len(Ms)==3:return Ms
    raise ValueError("generator exhausted")


def frozen(n,d):
    M=frozen_matchings(n)
    Ps=[]
    for j in range(d):
        for T in M[j%3]:
            p=[-1]*n
            for i in T:
                p[i]=1 if j%2==0 else 3
            Ps.append(bit_masks(p))
    return Ps


def verify():
    r=Random(2026120107)
    checks=0
    for n in range(3,8):
        for _ in range(8):
            Ps=[bit_masks([r.randrange(-1,4) for j in range(n)]) for i in range(9)]
            t=r.randrange(n)
            axis=r.choice(("Z","X"))
            assert quantum_bias(n,Ps,t,axis)[0]==plain_reference(n,Ps,t,axis)
            checks+=1
    n,Ps,t=high_rank_family(2)
    print("small structured",n,"C",scheme_size(n,Ps),
          "X",quantum_bias(n,Ps,t,"X"),"Z",quantum_bias(n,Ps,t,"Z"))
    for a,b in ((15,16),(18,10)):
        q=frozen(a,b)
        print("frozen",a,b,"C",scheme_size(a,q))
        assert quantum_bias(a,q,a//2,cap=1<<a) is None
    n,Ps,t=high_rank_family(5)
    O=quantum_bias(n,Ps,t,"X")
    print("70-wire genuine high-rank family",n,len(Ps),scheme_size(n,Ps),O)
    assert 0<O[0]<F(1,32)
    assert O[0]==F(
        3771016027251700037728694204835875368255827199468988425275268175283873139457065036423103081100301753221490701247,
        153914086704665934422965000391185991426092731525255651046673021110334850669910978950836977558144201721900890587136)
    assert quantum_bias(n,Ps[::2],t,"X")[0]==0
    assert quantum_bias(n,Ps[1::2],t,"X")[0]==1
    print("independent dense small controls",checks,"; frozen all-state evaluation forbidden")


if __name__=="__main__":
    verify()
