#!/usr/bin/env python3
from fractions import Fraction as F
from functools import lru_cache
from random import Random
from verify_factor_central_pauli_readout import bdot, construct, coord, dense, ids, inter, solve, sp, span, symp, xor_all

if not __debug__:
    raise RuntimeError("Run without -O.")

def elim(L):
    R={}
    for u,p in L:
        for k in sorted(R,reverse=True):
            if u>>k&1:
                v,r=R[k];u^=v;p^=r
        if u:
            R[u.bit_length()-1]=(u,p)
        else:
            assert p==0
    Q={}
    for k in sorted(R):
        x,h=R[k]
        for t in reversed(Q):
            v,p=Q[t]
            if x>>t&1:
                x^=v;h^=p
        Q[k]=(x,h)
    return tuple(Q[k] for k in reversed(Q))

def rem(u,W):
    b=0
    for v,p in W:
        if u>>(v.bit_length()-1)&1:
            u^=v;b^=p
    return u,b

@lru_cache(None)
def canonical(a,L):
    W=elim(L)
    b,p=rem(a,W)
    return (b,W),(-1 if p else 1)

@lru_cache(None)
def project(A,typ,w,e):
    a,W=A
    if typ=='X':
        u,p=rem(w,W)
        if not u:
            return (A,F(1)) if p==e else (None,F(0))
        B,h=canonical(a,W+((w,e),))
        return B,F(h,2)
    r=next((i for i,(u,p) in enumerate(W) if bdot(u,w)),None)
    b=bdot(a,w)
    if r is None:
        return (A,F(1)) if b==e else (None,F(0))
    x,p=W[r]
    D=[]
    for i,(q,j) in enumerate(W):
        if i!=r:
            D.append((q^x,j^p) if bdot(q,w) else (q,j))
    B,h=canonical(a^(x if b!=e else 0),tuple(D))
    return B,F(-h if p and b!=e else h)

def many(A,P,sh=0):
    c=F(1)
    for typ,w,e in P:
        A,v=project(A,typ,w<<sh,e)
        if not A:
            break
        c*=v
    return (A,c) if A else (None,F(0))

def add(R,A,x):
    if A and x:
        R[A]=R.get(A,0)+x
        if not R[A]:
            del R[A]

def update(n,D,G):
    U={}
    for A,c in D.items():
        B,p=many(A,G)
        C,q=many(A,G,n)
        add(U,A,c)
        add(U,B,-2*c*p)
        add(U,C,-2*c*q)
        if B and C:
            H,v=many(B,G,n)
            add(U,H,4*c*p*v)
    return U

def sandwich(n,D,P):
    out={}
    for a,w in D.items():
        x,r=many(a,P)
        if x:
            y,s=many(x,P,n)
            add(out,y,w*r*s)
    return out

def val(n,D):
    v=F(0)
    for (a,W),c in D.items():
        if not a:
            v+=c
    return v

def start(n,O):
    x,z,h=O
    assert h%2==0
    V=tuple(((1<<i)|(1<<(i+n)),(z>>i)&1) for i in range(n))
    A,s=canonical(x,V)
    return {A:F(s*(-1 if h else 1))}

