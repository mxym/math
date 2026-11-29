"""Exact support grouping, axis orbits and coherent reassembly checks."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("normal python3 required")

def par(x):
    return x.bit_count()&1

def bitsof(S):
    while S:
        u=S&-S
        yield u
        S^=u

def submasks(S):
    t=S
    while True:
        yield t
        if t==0:
            break
        t=(t-1)&S

def gf(cols, target=0):
    tab={}
    ker=[]
    for j,x0 in enumerate(cols):
        x,v=x0,1<<j
        while x and x.bit_length() in tab:
            p,q=tab[x.bit_length()]
            x^=p
            v^=q
        if x:
            tab[x.bit_length()]=x,v
        else:
            ker.append(v)
    a=0
    while target:
        j=target.bit_length()
        if j not in tab:
            return len(tab),ker,None
        p,q=tab[j]
        target^=p
        a^=q
    return len(tab),ker,a

def mix(cols,j):
    r=0
    for b in bitsof(j):
        r^=cols[b.bit_length()-1]
    return r

def words(L):
    out=[(0,0)]
    for a,b in L:
        out += [(x^a,z^b) for x,z in out]
    return out

def intersection_dim(L,A,tau):
    return len(L)-gf([(x^(z&tau))&A for x,z in L])[0]

def viable_data(L,n):
    basiswords=words(L)
    Us=[x for x,z in basiswords if z==0]
    supp={}
    for x,z in basiswords[1:]:
        if not x&~z:
            supp.setdefault(z,set()).add(x)
    rec={}
    for A,xx in supp.items():
        d=gf([u for u in Us if not u&~A])[0]
        rho=A.bit_count()-d
        b=next(iter(xx))
        assert xx=={b^u for u in Us if not u&~A}
        assert len(xx)==1<<(A.bit_count()-rho)
        rec[A]=rho
    return Us,rec

def verify_case(L,n,r):
    full=(1<<n)-1
    U,dat=viable_data(L,n)
    nu=sum((F(1,1<<k) for k in dat.values()),F(0))
    observed=[(1<<intersection_dim(L,full,tau))-1 for tau in range(1<<n)]
    assert F(sum(observed),1<<n)==nu
    anchor=next(j for j,v in enumerate(observed) if v==0)
    xo=[x^(anchor&z) for x,z in L]
    zs=[z for x,z in L]
    assert gf(xo)[0]==len(L)
    actual=set()
    for d in range(1,min(r,n)+1):
        for ss in combinations(range(n),d):
            x=sum(1<<i for i in ss)
            m=gf(xo,x)[2]
            if m is not None:
                z=mix(zs,m)
                if not x&~z and z.bit_count()-gf([u for u in U if not u&~z])[0]<=r:
                    actual.add(z)
    assert actual=={A for A,q in dat.items() if q<=r}
    active=0
    for A in actual:
        active |= A
    uv=[v for v in U if not v&~active]
    rho=active.bit_count()-gf(uv)[0]
    assert rho<=sum(dat[A] for A in actual)
    V=[s for s in submasks(active) if all(not par(s&v) for v in uv)]
    assert len(V)==1<<rho
    vb=[]
    for v in V:
        if gf(vb,v)[2] is None:
            vb.append(v)
    rows=list({v&w for v,w in combinations_with_replacement(vb,2)})
    rank=gf(rows)[0]
    assert rank<=rho*(rho+1)//2
    def key(s):
        return sum(par(v&s)<<j for j,v in enumerate(rows))
    I=full^active
    tab={}
    for a in submasks(active):
        f=tuple(observed[a|b] for b in submasks(I))
        k=key(a)
        if k in tab:
            assert f==tab[k]
        else:
            tab[k]=f
        if not any(f):
            dim=intersection_dim(L,active,a)
            assert dim>=I.bit_count()-1
            assert dim<=I.bit_count()
    assert len(tab)==1<<rank
    m=sum((F(1,1<<dat[t]) for t in actual),F(0))
    passed=any(not any(f) for f in tab.values())
    promise=(nu<1 and nu-m<(1-m)/16)
    if promise:
        assert passed
    return nu,m,passed,promise,len(tab)

def from_graph(M,r):
    n=len(M)
    vv=[]
    for z in range(1,1<<n):
        if not par(z&r) and gf(vv,z)[2] is None:
            vv.append(z)
    return [(sum(par(row&z)<<i for i,row in enumerate(M)),z) for z in vv]

L5=from_graph([30,21,3,1,3],15)
L6=from_graph([32,8,24,6,4,1],3)
assert viable_data(L5,5)[1]=={15:4,31:5}
assert viable_data(L6,6)[1]=={55:5,59:5,63:6}
assert verify_case(L5,5,4)[:4]==(F(3,32),F(1,16),True,True)
assert verify_case(L6,6,4)[:2]==(F(5,64),F(0))
assert verify_case(L6,6,5)[:4]==(F(5,64),F(1,16),True,True)

rng=Random(61614)
tests=promises=nonboundary=orbits=0
for n in range(2,8):
    for j in range(48):
        L=[]
        while len(L)<n-1:
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            if all(not par((x&b)^(z&a)) for a,b in L):
                if gf([a|(b<<n) for a,b in L],x|(z<<n))[2] is None:
                    L.append((x,z))
        for r in [2,4,5]:
            nv,m,p,g,c=verify_case(L,n,r)
            tests+=1
            promises+=g
            nonboundary+=g and nv>F(1,16)
            orbits+=c

def lift(L,blocks):
    shifts=[sum(blocks[:i]) for i in range(len(blocks))]
    masks=[((1<<b)-1)<<p for p,b in zip(shifts,blocks)]
    ext=[(sum(((x>>i)&1)<<p for i,p in enumerate(shifts)),
          sum(m for i,m in enumerate(masks) if z>>i&1)) for x,z in L]
    for p,b in zip(shifts,blocks):
        ext += [((1<<p)|(1<<(p+j)),0) for j in range(1,b)]
    return ext,masks

large=0
for b in [2,3,9,37]:
    lifted,blocks=lift(L5,[b]*5)
    n=5*b
    assert len(lifted)==n-1
    xs,zs=map(list,zip(*lifted))
    U=[mix(xs,v) for v in gf(zs)[1]]
    A=sum(blocks[:4])
    restrict0=[u&~A for u in U]
    ua=[mix(U,q) for q in gf(restrict0)[1]]
    assert A.bit_count()-gf(ua)[0]==4
    assert len(ua)==4*(b-1)
    for v in ua:
        assert all(not par(v&w) for w in blocks[:4])
    for t in range(48):
        axes=rng.randrange(1<<n)
        coarse=sum(par(axes & B)<<i for i,B in enumerate(blocks))
        assert intersection_dim(lifted,(1<<n)-1,axes)==intersection_dim(L5,31,coarse)
        large+=1

# Independent integer reassembly of the physical projected vector, with
# syndrome signs and raw Y eigenvectors (their norms are accounted for).
zero=(0,0)
iunit=[(1,0),(0,1),(-1,0),(0,-1)]
def add(a,b):
    return a[0]+b[0],a[1]+b[1]
def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def summ(ls):
    r=zero
    for p in ls:
        r=add(r,p)
    return r
def pm(a,b):
    return a[0]^b[0],a[1]^b[1],(a[2]+b[2]+2*par(a[1]&b[0]))%4
def pauli(a,v):
    x,z,p=a
    return [mul(v[j^x],iunit[(p+2*par((j^x)&z))%4])
            for j in range(len(v))]
def vi(s,t,A):
    # Raw |s> in the axis basis, as a vector over active bitmasks.
    out={}
    for u in submasks(A):
        if not ((u^s)&A&~t):
            out[u]=iunit[((u&t).bit_count()+2*par(t&s&u))%4]
        else:
            out[u]=zero
    return out

def tensor_weights(A):
    t={0:(1,0)}
    for b in bitsof(A):
        a,c=rng.randrange(1,4),rng.randrange(-3,4)
        t={u|(b if j else 0):mul(v,(0,c) if j else (a,0))
           for u,v in t.items() for j in (0,1)}
    return t

def projected(group,v):
    ps=[pauli(p,v) for p in group]
    return [summ(x[j] for x in ps) for j in range(len(v))]

coh=0
for widths in [[2,1,1,1,1],[1,1,2,1,2]]:
    L,blocks=lift(L5,widths)
    n=sum(widths)
    A=sum(blocks[:4])
    I=blocks[4]
    for k in range(6):
        tau=sum(next(b for b in bitsof(w)) for j,w in enumerate(blocks[:4])
                if k>>j&1)
        assert all(intersection_dim(L,(1<<n)-1,tau|s)==0
                   for s in submasks(I))
        grp=[(0,0,0)]
        for x,z in L:
            f=x,z,((x&z).bit_count()+2*rng.randrange(2))%4
            grp += [pm(f,a) for a in grp]
        U={x:(1 if p==0 else -1) for x,z,p in grp if z==0 and not x&~A}
        ma,mi=tensor_weights(A),tensor_weights(I)
        state=[mul(ma[t&A],mi[t&I]) for t in range(1<<n)]
        truth=projected(grp,state)
        rep=[]
        covered=set()
        for s in submasks(A):
            if s not in covered:
                rep.append(s)
                covered.update(s^u for u in U)
        assert len(rep)==16
        group_sum=[zero]*(1<<n)
        for s in rep:
            la=vi(s,tau,A)
            c=summ(mul(mul((p,0),(v[0],-v[1])),ma[u^w])
                   for w,p in U.items() for u,v in la.items())
            hv=[mul(la[t&A],mi[t&I]) for t in range(1<<n)]
            p0=projected(grp,hv)
            group_sum=[add(x,mul(c,y)) for x,y in zip(group_sum,p0)]
        assert group_sum==[mul((1<<tau.bit_count(),0),x) for x in truth]
        coh+=1

print("small spaces and cutoff tests:",tests,"promised:",promises,
      "above 1/16:",nonboundary,"orbit totals:",orbits)
print("repeated-block intersections:",large,"coherent reassemblies:",coh)
print("support orbit readout: exact checks pass")
