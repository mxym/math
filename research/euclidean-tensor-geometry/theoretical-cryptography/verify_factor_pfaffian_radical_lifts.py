"""Pfaffian radical lifts, sharp degree witnesses, and exact support refinement."""
if not __debug__:
    raise RuntimeError("Run Python in normal mode, not -O.")
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, affine_forms, average,
        gauss, ix, lin, mul, odd, out, rank, sample_poly, subst)
from verify_factor_constrained_activation_hulls import apply, independent, space
from verify_factor_signed_gauss_census import census, residuals
from verify_factor_filtered_gauss_transport import analysis, Image, maskset_wrap, strata, GUARDS

def pfaff_lifts(B,r):
    d=len(B);k=2*r
    @lru_cache(None)
    def pf(S):
        if not S:return {0}
        p=set()
        for j in range(1,len(S)):
            p^=mul(B[S[0]][S[j]],pf(S[1:j]+S[j+1:]))
        return p
    out=[]
    for I in combinations(range(d),k):
        p=pf(I)
        if not p:continue
        for j in range(d):
            if j in I:continue
            u=[set() for _ in range(d)]
            u[j]=p
            for i in I:u[i]=pf(tuple(sorted(set(I)-{i}|{j})))
            out.append(u)
    return out

def set_xor(qs):
    z=set()
    for p in qs:z^=p
    return z

def mx(B,y):
    return [sum(out(x,y)<<j for j,x in enumerate(row)) for row in B]

