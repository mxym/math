#!/usr/bin/env python3
"""Exact exterior creation and integer-sector approximation checks."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

ONE, ZERO = (Q(1), Q(0)), (Q(0), Q(0))


def cadd(z, w):
    return (z[0]+w[0], z[1]+w[1])


def cscale(z, f):
    return (z[0]*f, z[1]*f)


def cphase(z, i):
    x, y = z
    return ((x,y),(-y,x),(-x,-y),(y,-x))[i % 4]


def abs2(z):
    return z[0]**2 + z[1]**2


def add_at(v, y, z):
    v[y] = cadd(v.get(y, ZERO), z)


def majorana(a, x):
    j, r = divmod(a, 2)
    bit = (x >> j) & 1
    jw = (x & ((1 << j)-1)).bit_count() % 2
    return x ^ (1 << j), 2*jw + r*(1+2*bit)


def pair(a, c, x):
    y, p = majorana(c, x)
    z, q = majorana(a, y)
    return z, p+q


def spin(v, a, c, t, s):
    out = {}
    for x, z in v.items():
        y, phase = pair(a, c, x)
        add_at(out, x, cscale(z, t))
        add_at(out, y, cscale(cphase(z, phase), s))
    return {x:z for x,z in out.items() if z != ZERO}



from itertools import combinations, permutations
from collections import Counter, defaultdict
from math import comb

def mask(xs):
    return sum(1<<j for j in xs)


def act(I,x):
    p=0
    for a in reversed(I):
        x,q=majorana(a,x)
        p+=q
    return x,p%4


def stab(v,I):
    ans={}
    for x,z in v.items():
        y,p=act(I,x)
        add_at(ans,y,cphase(z,p))
    return ans


def inner(v,w):
    ans=ZERO
    for x,(a,b) in v.items():
        c,d=w.get(x,ZERO)
        ans=cadd(ans,(a*c+b*d,a*d-b*c))
    return ans


def ex(v,I):
    t=inner(v,stab(v,I))
    return cscale(t,1/inner(v,v)[0])


def cat(k):
    return {mask(j for l in range(k) if (x>>l)&1 for j in range(4*l,4*l+4)):ONE
            for x in range(1<<k)}



def B(v,I):
    return {x:cphase(z,len(I)//2) for x,z in stab(v,I).items()}


def expectation(v,I):
    z=inner(v,B(v,I))
    assert z[1]==0
    return z[0]/inner(v,v)[0]


def xi(I):
    a,b,c,d=I
    return (((a,b),(c,d),1),((a,c),(b,d),-1),((a,d),(b,c),1))


def pf(W,I):
    return sum(e*W[J]*W[L] for J,L,e in xi(I))


def linear(terms,v):
    out={}
    for I,w in terms:
        if not w:
            continue
        for x,z in (B(v,I) if I else v).items():
            add_at(out,x,cscale(z,w))
    return {x:z for x,z in out.items() if z!=ZERO}


def normal(W,I):
    yield I,Q(1)
    for J,L,e in xi(I):
        yield J,-e*W[L]
        yield L,-e*W[J]
    yield (),pf(W,I)


def plus(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d,a*d+b*c)


def catloc(b,t,s,phase):
    return {0:(t,Q(0)),(1<<b)-1:cphase((s,Q(0)),phase)}


def locals_product(b,vs):
    out={0:ONE}
    for j,v in enumerate(vs):
        out={x+(y<<(b*j)):plus(a,z) for x,a in out.items() for y,z in v.items()}
    return out


def gram(m,n):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*n)] for row in m]


def components(mat):
    unseen=set(range(len(mat)))
    while unseen:
        H={min(unseen)}
        fresh=set(H)
        while fresh:
            fresh={j for i in fresh for j,a in enumerate(mat[i]) if a} - H
            H |= fresh
        yield sorted(H)
        unseen-=H



def hopp(x,i,j):
    if not ((x>>j)&1):
        return -1,0
    y=x^(1<<j)
    if (y>>i)&1:
        return -1,0
    phase=(-1)**((x&((1<<j)-1)).bit_count()+ (y&((1<<i)-1)).bit_count())
    return y^(1<<i),phase


def psi_ref(j,refs):
    b,t,s,phase=refs[j]
    # Local coordinates x relabel actual occupations by xor with b.
    return {b:(t,Q(0)),b^15:cphase((s,Q(0)),phase)}


def ref_anchor(x,refs):
    vs=[]
    for j,(b,t,s,pp) in enumerate(refs):
        r=(x>>(4*j))&15
        if r==0:vs.append(psi_ref(j,refs))
        elif r==15:vs.append({b:cphase((-s,Q(0)),-pp),b^15:(t,Q(0))})
        else:vs.append({b^r:ONE})
    return locals_product(4,vs)


def conjugate(z):
    return z[0],-z[1]


def as_ref(w,refs):
    v=w
    for j,(b,t,s,phase) in enumerate(refs):
        nxt={}
        for x,z in v.items():
            y=((x>>(4*j))&15)^b
            target=(x & ~(15<<(4*j)))|(y<<(4*j))
            if not y:
                add_at(nxt,target,cscale(z,t))
                add_at(nxt,target^(15<<(4*j)),cphase(cscale(z,-s),phase))
            elif y==15:
                add_at(nxt,target^(15<<(4*j)),cphase(cscale(z,s),-phase))
                add_at(nxt,target,cscale(z,t))
            else:
                add_at(nxt,target,z)
        v={x:z for x,z in nxt.items() if z!=ZERO}
    return v


def npass(v,entries,mu):
    out={x:cscale(z,-mu) for x,z in v.items()}
    for i,j,c in entries:
        for x,z in v.items():
            y,sg=hopp(x,i,j)
            if sg:
                add_at(out,y,cscale(plus(c,z),sg))
    return {x:z for x,z in out.items() if z!=ZERO}


def nactive(v,entries,mu):
    out={x:cscale(z,-mu) for x,z in v.items()}
    for i,j,c in entries:
        for x,z in v.items():
            y,phase=pair(i,j,x)
            add_at(out,y,cscale(cphase(z,phase+1),c))
    return {x:z for x,z in out.items() if z!=ZERO}


def uv(j,v,kind,refs):
    base=refs[j][0]
    ans={}
    for x,z in psi_ref(j,refs).items():
        if kind=='c':
            y,p=majorana(v,x)
            add_at(ans,y^base,cphase(z,p))
        elif kind=='+':
            y,p=hopp(x,v,v)
            if not p:
                # Construct only one operator, not a number operator.
                y=x^(1<<v)
                add_at(ans,y^base,cscale(z,(-1)**((x&((1<<v)-1)).bit_count())))
        elif (x>>v)&1:
            add_at(ans,(x^(1<<v))^base,cscale(z,(-1)**((x&((1<<v)-1)).bit_count())))
    return {x:z for x,z in ans.items() if z!=ZERO}


def support(x,k):
    return [j for j in range(k) if (x>>(4*j))&15]



from math import comb
from collections import defaultdict
from itertools import combinations

def c_mult(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])


def dotn(v):
    return sum(abs2(z) for z in v.values())


def plist(n,j):
    return list(combinations(range(n),j))


def wedge(a,v):
    w={}
    for I,z in a.items():
        for J,x in v.items():
            if not set(I).intersection(J):
                p=(-1)**sum(i>j for i in I for j in J)
                add_at(w,tuple(sorted(I+J)),cscale(c_mult(z,x),p))
    return {x:z for x,z in w.items() if z!=ZERO}


def exterior_rotation(v,a,b,t,s):
    w={}
    for I,z in v.items():
        ia,ib=a in I,b in I
        if ia==ib:
            add_at(w,I,z)
            continue
        add_at(w,I,cscale(z,t))
        old,new,p=(a,b,-s) if ia else (b,a,s)
        J=tuple(new if t==old else t for t in I)
        add_at(w,tuple(sorted(J)),cscale(z,p*(-1)**sum(x>y for i,x in enumerate(J) for y in J[i+1:])))
    return {x:z for x,z in w.items() if z!=ZERO}


rng=Random(8054)
tests=0
for n in range(4,11):
    for j in range(n-1):
        xs=plist(n,j)
        a={(i,i+1):(Q(i+1,n),Q(0)) for i in range(0,n-1,2)}
        v={x:(Q(rng.randrange(-4,5),7),Q(rng.randrange(-4,5),7))
           for x in rng.sample(xs,min(len(xs),24))}
        w=wedge(a,v)
        assert dotn(w)<=Q(j+2,2)*dotn(a)*dotn(v)
        for _ in range(5):
            p,q=rng.sample(range(n),2)
            a=exterior_rotation(a,p,q,Q(3,5),Q(4,5))
            v=exterior_rotation(v,p,q,Q(3,5),Q(4,5))
            w=exterior_rotation(w,p,q,Q(3,5),Q(4,5))
        assert w==wedge(a,v)
        assert dotn(w)<=Q(j+2,2)*dotn(a)*dotn(v)
        tests+=1
for k,r in [(3,1),(5,2),(8,3),(10,2)]:
    a={(2*i,2*i+1):ONE for i in range(k)}
    v={tuple(a for j in c for a in (2*j,2*j+1)):ONE for c in combinations(range(k),r)}
    w=wedge(a,v)
    assert dotn(w)==(r+1)*(k-r)*dotn(v)


def create_pred(x,entries,refs,active):
    w={}
    k=len(refs)
    for i,j,c in entries:
        q=8 if active else 4
        a,b=i//q,j//q
        if a==b or (x>>(4*a))&15 or (x>>(4*b))&15:
            continue
        # Jordan--Wigner relative prefix and the original parity gauge.
        ja=sum(((x>>(4*l))&15).bit_count()+refs[l][0].bit_count() for l in range(a))
        jb=sum(((x>>(4*l))&15).bit_count()+refs[l][0].bit_count() for l in range(b))
        phase=(-1)**(ja+jb+(b<a))
        va=uv(a,i%q,'c' if active else '+',refs)
        vb=uv(b,j%q,'c' if active else '-',refs)
        coef=(Q(0),c) if active else c
        for y,z1 in va.items():
            for z,z2 in vb.items():
                add_at(w,x+(y<<(4*a))+(z<<(4*b)),
                       cscale(c_mult(c_mult(z1,z2),coef),phase))
    return {x:z for x,z in w.items() if z!=ZERO}


creations=0
catparams=[(Q(84,85),Q(13,85)),(Q(4,5),Q(3,5)),(Q(12,13),Q(5,13))]
for k in (3,4):
    refs=[(0 if j%2==0 else 1,*catparams[j%3],j%4) for j in range(k)]
    for active in (False,True):
        n=(8 if active else 4)*k
        entries=[]
        for a,b in rng.sample(plist(n,2),30):
            z=Q(rng.randrange(-5,6),17)
            if active:
                entries.append((a,b,z))
            else:
                val=(z,Q(rng.randrange(-5,6),17))
                entries.extend(((a,b,val),(b,a,conjugate(val))))
        fn=nactive if active else npass
        for size in range(k-1):
            for S in plist(k,size):
                for _ in range(3):
                    x=sum(rng.randrange(1,16)<<(4*j) for j in S)
                    v=as_ref(fn(ref_anchor(x,refs),entries,Q(0)),refs)
                    expected={y:z for y,z in v.items()
                              if sum(bool((y>>(4*l))&15) for l in range(k))==size+2}
                    assert expected==create_pred(x,entries,refs,active)
                    creations+=len(expected)
assert creations>300


def cheb(n,x):
    a,b=Q(1),Q(x)
    if n==0:
        return a
    for _ in range(1,n):
        a,b=b,2*x*b-a
    return b


def f_q(ell,m,R,d,q,x):
    a=ell+m+1
    prod=Q(1)
    for r in range(ell+1):
        if r!=q:
            prod*=Q(x-r,q-r)
    for r in range(1,m+1):
        prod*=Q(x-ell-r,q-ell-r)
    if not prod:
        return Q(0)
    return prod*cheb(d,Q(R+a-2*x,R-a))/cheb(d,Q(R+a-2*q,R-a))


polytests=0
for ell in (0,1,2):
    for m in (3,4,5):
        R=8*(m+ell+1)
        d=32*m
        a=ell+m+1
        for x in range(R+1):
            v=sum(f_q(ell,m,R,d,q,x) for q in range(ell+1))
            if x<a:
                assert v==(x<=ell)
            else:
                assert abs(v)<=Q(1,2**m)
            polytests+=1
        # Exact coarse exterior growth checked against the product estimates.
        for x in (R+1,2*R,4*R):
            for q in range(ell+1):
                v=abs(f_q(ell,m,R,d,q,x))
                assert v<=(1+x)**ell*Q(3*x,m)**m*Q(9*x,R)**d
print("PASS rational exterior pair norm/near-sharp cases",tests,4)
print("PASS exact odd-defect double creation, mixed local parities",creations)
print("PASS Chebyshev integer values and exterior product bounds",polytests)
