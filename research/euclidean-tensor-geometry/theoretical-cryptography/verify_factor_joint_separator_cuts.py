#!/usr/bin/env python3
"""Exact checks of joint separator cuts (normal Python, no external packages)."""
from itertools import product
from random import Random

Z=(0,0,0,0)
EE=tuple(tuple((1 if k<4 else -1) if j==k%4 else 0 for j in range(4)) for k in range(8))


def plus(xs):
    t=[0]*4
    for x in xs:
        for j in range(4): t[j]+=x[j]
    return tuple(t)


def scale(t,n):
    return tuple(v*n for v in t)


def times(t,u):
    return plus(scale(EE[(j+k)%8],v*w) for j,v in enumerate(t)
                for k,w in enumerate(u) if v and w)


def parity(x):
    return x.bit_count()%2


def pmul(p,q):
    return p[0]^q[0],p[1]^q[1],(p[2]+q[2]+2*parity(p[1]&q[0]))%4


def comm(p,q):
    return parity((p[0]&q[1])^(p[1]&q[0]))


def basis(S):
    W={0}
    out=[]
    for u in sorted(S):
        if u not in W:
            out.append(u)
            W|={v^u for v in W}
    assert set(S)==W
    return out


def affine_basis(S):
    e=min(S)
    return e,basis({v^e for v in S})


