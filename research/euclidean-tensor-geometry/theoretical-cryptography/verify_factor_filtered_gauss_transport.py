"""Exact filtered transport discovery and radical-support contraction."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode, not -O.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, affine_forms, average, gauss,
      ix, lin, mul, odd, out, rank, sample_poly, subst)
from verify_factor_constrained_activation_hulls import apply, independent, space
from verify_factor_signed_gauss_census import census, residuals
from verify_factor_affine_quadratic_guards import delta, sh


class Image:
    def __init__(self):
        self.piv={}
        self.kernel=[]
    def reduce(self,x):
        inv=rest=0
        while x:
            i=x.bit_length()
            if i in self.piv:
                u,t=self.piv[i];x^=u;inv^=t
            else:
                h=1<<(i-1);x^=h;rest^=h
        return rest,inv
    def add(self,x,i):
        a,b=self.reduce(x);b^=1<<i
        if a:self.piv[a.bit_length()]=a,b
        else:self.kernel.append(b)

def maskset_wrap(a):
    N={}
    def e(z,t):
        k=(z,t)
        if k not in N:N[k]=len(N)
        return 1<<N[k]
    return e

def ker_cols(cols,n):
    Eq={}
    for i,x in enumerate(cols):
        for j in ix(x):Eq[j]=Eq.get(j,0)^(1<<i)
    return affine(((x,0) for x in Eq.values()),n)[1]


def tagged():
    tags={}
    def code(key):
        if key not in tags:tags[key]=len(tags)
        return 1<<tags[key]
    return tags,code

def filtration(R,polys,columns,tags,code,IL=None):
    D=max((m.bit_count() for p in polys for m in p),default=0)
    for j in range(D-1,-1,-1):
        if j==0 and IL is not None:
            im=IL
        else:
            mask=sum(1<<t for (i,p),t in tags.items() if p.bit_count()>=j)
            im=Image()
            for k,col in enumerate(columns):im.add(col&mask,k)
        C=[]
        for v in R:
            b=0
            for i,p in enumerate(polys):
                for t in delta(p,v):
                    if t.bit_count()>=j:b^=code((i,t))
            C.append(im.reduce(b)[0])
        R=[apply(R,v) for v in ker_cols(C,len(R))]
    return R

def decompose(f,a,d):
    B=[[set() for _ in range(d)] for _ in range(d)]
    L=[set() for _ in range(d)]
    C=set()
    for t in f:
        y,z=t&((1<<a)-1),t>>a
        assert z.bit_count()<=2
        if not z:C.add(y)
        elif z.bit_count()==1:L[next(ix(z))].add(y)
        else:
            i,j=ix(z)
            B[i][j].add(y);B[j][i].add(y)
    return B,L,C

def analysis(f,a,d,shift_deg=1):
    B,L,C=decompose(f,a,d)
    P=filtration([1<<i for i in range(a)],
          [B[i][j] for i,j in combinations(range(d),2)],[],*tagged())
    tags,e=tagged()
    IL=Image()
    basis=[sum(1<<i for i in k) for q in range(shift_deg+1)
            for k in combinations(range(a),q)]
    sz=len(basis);cols=[]
    for j in range(d):
        for k,t in enumerate(basis):
            bits=0
            for i in range(d):
                for v in mul(B[i][j],{t}):bits^=e((i,v))
            cols.append(bits);IL.add(bits,j*sz+k)
    def pack(vect):
        x=0
        for i,f in enumerate(vect):
            for t in f:x^=e((i,t))
        return x
    def shiftdecode(x):
        s=[set() for _ in range(d)]
        for i in ix(x):
            j,k=divmod(i,sz);s[j].add(basis[k])
        return s
    def phase(v,s):
        R=delta(C,v)
        for i in range(d):
            R^=mul(sh(L[i],v),s[i])
            for j in range(i+1,d):
                if B[i][j] and s[i] and s[j]:R^=mul(B[i][j],mul(s[i],s[j]))
        return R
    def solve(v):
        q,x=IL.reduce(pack([delta(p,v) for p in L]))
        return None if q else shiftdecode(x)
    V=filtration(P.copy(),L,cols,tags,e,IL)
    shifts=[solve(v) for v in V]
    assert all(s is not None for s in shifts)
    h=[phase(v,s) for v,s in zip(V,shifts)]
    K=[shiftdecode(x) for x in IL.kernel]
    return P,V,shifts,h,K,[phase(0,s) for s in K],solve,phase
def aff_forceds(polys,a):
    E=maskset_wrap(a)
    IL=Image()
    for i,q in enumerate(polys):
        h=0
        for t in q:
            if t.bit_count()>=2:h^=E(0,t)
        IL.add(h,i)
    eqs=[]
    for s in IL.kernel:
        q=set()
        for i in ix(s):q^=polys[i]
        assert all(m.bit_count()<=1 for m in q)
        eqs.append((sum(t for t in q if t),int(0 in q)))
        # each degree-one monomial is itself the coefficient coordinate
    rowrank=rank([a for a,b in eqs])
    oth=affine(eqs,a)
    return len(IL.piv),rowrank,oth,eqs

def reverse(f,a,d):return {((t&((1<<a)-1))<<d)|(t>>a) for t in f}

def fn_yz(F,a,d,y,z):return out(F,y|(z<<a))

def moved(z,y,s):
    return z^sum(out(p,y)<<j for j,p in enumerate(s))

def verify_signed_transport(F,a,d,v,s,h):
    # Coefficient verification on the actual ANF, independently of the h formula.
    yforms=[{1<<i}^({0} if v>>i&1 else set()) for i in range(a)]
    zforms=[p^{1<<(a+i)} for i,p in enumerate(s)]
    assert subst(F,yforms+zforms)^F==h

def random_check():
    rng=Random(386)
    for tr in range(84):
        a,d=rng.randrange(1,5),rng.randrange(1,5)
        shift=tr%3
        F0=set()
        for k in range(3):
            for z in combinations(range(d),k):
                u=sum(1<<(a+j) for j in z)
                F0|={u|p for p in sample_poly(a,rng,3) if rng.randrange(3)}
        if tr%3==0:
            F0={m for m in F0 if (m>>a).bit_count()<2 or not m&1} # nontrivial periods
        B,L,C=decompose(F0,a,d)
        P,V,S,H,K,HH,sol,phase=analysis(F0,a,d,shift)
        PP=[w for w in range(1<<a) if all(not delta(B[i][j],w) for i,j in combinations(range(d),2))]
        assert set(space(P))==set(PP)
        assert set(space(V))=={v for v in PP if sol(v) is not None}
        for v,s,h in zip(V,S,H):verify_signed_transport(F0,a,d,v,s,h)
        for s,h in zip(K,HH):verify_signed_transport(F0,a,d,0,s,h)
        u=space(V)
        for y in range(1<<a):
            tab=F(sum(1-2*fn_yz(F0,a,d,y,z) for z in range(1<<d)),1<<d)
            if any(out(h,y) for h in HH):assert tab==0
        if tr%7==0 and K:
            s,t=rng.choice(K),rng.choice(K)
            assert phase(0,[x^y for x,y in zip(s,t)])==phase(0,s)^phase(0,t)
    return 84

def fixed_first(P,levels,s):
    Q=set();mask=(1<<levels)-1
    for m in P:
        if m&mask&s==m&mask:Q.symmetric_difference_update({m>>levels})
    return Q

def orbit(F0,a,d,V,H):
    C=[]
    W=list(V)
    for i in range(a):
        u=1<<i
        if rank(W+[u])>len(W):W.append(u);C.append(u)
    t=len(C)
    signs=set();Y=affine_forms(0,C,0,a)
    R=subst(F0,Y+[{1<<(t+j)} for j in range(d)])
    for j,(v,h) in enumerate(zip(V,H)):
        signs^=mul({1<<(t+j)},subst(h,Y))
        for i in ix(v):Y[i]^={1<<(t+j)}
    if any((x>>t).bit_count()>2 for x in signs):return None
    ans=F(0)
    for u in range(1<<t):
        ans+=gauss(fixed_first(signs,t,u))*gauss(fixed_first(R,t,u))
    return ans/(1<<t),t

def hidden_fixture():
    cases=[]
    for m in (2,4,12,24):
        a=m+2;d=2*m+2
        t0,t1=1<<m,1<<(m+1)
        F0={(3<<j) for j in range(0,m,2)}
        for i in range(m):
            x=1<<(a+2*i);u=1<<(a+2*i+1)
            F0|={x|u,(1<<i)|t0|u}
        F0|={t0|t1|(3<<(a+2*m))}
        # An invertible public change of coordinates hides the s-period space.
        rng=Random(38600+m)
        A=[1<<k for k in range(a)]
        for j in range(6*a):
            i,k=rng.sample(range(a),2);A[i]^=A[k]
        F0=subst(F0,[lin(x) for x in A]+[{1<<(a+i)} for i in range(d)])
        P,V,S,H,K,HH,sol,_=analysis(F0,a,d)
        assert len(P)==len(V)==m
        assert not analysis(F0,a,d,0)[1] # no nonzero transported shift with a constant data displacement
        assert all(max((w.bit_count() for w in h),default=0)<=1 for h in H)
        v,n=orbit(F0,a,d,V,H)
        const=F(2)**(3*m//2)
        assert n==2 and v*const==F(7,8)
        for v0,s,h in zip(V,S,H):verify_signed_transport(F0,a,d,v0,s,h)
        cases.append((m,3*m//2,n))
    return cases

def strata(H,guards,a):
    mask=sum(1<<j for j in guards)
    assert all((x&~mask).bit_count()<=1 for h in H for x in h)
    for k in range(1<<len(guards)):
        g=sum(((k>>q)&1)<<j for q,j in enumerate(guards))
        equations=[]
        for h in H:
            q=set()
            for t in h:
                if t&mask&g==t&mask:q.symmetric_difference_update({t&~mask})
            assert all(x.bit_count()<=1 for x in q)
            equations.append((sum(x for x in q if x),int(0 in q)))
        ans=affine(equations+[(1<<j,(g>>j)&1) for j in guards],a)
        if ans is not None:yield ans

def constrained_census(f,a,d,g,H,guards):
    stats=Counter()
    tot=F(0);envelope=F(0)
    for b,B in strata(H,guards,a):
        n=len(B)
        stats[n]+=1
        phase=subst(f,affine_forms(b,B,0,a)+[{1<<(n+j)} for j in range(d)])
        _,p,q=census(phase,n,d,0)
        w=F(2)**(g-a+n)
        tot+=w*p;envelope+=w*q
    return stats,tot,envelope

GUARDS={9:[0,1,5,6,7,12,13,19,20],
        12:[0,3,8,10,12,13,17,18,20,22,26]}
EXP={9:({4:2,5:11,6:30,7:56,8:75,9:67,10:36,11:10,12:1},
        124416,F(3309,8192),F(104859,16384)),
     12:({5:12,6:58,7:144,8:258,9:360,10:396,11:352,12:252,13:140,14:58,15:16,16:2},
         5184000,F(34425,131072),F(3231687,262144))}

def actual(quick=False):
    out=[]
    for w,phase,a,d,g in residuals():
        P,V,S,H,K,D,sol,_=analysis(phase,a,d)
        assert not V and not P
        assert len(K)==len(D)==({9:10,12:13}[w])
        assert aff_forceds(D,a)[1]==0
        for k,h in zip(K,D):verify_signed_transport(phase,a,d,0,k,h)
        pp,vv,_,_,kk,dd,_,_=analysis(reverse(phase,a,d),d,a)
        assert len(pp)==({9:4,12:6}[w]) and not vv
        assert len(kk)==({9:31,12:14}[w])
        if quick and w==12:continue
        h,x,y=constrained_census(phase,a,d,g,D,GUARDS[w])
        cnt=sum(r*(1<<t) for t,r in h.items())
        assert (dict(h),cnt,x,y)==EXP[w]
        out.append((w,len(GUARDS[w]),cnt,max(h),g-a+max(h),x,y))
    return out

if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    print("complete shift space versus fixed-direction solves:",random_check(),flush=True)
    print("hidden affine transports and paid scale:",hidden_fixture(),flush=True)
    print("exact signed radical-support replay:",actual("--quick" in sys.argv),flush=True)
    print("filtered data translations and signed radical support: exact PASS")
