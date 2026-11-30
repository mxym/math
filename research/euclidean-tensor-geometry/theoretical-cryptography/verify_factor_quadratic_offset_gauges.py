"""Exact symplectic offset extraction, cubic descent, and bidirectional echo charts."""
if not __debug__:
    raise RuntimeError("Run Python in normal mode, not -O.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, affine_forms, average, ix,
        lin, mul, odd, out, phase_data, polar, rank, sample_poly, subst)
from verify_factor_paired_activations import gram, greedy, pair
from verify_factor_signed_role_contraction import OLD, NEW, residual
from verify_factor_constrained_activation_hulls import CHART, apply, chart, independent, space

def gramrows(A,D):
    return [sum(pair(A,x,y)<<j for j,y in enumerate(D)) for x in D]

def projector(A,D):
    Gr=gramrows(A,D)
    assert rank(Gr)==len(D)
    def coord(u):
        a,null=affine(((r,pair(A,x,u)) for r,x in zip(Gr,D)),len(D))
        assert not null
        return a
    return coord,lambda u:u^apply(D,coord(u))

def protect(A,D):
    """Construct minimal nonsingular enclosure in the supplied nonsingular ambient."""
    if not D:return []
    C=gram(A,D)
    els=greedy(C,[1<<i for i in range(len(D))])
    N=[D[i] for i in els]
    assert len(N)==rank(gramrows(A,D))
    _,perp=projector(A,N)
    R=independent(map(perp,D))
    assert len(N)+len(R)==len(D)
    for x in R:
        assert all(not pair(A,x,y) for y in D)
    def row(x):
        return sum(pair(A,x,1<<i)<<i for i in range(len(A)))
    guards=list(map(row,N+R))
    partners=[]
    for i in range(len(R)):
        b,_=affine(((x,int(j==len(N)+i)) for j,x in enumerate(guards)),len(A))
        partners.append(b)
    P=N+R+partners
    assert len(P)==2*len(D)-rank(gramrows(A,D))
    assert rank(gramrows(A,P))==len(P)
    assert rank(P+D)==len(P)
    return P

def planes():
    rng=Random(383)
    norms=Counter()
    for _ in range(420):
        d=2*rng.randrange(1,9)
        A=[1<<(i^1) for i in range(d)]
        D=independent(rng.getrandbits(d) for _ in range(rng.randrange(0,d+2)))
        P=protect(A,D)
        norms[len(D),len(P)]+=1
        co,per=projector(A,P)
        assert all(not per(x) for x in D)
        assert all(not pair(A,per(1<<j),x) for j in range(d) for x in P)
    assert any(p>d for d,p in norms) and any(d==p>0 for d,p in norms)
    return 420,len(norms)

