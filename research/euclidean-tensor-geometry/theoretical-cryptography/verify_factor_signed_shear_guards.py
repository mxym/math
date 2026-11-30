"""Coherent rank-one shear matching and local signed data-guard folds."""
if not __debug__:
    raise RuntimeError("Run Python in normal mode.")
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, affine_forms, average,
      gauss, ix, lin, mul, odd, out, rank, sample_poly, subst)
from verify_factor_constrained_activation_hulls import apply,independent,space
from verify_factor_signed_gauss_census import census,residuals
from verify_factor_affine_quadratic_guards import delta,sh
from verify_factor_filtered_gauss_transport import decompose,reverse,Image,tagged,analysis,strata
from verify_factor_pfaffian_radical_lifts import degree_two_generators,refine

def v_candidates(B,v,d):
    coeff=defaultdict(list)
    for i,j in combinations(range(d),2):
        for p in delta(B[i][j],v):coeff[p].append((i,j))
    if not coeff:return None
    options=None
    for E in coeff.values():
        R=[0]*d
        for i,j in E:R[i]^=1<<j;R[j]^=1<<i
        if rank(R)!=2:return []
        opts=set(space(independent(R)))-{0}
        options=opts if options is None else options&opts
        if not options:return []
    return sorted(options)

def phase_value(F,a,d,y,z):
    return out(F,y|(z<<a))

def xorf(polys):
    t=set()
    for p in polys:t^=p
    return t

def matvec(B,U,d):
    return [xorf(mul(p,u) for p,u in zip(row,U) if p and u) for row in B]

def tri_form(B,U,d):
    return xorf(mul(B[i][j],mul(U[i],U[j])) for i,j in combinations(range(d),2)
                if B[i][j] and U[i] and U[j])

def shear_transport(B,L,C,a,d,lam,v,degu=1,degs=1):
    assert v
    Bl=[[sh(p,lam) if p else set() for p in row] for row in B]
    Ll=[sh(p,lam) for p in L]
    tag,e=tagged()
    IL=Image()
    E=list(combinations(range(d),2))
    def pack(P):
        return sum(e((j,t)) for j,p in enumerate(P) for t in p)
    _,D=affine(((v,0),),d)
    Ub=[sum(1<<u for u in t) for k in range(degu+1) for t in combinations(range(a),k)]
    Sb=[sum(1<<u for u in t) for k in range(degs+1) for t in combinations(range(a),k)]
    nU=len(Ub)
    def decode(lab):
        G=[set() for _ in range(d)]
        for k in ix(lab):
            j,r=divmod(k,nU);p=Ub[r]
            for i in ix(D[j]):G[i].symmetric_difference_update({p})
        return G
    for j,b in enumerate(D):
        T=[xorf(row[i] for i in ix(b)) for row in Bl]
        V=[(T[i] if v>>k&1 else set()) ^ (T[k] if v>>i&1 else set()) for i,k in E]
        for k,m in enumerate(Ub):IL.add(pack([mul(w,{m}) for w in V]),j*nU+k)
    difference=[B[i][j]^Bl[i][j] for i,j in E]
    q,u0=IL.reduce(pack(difference))
    if q:return None,False
    N=IL.kernel
    u=decode(u0)
    def Lsh(U):
        T=matvec(Bl,U,d)
        c=tri_form(Bl,U,d)^xorf(mul(b,x) for b,x in zip(Ll,U) if b and x)
        return [b^(c^T[i] if v>>i&1 else set()) for i,b in enumerate(Ll)]
    L0=Lsh(u)
    f=[b^q for b,q in zip(L,L0)]
    IL=Image();tag,e=tagged()
    for k,t in enumerate(N):
        LL=Lsh(decode(u0^t))
        IL.add(pack([a^b for a,b in zip(LL,L0)]),k)
    nS=len(Sb);sn=len(N)
    for j in range(d):
        for k,p in enumerate(Sb):IL.add(pack([mul(b[j],{p}) for b in B]),sn+j*nS+k)
    q,z0=IL.reduce(pack(f))
    if q:return None,True
    zU=z0&((1<<sn)-1)
    zz=z0>>sn
    u=decode(u0^apply(N,zU))
    S=[set() for _ in range(d)]
    for j in ix(zz):
        k,t=divmod(j,nS);S[k].add(Sb[t])
    L0=Lsh(u)
    assert [a^b for a,b in zip(L0,matvec(B,S,d))]==L
    h=delta(C,lam)^tri_form(B,S,d)^xorf(mul(b,s) for b,s in zip(L0,S) if b and s)
    return (u,S,h),True

