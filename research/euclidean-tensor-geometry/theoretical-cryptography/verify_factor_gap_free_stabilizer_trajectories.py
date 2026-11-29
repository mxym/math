"""Exact finite checks for the deterministic gap-free stabilizer simulator.

Independent literal mixture-Bell amplitudes, XOR convolution, and Pauli fourth
moments; finite-field quadrature; robust span; subnormalized block shrinkage.
No third-party dependencies. Run normally, not with -O.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

Z=(0,0)
def add(a,b):
    return a[0]+b[0],a[1]+b[1]
def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):
    return a[0],-a[1]
def sc(a,n):
    return a[0]*n,a[1]*n
def nrm(a):
    return a[0]**2+a[1]**2
def phase(k):
    return ((1,0),(0,1),(-1,0),(0,-1))[k%4]
def par(x):
    return -1 if x.bit_count()%2 else 1
def pairing(g,p,n):
    a,b=g>>n,g&((1<<n)-1)
    x,z=p>>n,p&((1<<n)-1)
    return par((a&z)^(b&x))

def gs(vs):
    out=Z
    for v in vs:
        out=add(out,v)
    return out

def numerators(vecs,n):
    Q=1<<n
    dr={}
    for a,b in product(range(Q),repeat=2):
        v=gs(mul(u.get(a,Z),conj(u.get(b,Z))) for u in vecs)
        if v!=Z: dr[a,b]=v
    tr=sum(dr.get((a,a),Z)[0] for a in range(Q))
    c=defaultdict(lambda:Z)
    for ((a,b),u),((A,B),v) in product(dr.items(),repeat=2):
        if a^b!=A^B: continue
        k=a^A,a^b
        c[k]=add(c[k],mul(u,v))
    assert all(u[1]==0 for u in c.values())
    b=Counter()
    for ((u,d),r),((v,e),s) in product(c.items(),repeat=2):
        if d==e: b[u^v,d]+=r[0]*s[0]
    assert sum(abs(z[0]) for z in c.values()) <= (Q*tr)**2
    assert sum(map(abs,b.values()))<=sum(abs(x[0]) for x in c.values())**2
    return dr,tr,b

def bell_direct(vecs,n):
    Q=1<<n
    out=[]
    for x,z in product(range(Q),repeat=2):
        out.append(sum(nrm(gs(sc(mul(u.get(a,Z),v.get(a^x,Z)),par(a&z))
                              for a in range(Q)))
                       for u,v in product(vecs,repeat=2)))
    return out

def data(rng,n,near=None):
    Q=1<<n
    if near is not None:
        # Mixed rational state with a frozen diagonal code witness and tiny
        # nonzero contamination, but no uniqueness promise on that code.
        H=1<<near
        M=4000
        u={i:(M*rng.choice((1,-1,2)),M*rng.choice((0,1))) for i in range(H)}
        v={i:(M*rng.choice((1,-1)),0) for i in range(H)}
        for row in (u,v):
            row[rng.randrange(H,Q)]=(1,-1)
        return u,v
    A=rng.sample(range(Q),rng.randint(1,min(Q,5)))
    return tuple({i:(rng.randrange(-4,5),rng.randrange(-4,5)) for i in A}
                 for _ in range(rng.choice((1,2,3))))

def pauli_expect(dr,n,g):
    Q=1<<n
    a,b=divmod(g,Q)
    d=gs(sc(dr.get((j,j^a),Z),par(j&b)) for j in range(Q))
    re,im=mul(d,phase((a&b).bit_count()))
    assert im==0
    return re

def full_case(vecs,n):
    Q=1<<n
    dr,tr,bs=numerators(vecs,n)
    B=bell_direct(vecs,n)
    assert sum(B)==Q*tr*tr
    P=[sum(B[u]*B[u^v] for u in range(Q*Q)) for v in range(Q*Q)]
    assert sum(P)==(Q*tr*tr)**2
    for v,t in enumerate(P):
        x,z=divmod(v,Q)
        direct=sum(w*par(d&z) for (i,d),w in bs.items() if i==x)
        assert t==Q*direct and t>=0
    for g in range(Q*Q):
        re=pauli_expect(dr,n,g)
        assert sum(t*pairing(g,v,n) for v,t in enumerate(P))==Q**2*re**4
    return tr,bs,P

def gf_mul(a,b,h,poly):
    v=0
    while b:
        if b&1: v^=a
        b>>=1;a<<=1
        if a>>h:a^=poly
    return v
def trace(a,h,poly):
    v=0
    for _ in range(h):
        v^=a;a=gf_mul(a,a,h,poly)
    assert v in (0,1)
    return v
def powering(n,h,poly):
    for a,b in product(range(1<<h),repeat=2):
        c=a; z=0
        for j in range(n):
            z|=trace(c,h,poly)<<j
            c=gf_mul(c,b,h,poly)
        yield z

def quadrature(tr,bs,n,h,poly):
    Q=1<<n
    W=Counter(powering(n,h,poly))
    assert sum(W.values())==1<<(2*h)
    bs0=max(abs(sum(v*par(z&s) for z,v in W.items()))
            for s in range(1,Q))
    eps=F(bs0,1<<(2*h))
    assert eps<=F(n-1,1<<h)
    w=Counter()
    for x in {x for x,d in bs}:
        for z,m in W.items():
            a=sum(b*par(z&d) for (u,d),b in bs.items() if u==x)
            assert a>=0
            w[Q*x+z]=m*a
    total=sum(w.values()); base=(1<<(2*h))*tr**4
    coeff=sum(map(abs,bs.values()))
    assert total and abs(total-base)<=eps*((1<<(2*h))*coeff)
    for g in range(Q*Q):
        a,b=divmod(g,Q)
        target=sum(v*par(b&x) for (x,d),v in bs.items() if d==a)
        pred=sum(v*pairing(g,p,n) for p,v in w.items())
        assert abs(F(pred,base)-F(target,tr**4))<=eps*F(coeff,tr**4)
    return len(w),bs0

def basis(xs):
    piv={}
    for x in xs:
        i=x
        while i:
            j=i.bit_length()-1
            if j not in piv:
                piv[j]=(i,x)
                break
            i^=piv[j][0]
    return [v[1] for v in piv.values()]
def spans(B):
    out={0}
    for b in B:
        out|={v^b for v in out}
    return out
def boot(weights,nn,R):
    total=sum(weights)
    V=Counter({i:R*p//total for i,p in enumerate(weights) if R*p//total})
    N=sum(V.values())
    assert F(R-N,R)<=F(len(weights),R)
    assert N>=1000*nn
    b=F(1,200*nn)
    k=(b*N).__floor__()+1
    V0=V.copy()
    peeled=[]
    for _ in range(k):
        B=basis(V)
        assert len(B)<=2*nn
        assert all(p in spans(B) for p in V)
        peeled.append(B)
        for p in B:
            V[p]-=1
            if not V[p]: del V[p]
    L=spans(basis(V))
    Lmass=F(sum(V0[p] for p in L),N)
    assert Lmass>=1-2*nn*(b+F(1,N))
    cert=0
    for g in range(1<<(2*nn)):
        # Checking all high-mass hyperplanes in the explicit finite cases
        # also checks their intersections, i.e. all possible witness spaces.
        cut=sum(o for p,o in V0.items() if pairing(g,p,nn)==-1)
        if cut<=b*N:
            assert any(all(pairing(g,p,nn)==1 for p in B) for B in peeled)
            assert all(pairing(g,p,nn)==1 for p in L)
            cert+=1
    G={g for g in range(1<<(2*nn)) if all(pairing(g,p,nn)==1 for p in L)}
    return G,cert,len(peeled)

def code_check(vecs,n,G0):
    Q=1<<n
    tr,_,P=full_case(vecs,n)
    G,c,p=boot(P,n,4000*Q)
    assert all(pairing(g,h,n)==1 for g,h in product(G,repeat=2))
    assert G0<=G
    dr,tr,_=numerators(vecs,n)
    # All witnesses used here have +Z or disjoint +X/+Y generators.
    mass=F(sum(pauli_expect(dr,n,g) for g in G0),tr*len(G0))
    good=F(sum(o for v,o in enumerate(P)
               if all(pairing(v,g,n)==1 for g in G0)),sum(P))
    assert good>=mass**4
    return c,p

def scrambled_data(rng,n):
    Q=1<<n
    U=[]
    for _ in range(2):
        logical=[(5000*rng.randrange(1,4),5000*rng.randrange(-2,3))
                 for _ in range(1<<(n-2))]
        row={a:mul(logical[a>>2],phase(int(bool(a&2))))
             for a in range(Q)}
        a=rng.randrange(Q)
        row[a]=add(row[a],(4,3))
        U.append(row)
    return U,spans((Q,2*Q+2))

def soft_checks(rng):
    def norm(u):
        return sum(x*x for x in u)
    cert=0
    for _ in range(1800):
        J=rng.randrange(1,13)
        A={j for j in range(J) if rng.randrange(3)==0}
        q=[];u=[]
        for j in range(J):
            s=F(rng.randrange(7),17)
            q.append((3*s,4*s))
            u.append(tuple(F(rng.randrange(-8,9),17) for _ in range(2)))
        t=F(rng.randrange(1,6),13)
        err=sum(norm(tuple(x-y for x,y in zip(q[j],u[j]))) for j in range(J))
        leak=sum(norm(u[j]) for j in range(J) if j not in A)
        inmove=F(0); sqnew=F(0)
        for j in range(J):
            s=sum(q[j])/7
            alpha=max(F(0),1-t/(5*s)) if s else F(0)
            x=q[j]; y=u[j]
            s1=norm(tuple(v-w for v,w in zip(x,y)))
            s2=norm(tuple(alpha*v-w for v,w in zip(x,y)))
            assert s2==alpha*s1+(1-alpha)*norm(y)-alpha*(1-alpha)*norm(x)
            if j not in A: assert s2<=s1+norm(y)
            if j in A: inmove+=norm(tuple((1-alpha)*v for v in x))
            sqnew+=s2
        b=len(A)*t*t
        assert inmove<=b
        # Compare exactly with (sqrt(err+leak)+sqrt(b))^2.
        c=sqnew-(err+leak+b)
        assert c<=0 or c*c<=4*(err+leak)*b
        cert+=J
    return cert

def no_separated_example():
    def sin(m):
        return F(2*m,m*m+1)
    witnesses=(frozenset((0,1)),frozenset((0,2)),
               frozenset((0,3)),frozenset(range(4)))
    for J in (8,9,10,15):
        s0=sin(8*2**J)
        assert (J+1)*s0*s0<F(1,40000)
        slabs=[(F(0),F(1,16))]
        for e in range(J,-1,-1):
            s=sin(8*2**e)
            expectations=(F(1),1-2*s*s,1-2*s0*s0,
                          (1-2*s*s)*(1-2*s0*s0))
            new=[]
            for S in witnesses:
                q0=1-sum(expectations[g] for g in S)/len(S)
                lo=4*q0
                hi=min((1-expectations[g])/8 for g in range(4) if g not in S) if len(S)<4 else F(1,16)
                for x,y in slabs:
                    a,b=max(x,lo),min(y,hi)
                    if a<=b:new.append((a,b))
            slabs=new
        assert not slabs
    return 4

def main():
    r=Random(21901)
    cases=chars=certs=peels=0
    for n in (2,3,4):
        Q=1<<n
        for _ in range(7):
            vs=data(r,n)
            assert any(any(x!=Z for x in vs0.values()) for vs0 in vs)
            _,_,P=full_case(vs,n)
            cases+=1;chars+=Q*Q
        for k in range(n):
            vs=data(r,n,k)
            G0={z for z in range(Q) if z&((1<<k)-1)==0}
            c,p=code_check(vs,n,G0)
            cases+=1;chars+=Q*Q;certs+=c;peels+=p
        if n>=3:
            for _ in range(2):
                vs,G0=scrambled_data(r,n)
                c,p=code_check(vs,n,G0)
                cases+=1;chars+=Q*Q;certs+=c;peels+=p
    grid=0
    for n,h,pol in ((4,3,11),(5,4,19),(6,5,37),(7,5,37)):
        vs=data(r,n)
        _,tr,bs=numerators(vs,n)
        k,b=quadrature(tr,bs,n,h,pol)
        grid+=k
        assert b>0
    # Deliberately high-rank outliers: no special Pauli distribution needed
    # for the purely binary robust-span argument.
    for n in (2,3,4):
        Q=1<<n
        weights=[0]*(Q*Q)
        for j in range(Q):
            weights[j]=100000
        for j in range(1,n+1):
            weights[Q*j+(j-1)]=5
        _,c,p=boot(weights,n,20000*Q)
        certs+=c;peels+=p
    assert cases==34 and chars==4240
    print("PASS",cases,"Bell mixture cases;",chars,"fourth moments;",
          grid,"positive quadrature entries;",certs,"robust hyperplanes;",
          peels,"disjoint bases;",soft_checks(r),"soft bins;",
          no_separated_example(),"strict promise examples")
if __name__=="__main__":
    main()