def axes(n,gg):
    out=[]
    for x,z,h in gg:
        assert bool(x)^bool(z) and h%2==0
        out.append(('X' if x else 'Z',x or z,1^(h//2)))
    return tuple(out)

def cut_states(n,G):
    Z=[tuple(('Z',1<<i,0) for i in range(n))]
    T=list(G)
    for gg in G:
        z=Z[-1]
        rows=[sum(1<<i for i,(_,v,e) in enumerate(z) if bdot(v,w)) for p,w,_ in gg if p=='X']
        ker=solve(len(z),[(r,0) for r in rows])[1]
        Z.append(tuple(('Z',xor_all(z[i][1] for i in ids(w)),0) for w in ker))
    return Z

@lru_cache(None)
def supports(n,A):
    a,L=A
    W=[x for x,p in L]; d=len(W)
    low=(1<<n)-1
    def side(right):
        project=lambda p: (p>>n) if right else (p&low)
        other=lambda p: (p&low) if right else (p>>n)
        rows=[sum(1<<j for j,x in enumerate(W) if other(x)>>i&1) for i in range(n)]
        ker=solve(d,[(u,0) for u in rows])[1]
        X=[(xor_all(project(W[j]) for j in ids(u)),xor_all(L[j][1] for j in ids(u))) for u in ker]
        Z=solve(n,[(project(u),0) for u in W])[1]
        return len(ker),tuple(X+[(v<<n,bdot(project(a),v)) for v in Z])
    l,b=side(False);r,c=side(True)
    return l+r,b,c

def physical(n,G,O):
    G=[axes(n,g) for g in G]
    S=cut_states(n,G)
    D=start(n,O)
    counts=[1]
    for t,G0 in reversed(list(enumerate(G))):
        D=sandwich(n,update(n,D,G0),S[t])
        counts.append(len(D))
    return val(n,D),counts

def eliminate_signed(L):
    try:
        return elim(L)
    except AssertionError:
        return None

def compose(n,A,B):
    a,L=A;b,W=B
    q=(1<<n)-1
    rows=[u>>n for u,p in L]+[v&q for v,p in W]
    eq=[(sum(1<<j for j,v in enumerate(rows) if v>>i&1),((a>>n)^b)>>i&1) for i in range(n)]
    sol=solve(len(rows),eq)
    if sol is None:
        return None,F(0)
    def lift(t):
        u=xor_all(L[i][0] for i in ids(t&((1<<len(L))-1)))
        v=xor_all(W[i][0] for i in ids(t>>len(L)))
        p=xor_all(L[i][1] for i in ids(t&((1<<len(L))-1)))^xor_all(W[i][1] for i in ids(t>>len(L)))
        return (u&q)|(v&~q),p
    t,K=sol
    t1,t2=lift(t)
    D=[lift(u) for u in K]
    Q=eliminate_signed(D)
    if Q is None:
        return None,F(0)
    H,h=canonical(((a&q)|(b&~q))^t1,Q)
    return H,F((-h if t2 else h)*(1<<(len(K)-len(Q))))

def tr(n,A):
    a,W=A
    q=(1<<n)-1
    rs=[(u^(u>>n))&q for u,p in W]
    a0=(a^(a>>n))&q
    eq=[(sum(1<<j for j,v in enumerate(rs) if v>>i&1),(a0>>i)&1) for i in range(n)]
    r=solve(len(W),eq)
    if r is None:
        return 0
    z,L=r
    p=sum(1<<j for j,(u,s) in enumerate(W) if s)
    if any(bdot(p,a) for a in L):
        return 0
    return (-1 if bdot(p,z) else 1)*(1<<len(L))

def adj(n,A):
    a,W=A
    q=(1<<n)-1
    sw=lambda u:(u>>n)|((u&q)<<n)
    return canonical(sw(a),tuple((sw(v),p) for v,p in W))

def prod(n,A,B):
    T={}
    for x,c in A.items():
        for y,d in B.items():
            a,v=compose(n,x,y)
            add(T,a,v*c*d)
    return T

def common_rank(n,A):
    nn=2*n
    L=None
    for a,W in A:
        X=[v|(s<<(2*nn)) for v,s in W]
        Z=solve(nn,((v,0) for v,s in W))[1]
        X+=[u<<nn|(bdot(u,a)<<(2*nn)) for u in Z]
        L=inter(L,X) if L is not None else X
    V=[((w>>(3*n))&((1<<n)-1))<<n|((w>>n)&((1<<n)-1)) for w in L]
    return len(symp(n,V)[0])

def mom(n,A,p):
    S={}
    for a,c in A.items():
        a1,h=adj(n,a)
        add(S,a1,c*h)
    H=prod(n,S,A)
    T=start(n,(0,0,0))
    for i in range(p):
        T=prod(n,T,H)
    return sum(c*tr(n,x) for x,c in T.items())

def matrix(n,A):
    H=[[0]*(1<<n) for _ in range(1<<n)]
    a,W=A
    for k in range(1<<(2*n)):
        q,p=rem(a^k,W)
        H[k&((1<<n)-1)][k>>n]=0 if q else 1-2*p
    return H

def mult(A,B):
    return [[sum(a*b for a,b in zip(r,s)) for s in zip(*B)] for r in A]

def power2(h):
    return (F(1<<h),F(0)) if h>=0 else (F(1,1<<(-h)),F(0))

def scale2(h):
    z=h//2
    a,b=power2(z)
    return (F(0),a) if h&1 else (a,b)

def madd(a,b):
    return a[0]+b[0],a[1]+b[1]
def mprod(a,b):
    return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def times(a,f):
    return a[0]*f,a[1]*f
def gt(a,b):
    r,s=a[0]-b[0],a[1]-b[1]
    if r>=0 and s>=0:
        return bool(r or s)
    if r<=0 and s<=0:
        return False
    if r>0:
        return r*r>2*s*s
    return 2*s*s>r*r

@lru_cache(None)
def overlap_exact(n,A,B):
    a=[p for p,s in A];b=[p for p,s in B]
    for u in inter(a,b):
        x=coord(a,u);y=coord(b,u)
        if xor_all(A[j][1] for j in ids(x))!=xor_all(B[j][1] for j in ids(y)):
            return F(0),F(0)
    h=len(span(sum(1<<i for i,p in enumerate(a) if sp(n,p,q)) for q in b))
    return scale2(-h)

def frame_exact(n,drop):
    data=[]
    for a,c in drop:
        h,P,Q=supports(n,a)
        data.append((times(scale2(h),abs(c)),P,Q))
    x=y=z=(F(0),F(0))
    for i,(d,P,Q) in enumerate(data):
        z=madd(z,d)
        r=s=(F(0),F(0))
        for e,P1,Q1 in data:
            r=madd(r,mprod(e,overlap_exact(n,P,P1)))
            s=madd(s,mprod(e,overlap_exact(n,Q,Q1)))
        if gt(r,x): x=r
        if gt(s,y): y=s
    return mprod(x,y),z

def tests():
    rr=Random(353)
    z=0
    for run in range(120):
        n=rr.randrange(1,4)
        def random_atom():
            q=span(rr.randrange(1<<(2*n)) for _ in range(rr.randrange(2*n+1)))
            return canonical(rr.randrange(1<<(2*n)),tuple((x,rr.randrange(2)) for x in q))[0]
        A,B=random_atom(),random_atom()
        u,a=compose(n,A,B)
        X,Y=matrix(n,A),matrix(n,B)
        V=mult(X,Y)
        assert tr(n,A)==sum(X[j][j] for j in range(1<<n))
        if u is None:
            assert all(not v for row in V for v in row)
            z+=1
        else:
            assert V==[[a*b for b in row] for row in matrix(n,u)]
    assert z>=8
    print('PASS 120 exact dense signed-map products and traces; zero products',z)
    n=1
    D=start(n,(0,1,0))
    assert not sandwich(n,D,(('X',1,0),))
    # 64 orthogonal rank-one supports give norm 1/8 although sum of atomic norms is 8.
    n=6
    R=[((i|(i<<n),()),F(1,8)) for i in range(1<<n)]
    f,l=frame_exact(n,R)
    assert f==(F(1,64),0) and l==(F(8),0)
    # Two mutually unbiased bases: supports are no longer all disjoint.
    n=8
    R=[((i|(i<<n),()),F(1,8)) for i in range(16)]
    for i in range(16):
        D=tuple((1<<j,(i>>(j%n))&1) for j in range(2*n))
        A,h=canonical(0,D)
        assert h==1
        R.append((A,F(1,1<<(n+3))))
    f,l=frame_exact(n,R)
    assert f==(F(1,16),0) and l==(F(4),0)
    print('PASS frame certificate 1/8 vs 8 on disjoint codes and 1/4 vs 4 with nonorthogonal bases')
    # (X+Z)/8 times a nontrivial common dormant Clifford.  Statistics of the
    # approximate observable in a product frame can be tiny even at n=20.
    n=20
    word=[]
    for i in range(n):
        j=0 if not i else 1 if i==n-1 else i+1
        word.append((1<<j)|(1<<(n+i)))
    A,h=canonical(1,tuple((p,0) for p in word))
    B,j=canonical(0,tuple((p,int(idx==0)) for idx,p in enumerate(word)))
    D={A:F(h,8),B:F(j,8)}
    k=common_rank(n,D)
    assert k==19
    assert mom(n,D,1)==F(1<<n,32)
    assert mom(n,D,2)==F(1<<n,1024)
    assert mom(n,D,2)/(1<<k)==F(1,512)<F(1,4)**4
    assert frame_exact(n,D.items())==((F(1,16),0),(F(1,4),0))
    print('PASS common input symplectic rank 38; signed spectral fourth-moment bound below frame')

def regular():
    C=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
           [(0,2,4),(3,7,5),(8,1,6)]]
    n=9
    U=[('H',i) for i in range(n)]
    for i in range(6):
        U += [('T',*w) for w in C[i%3]]
        if i<5: U += [('H',j) for j in range(n)]
    U += [('H',6)]
    S,G,O=construct(n,U,6)
    a,dd=physical(n,G,O)
    assert a==F(3309,8192)==dense(n,[(1,0)]+[(0,0)]*511,G,O)
    assert max(dd)==61364
    G0=[axes(n,g) for g in G]
    H=start(n,O)
    S0=cut_states(n,G0)
    for t,W in reversed(list(enumerate(G0))):
        H=sandwich(n,update(n,H,W),S0[t])
        if len(H)>64:
            L=sorted(H.items(),key=lambda kv:(-kv[1]**2*(1<<supports(n,kv[0])[0]),kv[0]))
            drops=L[64:]
            f,l=frame_exact(n,drops)
            assert t==12 and gt(f,(F(1),F(0)))
            break
    print('PASS genuine deep exact beta',a,'maximum CSS-map count',max(dd),
          '; simple magnitude cap64 is not certified')

if __name__=='__main__':
    tests()
    regular()
