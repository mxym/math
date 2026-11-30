"""Exact checks of greedy block cubic descent and signed conditional Gauss."""
if not __debug__:
    raise RuntimeError("Run Python without -O.")
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

def ix(mask):
    while mask:
        b=mask&-mask;mask^=b
        yield b.bit_length()-1

def odd(mask):return mask.bit_count()&1

def rank(rows):
    p={}
    for r in rows:
        while r and r.bit_length() in p:r^=p[r.bit_length()]
        if r:p[r.bit_length()]=r
    return len(p)

def affine(rows,n):
    piv={}
    for row,bit in rows:
        while row and row.bit_length() in piv:
            a,b=piv[row.bit_length()]
            row^=a;bit^=b
        if row:piv[row.bit_length()]=row,bit
        elif bit:return None
    def solve(x,homo):
        for i,(a,b) in sorted(piv.items()):
            if odd(a&x)!=(0 if homo else b):x^=1<<(i-1)
        return x
    return solve(0,False),[solve(1<<j,True) for j in range(n) if j+1 not in piv]

def mul(P,Q):
    p=set()
    for x in P:
        for y in Q:
            p.symmetric_difference_update({x|y})
    return p

def out(P,x):return sum((t&x)==t for t in P)&1

def subst(P,forms):
    v=set()
    for term in P:
        q={0}
        for j in ix(term):q=mul(q,forms[j])
        v^=q
    return v

def lin(z):return {1<<i for i in ix(z)}

def addcols(cols):
    a=0
    for q in cols:a^=q
    return a

def affine_forms(o,bases,shift,d):
    return [{1<<(shift+k) for k,w in enumerate(bases) if w>>i&1}
        ^ ({0} if o>>i&1 else set()) for i in range(d)]

def bit_forms(polynomials):
    return [sum(1<<i for i,s in enumerate(polynomials) if t in s)
            for t in sorted(set().union(*polynomials))]

def polar(q,a,b):return out(q,a)^out(q,b)^out(q,a^b)^int(0 in q)

def sample_poly(n,rng,deg=2):
    return {sum(1<<j for j in role) for k in range(deg+1)
            for role in combinations(range(n),k) if rng.randrange(7)<(3 if k<3 else 1)}

def average(P,n):return F(sum(1-2*out(P,x) for x in range(1<<n)),1<<n)

def phase_data(n,d,h,q,U,V,M,Fy,Fz):
    yl=[lin(1<<i) for i in range(n)]
    z=[lin(1<<(n+i)) for i in range(d)]
    S=[]
    for j in range(h):
        terms={1<<(n+i) for i in range(d) if M[i]>>j&1}
        terms|={1<<i for i in range(n) if Fy[i]>>j&1}
        if Fz>>j&1:terms.add(0)
        for i in range(n):
            if U[i]>>j&1:terms^=mul(yl[i],{1<<(n+a) for a in ix(V[i])})
        S.append(terms)
    return S

