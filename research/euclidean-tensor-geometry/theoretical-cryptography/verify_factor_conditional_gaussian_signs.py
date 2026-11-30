"""Symbolic Gaussian sign derivatives through bounded readout updates."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter,defaultdict
from fractions import Fraction as F
from random import Random
from itertools import combinations

from verify_factor_fixed_affine_guard_search import affine, affine_forms, delta, echelon, gauss, ix, mul, odd, out, rank, subst
from verify_factor_moving_rank_physical_fibres import inner, matmul, matval, pdet

def sym(terms):
    P=set()
    for T in terms:P^=T
    return P

def xor(terms):
    P=0
    for T in terms:P^=T
    return P

def xpart(P,p,n):
    m=(1<<p)-1
    unpack={t>>p:set() for t in P}
    for t in P:unpack[t>>p].add(t&m)
    return unpack

def polar(P,p,n):
    M=[[set() for i in range(n)] for j in range(n)]
    for a,T in xpart(P,p,n).items():
        if a.bit_count()==2:
            i,j=ix(a); M[i][j]=M[j][i]=T
    return M

def ctrl(C,P):
    return sym(mul(a,b) for a,b in zip(C,P))

def vec(M,P):
    return [ctrl(row,P) for row in M]

def eye(n):
    return [[{0} if i==j else set() for j in range(n)] for i in range(n)]

def plus(M,N):
    return [[a^b for a,b in zip(r,s)] for r,s in zip(M,N)]

def constrow(a,n):
    return [{0} if a>>i&1 else set() for i in range(n)]

def fixx(Q,p,n,vals):
    return subst(Q,[{1<<i} for i in range(p)]+list(vals))

def support_decomp(P,p,n):
    # For a local phase update find its constant quadratic support, then
    # squeeze *all* remaining linear terms into one parameterized readout.
    B=polar(P,p,n)
    coeffs={t for row in B for T in row for t in T}
    R=echelon(sum((t in B[i][j])<<j for j in range(n))
        for t in coeffs for i in range(n))
    section=[]
    for i in range(len(R)):
        x,_=affine(tuple((u,int(i==j)) for j,u in enumerate(R)),n)
        section.append(x)
    H=fixx(P,p,n,[{1<<(p+j) for j,q in enumerate(section) if q>>i&1} for i in range(n)])
    HH=fixx(H,p,len(R),[{1<<(p+i) for i in ix(a)} for a in R])
    diff=xpart(P^HH,p,n)
    assert all(t.bit_count()==1 for t in diff)
    L=[constrow(a,n) for a in R]
    if diff:
        L.append([diff.get(1<<j,set()) for j in range(n)])
        H^={1<<(p+len(R))}
    assert fixx(H,p,len(L),[sym({u|(1<<(p+j)) for u in T}
         for j,T in enumerate(R0)) for R0 in L])==P
    return H,L

def increment(A,C):
    for i in range(len(A)):
        C,A[i]=mul(C,A[i]),A[i]^C
    assert not C

def gt(A,B):
    lower=set()
    for a,b in zip(A,B):
        decisive=mul(a,b^{0})
        lower=decisive^mul(lower,a^b^{0})
    return lower

def sign_ratio(P,p,n,H,L,G,U):
    k=len(L)
    Hx=[fixx(H,p,k,constrow(b,k)) for b in range(1<<k)]
    P0=fixx(P,p,n,[set() for _ in range(n)])
    qval=[];keep=[]
    for a in range(1<<k):
        ell=[sym(L[i][j] for i in ix(a)) for j in range(n)]
        X=vec(G,ell)
        qa=fixx(P,p,n,X)^P0
        good={0}
        for column in U:
            good=mul(good,ctrl(column,ell)^{0})
        qval.append(qa);keep.append(good)
    neg=[set() for _ in range(2*k+1)]
    pos=[set() for _ in neg]
    for a in range(1<<k):
        for b in range(1<<k):
            h=Hx[b]^qval[a]^({0} if odd(a&b) else set())
            t=mul(h,keep[a])
            increment(neg,t);increment(pos,t^keep[a])
    return gt(neg,pos)

def phase_sgn(P,p,n,G,U=()):
    # U supplies all radical columns; in full rank its empty list is exact.
    B=polar(P,p,n);E=plus(eye(n),matmul(G,B))
    Q0=fixx(P,p,n,[set() for _ in range(n)])
    repaired=P.copy()
    for j in range(n):
        w=fixx(P,p,n,[E[i][j] for i in range(n)])^Q0
        repaired^={q|1<<(p+j) for q in w}
    comp={0} if gauss({q>>p for q in repaired if not q&((1<<p)-1)})<0 else set()
    degrees=[]
    for i in range(p):
        D=delta(repaired,1<<i)
        H,L=support_decomp(D,p,n)
        d=sign_ratio(repaired,p,n,H,L,G,U)
        assert all(not q>>i&1 for q in d)
        comp^={u|1<<i for u in d if not u&((1<<i)-1)}
        degrees.append(len(L))
    valid={0}
    for u in U:
        valid=mul(valid,fixx(P,p,n,u)^Q0^{0})
    return comp,valid,degrees

def full_tests():
    stats=Counter()
    # A balanced nondegenerate conjugation (work variables v,y), with
    # parameter-dependent linear offsets and a variable sign.
    for m in (2,4,6):
        p=1+m//2;n=2*m
        P={1<<(p+i)|1<<(p+m+i) for i in range(m)}
        for i in range(m//2):
            P^={1<<i|1<<(p+i)|1<<(p+m+m//2+i),1<<(p+m//2+i),
                 1<<(p+m+i)|1<<(p-1)}
        B=polar(P,p,n)
        G=inner(B,p,1)
        assert G is not None and matmul(B,G)==eye(n)
        Q,V,width=phase_sgn(P,p,n,G)
        assert V=={0} and max(width)==2
        for i in range(p):
            H,L=support_decomp(delta(P,1<<i),p,n)
            K=polar(H,p,len(L))
            if L:
                LT=[list(row) for row in zip(*L)]
                lift=matmul(G,LT)
                assert matmul(B,lift)==LT
                assert pdet(plus(eye(len(L)),matmul(matmul(K,L),lift)))=={0}
        for z in range(1<<p):
            material={x for x,C in xpart(P,p,n).items() if out(C,z)}
            expected=F(1-2*(odd(z&((1<<(p-1))-1))&(z>>(p-1)&1)),1<<m)
            assert gauss(material)==expected==(1-2*out(Q,z))*F(1,1<<m)
            if m==2:
                hw=0;qmask=(1<<(m//2))-1
                for x in range(1<<m):
                    for y in range(1<<m):
                        for w in range(1<<m):
                            AY=y^((z&qmask)&(y>>(m//2)))
                            bit=odd((x^w)&AY)^odd((x^w)>>(m//2))^((z>>(p-1)&1)*odd(y&qmask))
                            hw+=1-2*bit
                assert F(hw,1<<(2*m))==1-2*out(Q,z)
            stats[m]+=1
        assert F(sum(1-2*out(Q,z) for z in range(1<<p)),1<<p)==F(1,2)
    return dict(stats)

def degenerate_tests():
    p,n=5,6
    # Two fixed full Gauss pairs plus a rank-switching tail with zero bias.
    # Apply a controlled rank-one shear so the radical itself moves.
    names=[1<<(p+i) for i in range(n)]
    F0={names[0]|names[1],names[2]|names[3],names[4]|names[5]|1,
        names[4]|2,names[5]|4,16}
    X=[{v} for v in names]
    X[0]^={8|names[4]}
    P=fixx(F0,p,n,X)
    B=polar(P,p,n);G=inner(B,p,2)
    assert G is not None and matmul(matmul(B,G),B)==B
    U=[[set() for _ in range(n)] for _ in range(2)]
    U[0][4]={0,1};U[0][0]=mul({8},U[0][4]);U[1][5]={0,1}
    E=plus(eye(n),matmul(G,B))
    # The polynomial inner inverse selected by elimination may use a
    # different retraction; exact Walsh membership only needs U to span.
    assert all(not any(vec(B,R)) for R in U)
    W=[E[4],E[5]]
    assert matmul([list(row) for row in zip(*U)],W)==E
    S,V,width=phase_sgn(P,p,n,G,U)
    stats=Counter()
    for z in range(1<<p):
        rr=rank(matval(B,z));material={x for x,C in xpart(P,p,n).items() if out(C,z)}
        assert rank([sum(out(x,z)<<j for j,x in enumerate(R)) for R in U])==n-rr
        q=gauss(material)
        assert q==(1-2*out(S,z))*F(out(V,z),1<<(rr//2))
        stats[rr,bool(q)]+=1
    return dict(stats),max(width)

def physical_tail():
    report=[]
    for mark in (0,1):
        S=0
        for t in (0,1):
            for eta in (0,1):
                T=0
                for a in range(4):
                    for b in range(4):
                        e=odd(a&b)^(t*(((a&1)*(a>>1))^((b&1)*(b>>1))^mark))^(eta*(a&1))
                        T+=1-2*e
                assert F(T,8)==(F(1,2) if t==0 else 0 if eta else 1-2*mark)
                S+=T
        amplitude=F(S,32)
        assert amplitude==F(1-mark,2)
        report.append((amplitude,amplitude*amplitude))
    return report

if __name__=="__main__":
    print("rank-changing actual return:",physical_tail(),flush=True)
    print("nondegenerate symbolic signs and actual H4 conditional phases:",full_tests(),flush=True)
    print("singular, moving radical, zero and nonzero signed fibres:",degenerate_tests(),flush=True)
    print("conditional Gaussian sign bits: exact PASS")