def random_lifts():
    rng=Random(387)
    sizes=Counter()
    for j in range(56):
        a,d,k=rng.randrange(1,5),rng.randrange(3,8),rng.randrange(1,4)
        # A bounded-rank alternating matrix built from two columns per pair.
        U=[[sample_poly(a,rng,1) for _ in range(2*k)] for i in range(d)]
        B=[[set() for _ in range(d)] for i in range(d)]
        for i,l in combinations(range(d),2):
            b=set_xor(mul(U[i][p],U[l][p^1]) for p in range(2*k))
            B[i][l]=B[l][i]=b
        rs=[rank(mx(B,y))//2 for y in range(1<<a)]
        r=max(rs)
        degree=max((t.bit_count() for row in B for p in row for t in p),default=0)
        L=pfaff_lifts(B,r)
        for u in L:
            assert all(t.bit_count()<=r*degree for p in u for t in p)
            for b in B:assert not set_xor(mul(x,z) for x,z in zip(b,u))
        l=[sample_poly(a,rng,2) for _ in range(d)]
        for y,k0 in enumerate(rs):
            vectors=[sum(out(x,y)<<i for i,x in enumerate(u)) for u in L]
            if k0<r:
                assert not any(vectors);continue
            assert rank(vectors)==d-2*r
            p={1<<i for i in range(d) if out(l[i],y)}
            p|={(1<<i)|(1<<j) for i,j in combinations(range(d),2) if out(B[i][j],y)}
            assert any(out(p,v)^int(0 in p) for v in vectors)==(gauss(p)==0)
        sizes[r,degree]+=1
    return 56,sorted(sizes.items())

def bidiagonal(r,delta):
    a=r*delta+1;d=2*r+1
    F0={(1<<(a+2*r)) | (1<<(a-1))}
    for j in range(r):
        q=(1<<delta)-1
        x=1<<(a+j);w=1<<(a+r+j);v=1<<(a+r+j+1)
        F0|={x|w,x|v|(q<<(delta*j))}
    return F0,a,d

def degree_sharp():
    stats=[]
    for r,delta in ((1,1),(2,1),(3,1),(5,1),(1,2),(2,2),(3,2)):
        f,a,d=bidiagonal(r,delta)
        b=r*delta
        # At all y=1 and t=1 the lower-degree section space evaluates to zero.
        y=(1<<a)-1
        Klo=analysis(f,a,d,b-1)[4]
        Khi=analysis(f,a,d,b)[4]
        assert not any(any(out(p,y) for p in s) for s in Klo)
        assert any(any(out(p,y) for p in s) for s in Khi)
        exact=F(0)
        for yy in range(1<<a):
            base=set()
            for m in f:
                if m&((1<<a)-1)&yy==m&((1<<a)-1):
                    base.symmetric_difference_update({m>>a})
            q=gauss(base)
            assert q==F(int(not yy>>(a-1)&1),1<<r)
            exact+=q
        assert (1<<r)*exact/(1<<a)==F(1,2)
        stats.append((r,delta,b))
    return stats

def degree_two_generators(K1,K2,a):
    ridx={m:i for i,m in enumerate([0]+[1<<j for j in range(a)]+
                                  [(1<<i)|(1<<j) for i,j in combinations(range(a),2)])}
    def pack(v):return sum(1<<(i*len(ridx)+ridx[t]) for i,p in enumerate(v) for t in p)
    R=Image();i=0
    for u in K1:
        R.add(pack(u),i);i+=1
        for j in range(a):R.add(pack([mul(x,{1<<j}) for x in u]),i);i+=1
    old=len(R.piv);new=[]
    for s in K2:
        u=pack(s)
        if R.reduce(u)[0]:
            new.append(s);R.add(u,i);i+=1
    assert len(R.piv)==len(K2)
    return old,new

def pivot_aff(H,n):
    IL=Image();R=maskset_wrap(n)
    for i,p in enumerate(H):
        high=0
        for t in p:
            if t.bit_count()>=2:high^=R(0,t)
        IL.add(high,i)
    E=[]
    for k in IL.kernel:
        S=set()
        for j in ix(k):S^=H[j]
        E.append((sum(t for t in S if t),int(0 in S)))
    return affine(E,n)

def refine(H,origin,D,cnt):
    n=len(D)
    H=[h for h in H if h]
    if not H:
        yield origin,D
        return
    S=pivot_aff(H,n)
    if S is None:
        cnt['contradictions']+=1;return
    b,W=S
    if len(W)<n:
        cnt['affine']+=1
        Q=affine_forms(b,W,0,n)
        yield from refine([subst(h,Q) for h in H],origin^apply(D,b),[apply(D,w) for w in W],cnt)
        return
    count=Counter(x for h in H for t in h if t.bit_count()>1 for x in ix(t))
    assert count
    k=max(count,key=lambda x:(count[x],-x));cnt['split']+=1
    W=[1<<j for j in range(n) if j!=k]
    for b in (0,1<<k):
        Q=affine_forms(b,W,0,n)
        yield from refine([subst(h,Q) for h in H],origin^apply(D,b),[apply(D,w) for w in W],cnt)


def real(quick):
    a0=[]
    for w,F0,a,d,gg in residuals():
        K=analysis(F0,a,d,1)
        K2=analysis(F0,a,d,2)
        old,new=degree_two_generators(K[4],K2[4],a)
        tags={9:(208,212,4,89984,11,F(3309,8192),F(104859,16384)),
              12:(348,356,8,2591064,16,F(34425,131072),F(3231687,262144))}
        u,v,t,n0,dim,ex,ab=tags[w]
        assert (old,len(K2[4]),len(new))==(u,v,t)
        signs=[K2[-1](0,s) for s in new]
        if quick and w==12:continue
        cnt=Counter();modes=Counter()
        sig=F(0);env=F(0)
        for b,D in strata(K[5],GUARDS[w],a):
            FF=affine_forms(b,D,0,a)
            for x,E in refine([subst(p,FF) for p in signs],b,D,cnt):
                n=len(E);modes[n]+=1
                forms=affine_forms(x,E,0,a)+[{1<<(n+j)} for j in range(d)]
                G=subst(F0,forms)
                _,c0,c1=census(G,n,d,0)
                weight=F(2)**(gg-a+n)
                sig+=weight*c0;env+=weight*c1
        assert sum(c*(1<<p) for p,c in modes.items())==n0 and max(modes)==dim
        assert (sig,env)==(ex,ab)
        a0.append((w,old,v,t,n0,dim,sig,env))
    return a0

if __name__=="__main__":
    import sys
    assert all(s=="--quick" for s in sys.argv[1:])
    print("maximal-rank Pfaffian span and signs:",random_lifts(),flush=True)
    print("sharp degree and genuine bias 1/2 plateau:",degree_sharp(),flush=True)
    print("fully signed degree-two refinement:",real("--quick" in sys.argv),flush=True)
    print("radical lift degree and refinement: exact PASS")