def cubic_descent():
    rng=Random(381)
    hist={}
    intact=0
    for trial in range(144):
        n,d,h=(rng.randrange(2,6) for _ in range(3))
        U=[rng.getrandbits(h) for _ in range(n)]
        V=[rng.getrandbits(d) for _ in range(n)]
        q=sample_poly(h,rng)-{0}
        if trial>=136:
            n=d=h=4
            U=V=[1<<i for i in range(4)]
            q={3,12}^lin(rng.getrandbits(4))
        elif trial%3==0: # Parallel groups with high full rank and zero witness are frequent.
            V=[rng.getrandbits(d)]*n
        C=[[polar(q,u,v) for v in U] for u in U]
        G=[]
        def valid(I):
            return rank(V[i] for i in I)==len(I)==rank(sum(C[i][j]<<j for j in I) for i in I)
        while True:
            p=next(((i,j) for i,j in combinations(range(n),2)
                    if i not in G and j not in G and valid(G+[i,j])),None)
            if p is None:break
            G.extend(p)
        m=len(G);hist[m]=hist.get(m,0)+1
        M=[rng.getrandbits(h) for _ in range(d)]
        Fy=[rng.getrandbits(h) for _ in range(n)];c=rng.getrandbits(h)
        R=sample_poly(n+d,rng,3)
        K=phase_data(n,d,h,q,U,V,M,Fy,c)
        full=subst(q,K)^R
        intact+=max((j.bit_count() for j in full),default=0)>3

        gs=[U[i] for i in G]
        rows=[sum(polar(q,u,v)<<j for j,v in enumerate(gs)) for u in gs]
        def project_coords(u):
            s,free=affine(zip(rows,[polar(q,g,u) for g in gs]),m)
            assert not free
            return s
        rr=(lin(1<<i) for i in range(n))
        y=list(rr)
        orig=F(0);ans=F(0)
        # Restrict to each actual independent readout fibre, not a postselection.
        for b in range(1<<m):
            base,dirs=affine(((V[j],b>>i&1) for i,j in enumerate(G)),d)
            assert len(dirs)==d-m
            zforms=affine_forms(base,dirs,n,d)
            forms=y+zforms
            K1=[subst(p,forms) for p in K]
            Rp=subst(R,forms)
            coords=[project_coords(1<<j) for j in range(h)]
            X=[set() for _ in range(m)]
            for a,row in enumerate(K1):
                for i in ix(coords[a]):X[i]^=row
            W=[row.copy() for row in K1]
            for i,g in enumerate(gs):
                for j in ix(g):W[j]^=X[i]
            Qp=subst(q,W)^Rp
            assert max((j.bit_count() for j in Qp),default=0)<=3
            check={0} if out(q,0) else set()
            check|={1<<i for i,g in enumerate(gs) if out(q,g)}
            check|={(1<<i)|(1<<j) for i,j in combinations(range(m),2) if polar(q,gs[i],gs[j])}
            Rebuilt=subst(check,X)^Qp
            P1=subst(full,forms)
            assert Rebuilt==P1
            orig+=average(P1,n+d-m)
            for mode in range(1<<m):
                cs=average(check^lin(mode),m)
                assert abs(cs)==F(1,1<<(m//2))
                g=Qp.copy()
                for i in ix(mode):g^=X[i]
                assert max((j.bit_count() for j in g),default=0)<=3
                ans+=cs*average(g,n+d-m)
        assert ans==orig==(1<<m)*average(full,n+d)
    assert hist[0] and hist[2] and hist[4]==8 and intact>0
    return sorted(hist.items()),intact

def gauss(P):
    P=set(P);nw=0
    while (sq:=next((t for t in P if t.bit_count()==2),None)) is not None:
        a=sq&-sq;b=sq^a
        L={s^a for s in P if s&a and not s&b}
        R={s^b for s in P if s&b and not s&a}
        P={s for s in P if not s&sq}^mul(L,R); nw+=1
    if P-{0}:return F(0)
    return F(-1 if 0 in P else 1,1<<nw)

def blocks(Q0,dirs,values,n):
    sign=Q0.copy();env=F(1)
    active=[]
    for (u,c),(a,b) in zip(dirs,values):
        if not u:
            x=(a,b)[c]
            if x<0:sign^={0}
            env*=abs(x)
            continue
        if not (a or b):return F(0),F(0),0
        e=max(abs(a),abs(b));env*=e
        s=(int(a<0),int(b<0))
        if s[c]:sign^={0}
        if s[0]!=s[1]:sign^=lin(u)
        if abs(a)!=abs(b):
            ra,rb=abs(a)/e,abs(b)/e
            assert min(ra,rb)<=F(1,2)
            active.append((u,c,ra,rb))
    if not env:return F(0),F(0),0
    basis=[];screen=env
    for u,c,a,b in sorted(active,key=lambda item:item[-2]+item[-1]):
        if rank(basis+[u])>len(basis):basis.append(u);screen*=(a+b)/2
    k=len(basis);s=F(0)
    for h in range(1<<k):
        w,L=affine(((v,h>>i&1) for i,v in enumerate(basis)),n)
        assert len(L)==n-k
        g=gauss(subst(sign,affine_forms(w,L,0,n)))
        for u,c,a,b in active:g*=(a,b)[odd(w&u)^c]
        s+=g
    return env*s/(1<<k),screen,k

def conditional_trials():
    rng=Random(3812);count=0;signed=0
    for _ in range(420):
        n,l=rng.randrange(1,8),rng.randrange(1,8)
        Q0=sample_poly(n,rng)
        d=[(rng.getrandbits(n),rng.getrandbits(1)) for j in range(l)]
        T=[]
        for t in range(l):
            r=rng.randrange(1,6)
            Q=[sample_poly(r,rng),sample_poly(r,rng)]
            row=tuple(gauss(q) for q in Q)
            assert row==tuple(average(q,r) for q in Q)
            T.append(row);signed+=any(x<0 for x in row)
        got,screen,k=blocks(Q0,d,T,n)
        direct=F(0)
        for x in range(1<<n):
            z=F(1-2*out(Q0,x))
            for (u,c),(a,b) in zip(d,T):z*=(a,b)[odd(u&x)^c]
            direct+=z
        assert abs(got)<=screen and got==direct/(1<<n)
        count+=1
    assert signed>0
    return count,signed

def physical_fixtures():
    # First verify the local Fourier gauge on both control values and all inputs.
    q={3}
    H=lambda x:[sum((1-2*odd(i&j))*x[i] for i in range(4)) for j in range(4)]
    for a,b,h,c in product((0,1),repeat=4):
        u=c*(a+2*b)
        v=H([1-2*(out(q,x)^odd(x&u)) for x in range(4)])
        v=H([w*(1-2*(out(q,x)^odd(x&((u>>1)+2*(u&1))))) for x,w in enumerate(v)])
        cphase=1-2*(c*(a*b^(a*b*h)))
        assert [cphase*w for w in v]==[8*(1-2*(c*a*b*h)),0,0,0]
    for r in (1,2,5,16,64,256):
        u=(1<<(r+3))-1 # a dense shared readout, not independent parities
        tested,screen,k=blocks(set(),[(u,0)]*r,[(F(1,2),F(1,4))]*r,r+3)
        assert k==1 and (1<<r)*tested==(1+F(1,1<<r))/2
        assert (1<<r)*screen==F(3,4)
    for r in (1,2,4,7):
        tested,screen,k=blocks(set(),[(1<<i,0) for i in range(r)],[(F(1),F(1,2))]*r,r)
        assert k==r and tested==screen==F(3,4)**r
    return 6,4

if __name__=="__main__":
    print("cubic descent, sizes and originally quartic:",cubic_descent())
    print("signed conditional Gauss, trials and negative local rows:",conditional_trials())
    print("physical exponential normalizers and sharp bound cases:",physical_fixtures())
    print("terminal cubic blocks: exact PASS")
