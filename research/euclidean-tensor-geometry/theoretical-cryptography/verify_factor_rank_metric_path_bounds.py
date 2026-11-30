"""Exact commutative rank-metric certificate for a signed path residual."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_fixed_affine_guard_search import affine, ix, mul, odd, out, rank
from verify_factor_physical_signed_cubic_telescope import average, xorf_int

def compose(A,B,n):
    U=cols(A,n)
    return sum(xorf_int(U[k] for k in ix(b))<<(n*i) for i,b in enumerate(cols(B,n)))

def cols(A,n):return [(A>>(n*i))&((1<<n)-1) for i in range(n)]
def rows(A,n):
    L=cols(A,n)
    return [sum(((b>>j)&1)<<i for i,b in enumerate(L)) for j in range(n)]
def mat(L,n):return sum(a<<(n*i) for i,a in enumerate(L))
def I(n):return mat([1<<i for i in range(n)],n)

def inv(A,n):
    R=rows(A,n)
    if rank(R)!=n:return None
    L=[affine(tuple((a,int(i==j)) for j,a in enumerate(R)),n)[0] for i in range(n)]
    B=mat(L,n)
    assert compose(A,B,n)==I(n)==compose(B,A,n)
    return B

def rem(a,B):
    for b in B:
        if a>>(b.bit_length()-1)&1:a^=b
    return a
def basis(L):
    B={}
    for a in L:
        while a and a.bit_length() in B:a^=B[a.bit_length()]
        if a:B[a.bit_length()]=a
    return [B[i] for i in sorted(B,reverse=True)]

def null_images(U,V):
    S=defaultdict(int)
    for i,b in enumerate(V):
        for j in ix(b):S[j]^=1<<i
    _,K=affine(tuple((i,0) for i in S.values()),len(U))
    return [xorf_int(U[i] for i in ix(b)) for b in K]

def readouts(C,k):
    # C maps selector ANF monomial masks to vector coefficient columns.
    NL=sorted(q for q,v in C.items() if q.bit_count()>=2 and v)
    idx={q:k+i for i,q in enumerate(NL)}
    for i in range(k):idx[1<<i]=i
    cols={q:v for q,v in C.items() if q and v}
    R=defaultdict(int)
    for q,a in cols.items():
        for b in ix(a):R[b]^=1<<idx[q]
    return [a for a in basis(R.values()) if not a>>k]

def algebra(A,n):
    for a,b in combinations(A,2):
        if compose(a,b,n)!=compose(b,a,n):return None
    B=basis([I(n)]+list(A))
    while True:
        C=basis(B+[compose(a,b,n) for a in A for b in B])
        if len(C)==len(B):break
        B=C
    idempotents=null_images(B,[compose(a,a,n)^a for a in B])
    P=[I(n)]
    for e in idempotents:
        Q=[]
        for p in P:
            l=compose(p,e,n)
            if l:Q.append(l)
            if p^l:Q.append(p^l)
        P=Q
    assert xorf_int(P)==I(n)
    assert all(compose(e,e,n)==e for e in P)
    nil=[]
    for a in B:
        for _ in range((n-1).bit_length()):
            a=compose(a,a,n)
        nil.append(a)
    K=null_images(B,nil)
    return P,K

def certificate(C,k,n,A0,S=None):
    z=inv(A0,n)
    if z is None:return None
    C={q:compose(z,v,n) for q,v in C.items() if q}
    D=algebra(list(C.values()),n)
    if D is None:return None
    P,K=D
    N=[];rest=[];read=[];labels=[]
    if S is None:S=[1<<i for i in range(k)]
    used=[]
    for e in P:
        n0=rank(cols(e,n))
        ki=basis(compose(e,a,n) for a in K)
        p0={q:rem(compose(e,a,n),ki) for q,a in C.items()}
        L=readouts(p0,k)
        kept=[]
        for a in L:
            q=sum(odd(a&b)<<i for i,b in enumerate(S))
            if rank(used+[q])>len(used):
                used.append(q);kept.append(a)
        N.append(n0);rest.append(len(kept));read.append(kept);labels.append(p0)
    assert sum(N)==n
    mu=F(1)
    for n0,r in zip(N,rest):
        v=F(2)**(-n0)
        mu*=v+(1-v)*F(2)**(-r)
    return mu,N,rest,read,labels

def eval_vec(P,z):
    return xorf_int(v for q,v in P.items() if q&z==q)
def fg(a,b,poly):
    t=0; n=poly.bit_length()-1
    while b:
        if b&1:t^=a
        b>>=1;a<<=1
        if a>>n:a^=poly
    return t
def blockmat(a,b,poly,nilpotent):
    n=poly.bit_length()-1
    A=[fg(a,1<<j,poly) for j in range(n)]
    if not nilpotent:return A
    return A+[(x<<n)^fg(b,1<<j,poly) for j,x in enumerate(A)]
def blocks(M):
    n=sum(len(a) for a in M)
    c=0;L=[]
    for a in M:
        L.extend(x<<c for x in a);c+=len(a)
    return mat(L,n)
def rand_inv(n,g):
    c=[1<<i for i in range(n)]
    for _ in range(5*n):
        i,j=g.sample(range(n),2)
        c[i]^=c[j]
    return mat(c,n)

def rank_ledger():
    g=Random(408);checks=0
    for ex in range(24):
        pol=(7,11,19,37)[ex%4]
        q=pol.bit_length()-1
        widths=(2,q,3);pols=(7,pol,11)
        thick=[ex%2==0,ex%3==0,ex%6==1]
        k=3+(ex%7)
        n=sum(d*(1+u) for d,u in zip(widths,thick))
        L,R=rand_inv(n,g),rand_inv(n,g)
        A0=compose(L,R,n)
        A={}
        for a in [1<<i for i in range(k)]+[(1<<i)|(1<<j)
                    for i,j in combinations(range(k),2) if g.randrange(8)==0]:
            U=[(g.randrange(1<<d),g.randrange(1<<d)) for d in widths]
            T=blocks([blockmat(r,s,v,t) for (r,s),v,t in zip(U,pols,thick)])
            A[a]=compose(compose(L,T,n),R,n)
        C=certificate(A,k,n,A0)
        assert C is not None
        mu,ns,rs,rs0,funs=C
        assert len(ns)<=len(widths)
        assert sum(ns)==n
        assert rank(sum(rs0,[]))==sum(rs)
        for _ in range(32):
            u,v=g.randrange(1<<k),g.randrange(1<<k)
            H=eval_vec(A,u)^eval_vec(A,v)
            z=rank(cols(H,n))
            counted=sum(w for w,f in zip(ns,funs) if eval_vec(f,u)!=eval_vec(f,v))
            assert z>=counted
            assert F(2)**(-z)<=F(2)**(-sum(w for w,ell in zip(ns,rs0) if
                                             any(odd(b&(u^v)) for b in ell)))
            checks+=1
    bad1=mat([0,1,0],3);bad2=mat([0,0,2],3)
    assert certificate({1:bad1,2:bad2},2,3,I(3)) is None
    return checks

def gram_entry(M,a,b,n):
    sol=affine(tuple((r,(a>>i)&1) for i,r in enumerate(rows(M,n))),n)
    if sol is None:return F(0)
    o,K=sol
    if any(odd(b&u) for u in K):return F(0)
    return (-1 if odd(b&o) else 1)*F(2)**(len(K)-n)

def gram_trials():
    rng=Random(982);N=0;truth=0
    for z in range(32):
        n=4;k=2+z%4
        A0=I(n);A={}
        for a in [1<<j for j in range(k)]+[(1<<i)|(1<<j)
                for i,j in combinations(range(k),2) if rng.randrange(4)==0]:
            x,y=rng.randrange(4),rng.randrange(4)
            A[a]=blocks([blockmat(x,0,7,False),blockmat(y,0,7,False)])
        W=[(rng.randrange(1,1<<k),rng.randrange(2)) for _ in range(z%3)]
        T=affine(tuple(W),k)
        if T is None:continue
        o,S=T
        cert=certificate(A,k,n,A0,S)
        mu,ds,rs,rl,LB=cert
        r=len(S);rho=F(2)**(r-k)
        weights={o^xorf_int(S[j] for j in ix(j0)):F(rng.randrange(-4,5),4)
                 for j0 in range(1<<r)}
        targets=list(weights)
        vlist={t:(eval_vec(A,t),rng.randrange(1<<n),rng.randrange(1<<n)) for t in targets}
        l2=F(0)
        for t,v in vlist.items():
            kernel=F(0);actual=F(0)
            for u,w in vlist.items():
                v0,v1,v2=(a^b for a,b in zip(v,w))
                f=gram_entry(v0,v1,v2,n)
                actual+=abs(f)
                l2+=weights[t]*weights[u]*f
                q=sum(d for d,B in zip(ds,rl) if any(odd(l&(t^u)) for l in B))
                kernel+=F(2)**(-q)
            assert kernel/(1<<k)==rho*mu
            assert actual<=kernel
        l2/=1<<(2*k)
        mean2=sum(w*w for w in weights.values())/(1<<k)
        assert 0<=l2<=rho*mu*mean2
        if z%4==0:
            direct=F(0)
            for a in range(1<<n):
                for b in range(1<<n):
                    def sign(v):
                        M,x,y=v
                        Mb=xorf_int(cols(M,n)[j] for j in ix(b))
                        return 1-2*(odd(a&Mb)^odd(a&x)^odd(b&y))
                    direct+=sum(w*sign(vlist[t]) for t,w in weights.items())**2
            assert direct/(1<<(2*n+2*k))==l2
            truth+=1
        N+=1
    return N,truth

def physical_field(k,poly,w,brute):
    p=3*k; d=2*w;n=p+d
    assert k%2==0 and not w%2 and w>=2
    R={1<<i:mat(blockmat(1<<i,0,poly,False),k) for i in range(k)}
    tol=certificate(R,k,k,I(k))
    mu,ns,r,_,_=tol
    assert ns==[k] and r==[k] and mu==F(2)**(-k)*(2-F(2)**(-k))
    Zs=[]
    for i in range(k):
        C=cols(R[1<<i],k)
        Zs.append({(1<<(k+a))|(1<<(2*k+b))
                   for b,r in enumerate(C) for a in ix(r)})
    P=set()
    for i,Z in enumerate(Zs):
        P^={a|(1<<i) for a in Z}
    for i in range(0,k,2):
        P^=mul(Zs[i],Zs[i+1])
        P.symmetric_difference_update({(1<<i)|(1<<(i+1))})
    # Actual four-H work: A=I+ t-controlled upper offdiagonal translations.
    j0=w//2
    P^={(1<<(p+i))|(1<<(p+w+i)) for i in range(w)}
    P^={(1<<(i%k))|(1<<(p+i))|(1<<(p+w+j0+i)) for i in range(j0)}
    P^={1<<(p+j0),1<<(p+w),1}  # characters, and cancel Gaussian sign t_0.
    ans=F(2)**(-(k//2))
    if brute:
        assert (1<<w)*average(P,n)==ans
    return (k,w,mu,ans)

def xorpoly(L):
    Q=set()
    for P in L:Q^=P
    return Q

def inverse_phase(P,k,ny,d,G):
    shift=k+ny;M=(1<<shift)-1;T=(1<<k)-1
    A=[[set() for j in range(d)] for i in range(d)]
    L=[set() for i in range(d)]
    C=set()
    for q in P:
        a,b=q&M,q>>shift
        if b==0:C.add(a)
        elif b.bit_count()==1:
            if (a>>k).bit_count()>1:return None
            L[b.bit_length()-1].add(a)
        elif b.bit_count()==2:
            if a>>k:return None
            i,j=ix(b)
            A[i][j].add(a);A[j][i].add(a)
        else:return None
    if any(q&~T for row in G for cell in row for q in cell):return None
    for i in range(d):
        for j in range(d):
            if xorpoly(mul(a,b[j]) for a,b in zip(A[i],G))!=({0} if i==j else set()):
                return None
    X=[xorpoly(mul(a,b) for a,b in zip(r,L)) for r in G]
    C^=xorpoly(mul(A[i][j],mul(X[i],X[j])) for i,j in combinations(range(d),2))
    return C

def field_cross(P,k,n):
    # All public variables available, first n L, next n R.
    R=defaultdict(int);Q=(1<<n)-1
    pure=set()
    for q in P:
        t,y=q&((1<<k)-1),q>>k
        if not t:pure.add(y);continue
        if y.bit_count()<=1:continue
        if y.bit_count()!=2 or not(y&Q and y>>n):return None
        a,b=ix(y)
        R[t]^=1<<(a+n*(b-n))
    return dict(R),pure

def physical_schur(k,poly,brute):
    n=3*k;d=2*k;N=n+d
    A=[mat(blockmat(1<<i,0,poly,False),k) for i in range(k)]
    W=[];Y=[]
    for i,M in enumerate(A):
        Z=set()
        for j,b in enumerate(cols(M,k)):
            for r in ix(b):
                Z.add((1<<(k+r))|(1<<(2*k+j)))
                W.append((1<<i)|(1<<(2*k+j))|(1<<(n+k+r)))
        Y.append(Z)
    hh=xorpoly(mul(Y[i],Y[i+1]) for i in range(0,k,2))
    bb={(1<<i)|(1<<(i+1)) for i in range(0,k,2)}
    geom={(1<<(n+i))|(1<<(n+k+i)) for i in range(k)}
    aleft={(1<<(k+i))|(1<<(n+i)) for i in range(k)}
    raw=geom^aleft^set(W)
    # k need not be a power of two: pair halves by modular offset.
    G=[[{0} if (i+k)%d==j else set() for j in range(d)] for i in range(d)]
    assert field_cross(hh^bb,k,k)[0]=={}
    s=inverse_phase(raw^hh^bb,k,2*k,d,G)
    assert s is not None
    B,H=field_cross(s,k,k)
    assert B=={1<<i:r for i,r in enumerate(A)}
    mu=certificate(B,k,k,I(k))[0]
    assert mu==F(2)**(-k)*(2-F(2)**(-k))
    p0=s^hh^bb
    assert inverse_phase(raw^p0,k,2*k,d,G)==set()
    prob=F(2)**(-(k//2))
    if brute:
        assert (1<<k)*average(raw^hh^bb,N)==prob
        assert (1<<k)*average(raw^p0,N)==1
    return k,mu,prob

def schur_trials():
    rng=Random(331)
    N=0
    for z in range(42):
        k=1+z%3;d=4;ny=1+z%2;sh=k+ny
        C=1<<(z%k)
        P={(1<<(sh+i))|(1<<(sh+2+i)) for i in range(2)}
        P^={C|(1<<sh)|(1<<(sh+3))}
        ph=set()
        for i in range(d):
            for a in range(1<<sh):
                if a.bit_count()<=2 and (a>>k).bit_count()<=1 and rng.randrange(7)==0:
                    ph.add(a|(1<<(sh+i)))
        P^=ph
        G=[[set() for i in range(d)] for j in range(d)]
        for i in range(2):G[i][i+2]=G[i+2][i]={0}
        G[2][1]=G[1][2]={C}
        residual=inverse_phase(P,k,ny,d,G)
        assert residual is not None
        assert inverse_phase(P,k,ny,d,[[set() for i in range(d)] for j in range(d)]) is None
        for q in range(1<<sh):
            sign=sum(1-2*out(P,q|(x<<sh)) for x in range(1<<d))
            assert sign==(1<<(d//2))*(1-2*out(residual,q))
            N+=1
    return N

if __name__=="__main__":
    assert rank_ledger()==768
    assert gram_trials()==(32,8)
    assert schur_trials()==588
    print("768 rank, 32 affine weighted Gram, eight direct Gram and 588 Schur checks: PASS",flush=True)
    A=[physical_field(k,g,w,b) for k,g,w,b in
       [(2,7,4,True),(4,19,2,True),(6,67,10,False),(8,283,24,False)]]
    B=[physical_schur(k,g,b) for k,g,b in
       [(2,7,True),(4,19,True),(6,67,False),(8,283,False)]]
    assert [(k,mu,ans) for k,w,mu,ans in A]==B
    print("physical field and paid Schur/cancellation series:",A,B,flush=True)
    print("rank-metric path remainder certificate: exact PASS")