def cubic_tests():
    rng=Random(3839)
    status=Counter()
    for it in range(144):
        n,d,r=4,4,4
        rd=rng.randrange(3);h=r+rd
        q={3,12}^lin(rng.getrandbits(h)) # standard nonsingular head, possible radical
        A=[1<<(i^1) for i in range(r)]
        U=[rng.getrandbits(h) for _ in range(n)]
        V=[rng.getrandbits(d) for _ in range(n)]
        M=[rng.getrandbits(h) for _ in range(d)]
        Fy=[rng.getrandbits(h) for _ in range(n)]
        c=rng.getrandbits(h)
        ua=1<<(it%r)
        opts=[0] if it%6==0 else ([ua] if it%6 in [1,2] else [ua,1<<((it+1)%4)])
        D={((1<<i)|(1<<j)):rng.choice(opts) for i,j in combinations(range(n),2)}
        # Add arbitrary radical-only offset components.
        D={p:u^(rng.getrandbits(rd)<<r) for p,u in D.items()}
        phase=phase_data(n,d,h,q,U,V,M,Fy,c)
        for p,u in D.items():
            for j in ix(u):phase[j]^={p}
        R=sample_poly(n+d,rng,3)
        source=subst(q,phase)^R
        radicalq={m for m in q if m>>r}
        assert all(m.bit_count()==1 for m in radicalq)
        R^=subst(radicalq,phase)
        q=q-radicalq
        mask=(1<<r)-1
        H=protect(A,independent(u&mask for u in D.values()))
        pp=len(H)
        _,perp=projector(A,H)
        Uper=[perp(u&mask) for u in U]
        C=gram(A,Uper)
        I=greedy(C,V)
        m=len(I)
        X=H+[Uper[i] for i in I]
        srcdim=len(X)
        coord,_=projector(A,X)
        coeff=[coord(1<<j) for j in range(r)]
        qq={1<<i for i,w in enumerate(X) if out(q,w)}
        qq|={(1<<i)|(1<<j) for i,j in combinations(range(srcdim),2) if pair(A,X[i],X[j])}
        Wsum=F(0);count=0
        signs=[]
        for ss in range(1<<srcdim):
            p=average(qq^lin(ss),srcdim)
            assert abs(p)==F(1,1<<(srcdim//2))
            signs.append(p)
        for a in range(1<<m):
            z0,Z=affine(((V[i],a>>j&1) for j,i in enumerate(I)),d)
            assert len(Z)==d-m
            Rforms=[{1<<i} for i in range(n)]+affine_forms(z0,Z,n,d)
            nonrad=[subst(s,Rforms) for s in phase[:r]]
            U1=[set() for _ in X]
            for j in range(r):
                for k in ix(coeff[j]):U1[k]^=nonrad[j]
            U2=[s.copy() for s in nonrad]
            for k,x in enumerate(X):
                for j in ix(x):U2[j]^=U1[k]
            zphase=subst(q,U2)^subst(R,Rforms)
            assert max((p.bit_count() for p in zphase),default=0)<=3
            assert subst(qq,U1)^zphase==subst(source,Rforms)
            for ss,cw in enumerate(signs):
                P=zphase.copy()
                for k in ix(ss):P^=U1[k]
                assert max((p.bit_count() for p in P),default=0)<=3
                Wsum+=cw*average(P,n+d-m)
                count+=1
        assert Wsum/(1<<m)==average(source,n+d)
        assert count==1<<(pp+2*m)
        status[pp,m]+=1
    assert any(p and m for p,m in status) and any(not p and m for p,m in status)
    return 144,sorted(status.items())

def real_charts():
    rules=[
      (9,9,OLD,0,(22,2,0),(2,20),(0,20)),
      (12,12,NEW,1,(27,4,0),(1,24),(0,24)),
      (12,13,NEW,1,(28,2,1),(0,26),(0,26))]
    out=[]
    for w0,j,M,src,expected,ea,eb in rules:
        n,f,gamma=residual(w0,M,src,6)
        W,Z=CHART[j]
        Y=sorted(set(range(n))-set(W)-set(Z))
        wm=sum(1<<i for i in W);zm=sum(1<<i for i in Z);ym=sum(1<<i for i in Y)
        hist=Counter(((t&wm).bit_count(),(t&ym).bit_count(),(t&zm).bit_count())
                    for t in f if t.bit_count()==3)
        assert set(hist)<={(1,1,1),(0,1,2),(0,2,1)}
        assert tuple(hist[x] for x in [(1,1,1),(0,1,2),(0,2,1)])==expected
        a=chart(f,n,gamma,W,Z);b=chart(f,n,gamma,W,Y)
        assert (a[7],a[10])==ea and (b[7],b[10])==eb
        out.append((j,expected,ea,eb,ea[0]+2*ea[1],eb[0]+2*eb[1]))
    return out

def isotropic():
    # q(ab), a=y0*y1, b=y2*z0: offset span of polar rank zero,
    # but the phase has a genuine quartic monomial and a physical 7/8 bias.
    assert average({15},4)==F(7,8)
    P=protect([2,1],[1])
    assert len(P)==2
    s=F(0)
    for ca,cb in [(0,0),(0,1),(1,0),(1,1)]:
        x=({3} if ca else set())^({12} if cb else set())
        s+=(F(-1,2) if ca and cb else F(1,2))*average(x,4)
    assert s==F(7,8)
    return True

if __name__=="__main__":
    print("minimal enclosing symplectic spaces:",planes())
    print("cubic ANF and signed phase identities:",cubic_tests())
    print("bidirectional echo chart parameters:",real_charts())
    print("isotropic offset:",isotropic())
    print("quadratic offset gauges: exact PASS")