def check_shear(P,a,d,lam,v,U,S,H):
    ty=[(lin(1<<i)^({0} if lam>>i&1 else set())) for i in range(a)]
    tz=[lin(1<<(a+i))^s for i,s in enumerate(S)]
    look=xorf(tz[i] for i in ix(v))
    tf=ty+[z^mul(u,look) for z,u in zip(tz,U)]
    assert subst(P,tf)^P==H

def exhaustive_small():
    rng=Random(390)
    cnt=Counter()
    for run in range(72):
        b=run%3==0
        a,d=(rng.randrange(1,3),2) if b else (rng.randrange(1,3),rng.randrange(2,5))
        lam=rng.randrange(1,1<<a);v=rng.randrange(1,1<<d)
        F0=set()
        for k in range(3):
            for z in combinations(range(d),k):
                p=sum(1<<(a+j) for j in z)
                F0|={u|p for u in sample_poly(a,rng,2)}
        B,L,C=decompose(F0,a,d)
        _,WW=affine(((v,0),),d)
        Uspace=space(WW)
        if b:
            # Independent brute interpolation of affine vector functions by values.
            from itertools import product
            Useq=product(Uspace,repeat=a+1)
            Sseq=list(product(range(1<<d),repeat=a+1))
        else:
            Useq=[(u,) for u in Uspace]
            Sseq=[(s,) for s in range(1<<d)]
        found=False
        for U in Useq:
            us=[U[0] ^ (xorf_int(U[j+1] for j in ix(y)) if b else 0)
                for y in range(1<<a)]
            for S in Sseq:
                ss=[S[0] ^ (xorf_int(S[j+1] for j in ix(y)) if b else 0)
                    for y in range(1<<a)]
                ok=True
                for y in range(1<<a):
                    def diff(z):
                        z0=z^ss[y]
                        z1=z0^(us[y] if odd(v&z0) else 0)
                        return phase_value(F0,a,d,y^lam,z1)^phase_value(F0,a,d,y,z)
                    if len({diff(z) for z in range(1<<d)})>1:
                        ok=False;break
                if ok:found=True;break
            if found:break
        sol,flag=shear_transport(B,L,C,a,d,lam,v,int(b),int(b))
        assert bool(sol)==found
        if sol:check_shear(F0,a,d,lam,v,*sol)
        cnt[bool(b),found]+=1
    assert sum(c for (b,found),c in cnt.items() if found)>0
    return 72,sorted(cnt.items())

def xorf_int(items):
    t=0
    for i in items:t^=i
    return t

def legit():
    out=[]
    for m in (1,2,8,24):
        a,d=3,2*m+2
        phi={5}
        for j in range(m+1):phi.add(3<<(a+2*j))
        for j in range(1,m+1):
            phi.add(3|(1<<a)|(1<<(a+2*j+1)))
        B,L,C=decompose(phi,a,d)
        # λ toggles y0, the readout is z0. Constant data linear part cannot
        # match the y1-dependent discrepancy visible when y0=1.
        assert 1 in v_candidates(B,1,d)
        sol,flag=shear_transport(B,L,C,a,d,1,1,1,1)
        assert flag and sol and sol[-1]=={4}
        check_shear(phi,a,d,1,1,*sol)
        assert all(shear_transport(B,L,C,a,d,1,v,0,1)[0] is None
                   for v in v_candidates(B,1,d))
        _,p,_=census(phi,a,d,m+1)
        assert p==F(1,2)
        out.append((m,d,m+1,p))
    return out

def data_restrict(F,a,d,v,b):
    x,D=affine(((v,b),),d)
    return subst(F,[lin(1<<i) for i in range(a)]+affine_forms(x,D,a,d))

def foldone(F,a,d,g,lambda0,h):
    assert all(t.bit_count()<=1 for t in h)
    p=1<<next(ix(lambda0))
    eq=affine([(p,0),(sum(t for t in h if t),int(0 in h))],a)
    if eq is None:return None
    b,B=eq;n=len(B)
    c=a-1-n;assert c in (0,1)
    return subst(F,affine_forms(b,B,0,a)+[lin(1<<(n+j)) for j in range(d)]),n,d,g-c