def gauss(terms):
    """terms maps all points of an affine space to their zeta exponents."""
    if not terms: return Z
    o,B=affine_basis(terms)
    n=len(B)
    off=terms[o]
    d={x:(v-off)%8 for x,v in terms.items()}
    lin=[d[o^u]//2 for u in B]
    assert all(d[o^u]%2==0 for u in B)
    Q=[[0]*n for _ in B]
    for i in range(n):
        for j in range(i):
            delta=(d[o^B[i]^B[j]]-2*(lin[i]+lin[j]))%8
            assert delta%4==0
            Q[i][j]=Q[j][i]=delta//4
    c=[o]
    for u in B: c += [v^u for v in c]
    assert all((d[v]-2*sum(lin[i] for i in range(n) if m>>i&1)
               -4*sum(Q[i][j] for i in range(n) for j in range(i)
                      if (m>>i&m>>j)&1))%8==0 for m,v in enumerate(c))

    def elim(l,M):
        m=len(l)
        j=next((k for k in range(m) if l[k]&1),None)
        if j is not None:
            inds=[k for k in range(m) if k!=j]
            nl=[(l[k]-l[j]*M[j][k])%4 for k in inds]
            nM=[[(M[k][h]+M[j][k]*M[j][h])%2 for h in inds] for k in inds]
            for k in range(len(inds)): nM[k][k]=0
            return times(plus((EE[0],EE[2*l[j]])),elim(nl,nM))
        ij=next(((i,j) for i in range(m) for j in range(i) if M[i][j]),None)
        if ij is None:
            return Z if any(l) else scale(EE[0],1<<m)
        i,j=ij
        inds=[k for k in range(m) if k not in (i,j)]
        a,b=l[i]//2,l[j]//2
        nl=[(l[k]+2*(a*M[j][k]+b*M[i][k]+M[i][k]*M[j][k]))%4 for k in inds]
        nM=[[(M[k][h]+M[i][k]*M[j][h]+M[i][h]*M[j][k])%2
              for h in inds] for k in inds]
        return times(scale(EE[4*a*b],2),elim(nl,nM))

    out=times(EE[off%8],elim(lin,Q))
    assert out==plus(EE[k%8] for k in terms.values())
    return out


def raw(n,G,F):
    Gz=[h for h in G if not h[0]]
    right={}
    for h in sorted(G): right.setdefault(h[0],h)
    A={}
    for x,y in product(range(1<<n),repeat=2):
        v=x^y^F[0]
        meets=v in right and all(parity(h[1]&y)==h[2]//2 for h in Gz)
        h=right.get(v,(0,0,0))
        q=(F[2]+h[2]+2*parity(h[1]&y)+2*parity(F[1]&(y^v)))%4
        oracle=plus(EE[2*(g[2]+2*parity(g[1]&y))%8]
                    for hh in G for g in [pmul(F,hh)] if x==y^g[0])
        assert oracle==(scale(EE[2*q],len(Gz)) if meets else Z)
        if meets: A[x,y]=2*q
    return A,len(Gz)


def row_basis(Q,A):
    """Unnormalized orthogonal basis of the cut image; verify directly."""
    o,_=affine_basis(Q)
    WS={v^o for v in Q}
    U=[v for v in WS if not v&~A]
    V=[v for v in WS if not v&A]
    seen=set()
    phi=[]
    expected=None
    for c in sorted(Q):
        if c in seen: continue
        grid={c^u^v for u,v in product(U,V)}
        assert len(grid)==len(U)*len(V) and grid<=Q.keys() and not grid&seen
        seen|=grid
        rows=[[Q[c^u^v] for v in V] for u in U]
        ext={}
        for j,v in enumerate(V):
            exps=tuple((rows[i][j]-Q[c^v])%8 for i in range(len(U)))
            ext.setdefault(exps,None)
        rs=len(ext)
        assert rs&(rs-1)==0 and len(V)%rs==0
        if expected is None:
            expected=rs
        assert expected==rs
        for exps in ext:
            phi.append({(c^u)&A:p for u,p in zip(U,exps)})
        # Character quotient and flat cut Gram identity on each rectangle.
        ub,vb=basis(set(U)),basis(set(V))
        mixed=[[((Q[c^u^v]-Q[c^u]-Q[c^v]+Q[c])%8)//4 for v in vb] for u in ub]
        rank_rows=set([0])
        for rr in mixed:
            z=sum(t<<j for j,t in enumerate(rr))
            rank_rows|={z^s for s in rank_rows}
        assert len(rank_rows)==rs
        for i,h in product(range(len(U)),repeat=2):
            L=scale(plus(EE[(k-l)%8] for k,l in zip(rows[i],rows[h])),rs)
            R=scale(plus(EE[(r[i]-r[h])%8] for r in ext),len(V))
            assert L==R
    assert seen==Q.keys() and len(phi)==len(Q)*expected//(len(U)*len(V))
    assert len(phi[0])==len(U)
    assert all(len(v)==len(U) for v in phi)
    return phi


def cotree(Q,tr,N,p):
    full=(1<<(2*N))-1
    mask=(1<<N)-1
    def rec(T):
        if isinstance(T,int):
            A=T|(T<<N)
        else:
            a,R1,D1=rec(T[0]); b,R2,D2=rec(T[1])
            A=a|b
        R=row_basis(Q,A)
        D=[]
        for r in R:
            if isinstance(T,int):
                S={}
                for t,k in r.items():
                    x=t&mask; y=t>>N
                    S.setdefault(x^y,{})[t]=(k+p[y]-p[x])%8
                D.append(plus(gauss(terms) for terms in S.values()))
                assert D[-1]==plus(EE[(k+p[t>>N]-p[t&mask])%8] for t,k in r.items())
            else:
                s=len(R1[0])*len(R2[0])
                seq=[]
                for (r1,d1),(r2,d2) in product(zip(R1,D1),zip(R2,D2)):
                    q={x^y:(r[x^y]-u-v)%8 for (x,u),(y,v) in
                       product(r1.items(),r2.items()) if x^y in r}
                    seq.append(times(gauss(q),times(d1,d2)))
                v=plus(seq)
                assert all(t%s==0 for t in v)
                D.append(tuple(t//s for t in v))
        return A,R,D
    A,R,D=rec(tr)
    assert A==full and len(R)==1
    e=next(iter(R[0]))
    gap=(Q[e]-R[0][e])%8
    assert all((Q[t]-k)%8==gap for t,k in R[0].items())
    return times(EE[gap],D[0])


def evaluate(s,N,G,F,P,tr):
    n=s+N
    A,fac=raw(n,G,F)
    mask=(1<<N)-1
    pieces={}
    for (X,Y),q in A.items():
        a,x=X>>N,X&mask
        b,y=Y>>N,Y&mask
        pieces.setdefault((a,b),{})[x|(y<<N)]=(q-P[X]+P[x]+P[Y]-P[y])%8
    directions={frozenset(v^min(Q) for v in Q) for Q in pieces.values()}
    assert len(directions)<=1
    out=Z
    for Q in pieces.values():
        gauss(Q)  # First check full affine-quadratic structure and signs.
        out=plus((out,cotree(Q,tr,N,P[:1<<N])))
    wanted=plus(EE[(2*(g[2]+2*parity(g[1]&y))+P[y]-P[y^g[0]])%8]
                for h in G for g in [pmul(F,h)] for y in range(1<<n))
    ans=scale(out,fac)
    assert ans==wanted
    return ans,directions,len(pieces)


def gen(n,rng):
    G={(0,0,0)}
    for _ in range(rng.randrange(n+1)):
        for __ in range(200):
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            g=x,z,((x&z).bit_count()+rng.choice((0,2)))%4
            if all(h[:2]!=(x,z) and not comm(h,g) for h in G):
                G|={pmul(g,h) for h in G}
                break
    return G


def main():
    rng=Random(244)
    trials,sectors=0,0
    for s,N,tr,blocks in [(0,3,(1,6),[1,6]),(1,3,(1,6),[1,6]),
                           (2,3,((1,2),4),[1,2,4]),(2,4,(3,12),[3,12]),
                           (1,5,(7,24),[7,24])]:
        n=s+N
        for _ in range(12):
            pool=[u for u in range(1,1<<n) if u.bit_count()<=3 and
                  (u>>N or any(u&b==u for b in blocks))]
            cs={u:rng.randrange(8)//(1<<(u.bit_count()-1))*(1<<(u.bit_count()-1))
                for u in pool}
            P=[sum(k for u,k in cs.items() if u&x==u)%8 for x in range(1<<n)]
            H=gen(n,rng)
            Den,W,c=evaluate(s,N,H,(0,0,0),P,tr)
            assert Den[2]==0
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            F=x,z,((x&z).bit_count()+rng.choice((0,2)))%4
            Q,WW,c2=evaluate(s,N,H,F,P,tr)
            assert W==WW
            trials+=2
            sectors+=c+c2
    # Cross-block quadratic of conditional phase cancels on the paired support.
    N=6
    P=[4*(((x&7)==7)^(((x>>3)&7)==7)^bool((x&0b1010010)==0b1010010))
         for x in range(1<<7)]
    H={(0,0,0),(9,0,0)}
    D,_,d=evaluate(1,N,H,(0,0,0),P,(7,56))
    R,_,r=evaluate(1,N,H,(1,0,0),P,(7,56))
    assert d==r==2 and scale(R,10)==scale(D,8)
    print(f"PASS {trials} exact projected matrices, {sectors} joint sectors; exact CCZ gap case")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