def greed(HS):
    S=0
    while True:
        C=Counter(i for t in {x&~S for h in HS for x in h}
                  if t.bit_count()>1 for i in ix(t))
        if not C:return sorted(ix(S))
        i=max(C,key=lambda i:(C[i],-i));S|=1<<i

def quantified_global():
    expect={(9,0):(36,0),(9,1):(42,0),(12,0):(48,0),(12,1):(53,2)}
    out=[]
    for w,f,a,d,g in residuals():
        for flip in (0,1):
            B,L,C=decompose(f,a,d)
            cnt=pol=0
            for j in range(a):
                lam=1<<j
                for v in v_candidates(B,lam,d) or []:
                    ans,p=shear_transport(B,L,C,a,d,lam,v)
                    cnt+=1;pol+=p
                    assert ans is None
            assert (cnt,pol)==expect[w,flip]
            out.append((w,flip,cnt,pol))
            f,a,d=reverse(f,a,d),d,a
    return out

def echo(quick):
    exp={9:[(10016,7,5),(44224,9,6)],12:[(2042640,13,9),(414144,12,9)]}
    values={9:[(F(2733,16384),F(25625,16384)),(F(3885,16384),F(28415,8192))],
           12:[(F(10223,65536),F(514985,65536)),(F(13979,131072),F(265027,65536))]}
    out=[]
    for w,f,a,d,g in residuals():
        v0=65536 if w==9 else 20
        assert v0 in v_candidates(decompose(f,a,d)[0],16384 if w==9 else 1,d)
        if quick and w==12:continue
        bids=[];S=F(0)
        for b in (0,1):
            f0,A,D,G=data_restrict(f,a,d,v0,b),a,d-1,g-1
            _,V,Sh,H,_,_,_,_=analysis(f0,A,D,1)
            branch_with_shift=(b==(0 if w==9 else 1))
            assert len(V)==int(branch_with_shift)
            if V:
                assert (V[0],H[0])==((16384,{0,1024,65536}) if w==9 else (1,{16}))
                # The one-data-readout phase is rechecked, not inferred from a global radical.
                ty=[lin(1<<i)^({0} if V[0]>>i&1 else set()) for i in range(A)]
                tz=[lin(1<<(A+j))^sh0 for j,sh0 in enumerate(Sh[0])]
                assert subst(f0,ty+tz)^f0==H[0]
                f0,A,D,G=foldone(f0,A,D,G,V[0],H[0])
            O=analysis(f0,A,D,1)
            N=analysis(f0,A,D,2)
            _,vec=degree_two_generators(O[4],N[4],A)
            qs=[N[-1](0,u) for u in vec]
            guards=greed(O[5]);Q=F(0);E=F(0);hist=Counter()
            for x,T in strata(O[5],guards,A):
                Fs=affine_forms(x,T,0,A)
                for y,R in refine([subst(p,Fs) for p in qs],x,T,Counter()):
                    n=len(R);hist[n]+=1
                    f1=subst(f0,affine_forms(y,R,0,A)+[lin(1<<(n+j)) for j in range(D)])
                    _,sig,env=census(f1,n,D,0)
                    W=F(2)**(G-A+n)
                    Q+=W*sig;E+=W*env
            cnt=sum(v*(1<<n) for n,v in hist.items())
            assert (cnt,max(hist),G-A+max(hist))==exp[w][b]
            assert (Q,E)==values[w][b]
            S+=Q
            bids.append((b,len(V),cnt,max(hist),G-A+max(hist),Q,E))
        assert S==({9:F(3309,8192),12:F(34425,131072)}[w])
        out.append((w,bids,S))
    return out

if __name__=="__main__":
    import sys
    assert all(x in {"--quick","--skip-global"} for x in sys.argv[1:])
    print("complete small shear search:",exhaustive_small(),flush=True)
    print("exact large physical shear fixtures:",legit(),flush=True)
    if "--skip-global" not in sys.argv:print("checked global coordinate flip class:",quantified_global(),flush=True)
    print("complete physical guarded signed folds:",echo("--quick" in sys.argv),flush=True)
    print("signed shears and guarded folds: exact PASS")
