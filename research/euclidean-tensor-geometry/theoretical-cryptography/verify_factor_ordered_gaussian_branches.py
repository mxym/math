#!/usr/bin/env python3
"""Exact ordered Gaussian count branches and sector-support checks."""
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



from itertools import combinations
from collections import defaultdict

def scale(v,t):
    return {x:cscale(z,t) for x,z in v.items() if cscale(z,t)!=ZERO}


def addv(u,v):
    w=dict(u)
    for x,z in v.items():
        add_at(w,x,z)
    return {x:z for x,z in w.items() if z!=ZERO}


def lensq(v):
    return sum(abs2(z) for z in v.values())


def minus(u,v):
    return addv(u,scale(v,-1))


def forward(v,rr):
    for a,c,t,s in rr:
        v=spin(v,a,c,t,s)
    return v


def backward(v,rr):
    for a,c,t,s in rr[::-1]:
        v=spin(v,a,c,t,-s)
    return v


def count(n,patt):
    return sum(((n>>a)&1)!=b for a,b in patt)


def act(v,rr,patt,fun):
    w=forward(v,rr)
    z={x:cscale(a,fun(count(x,patt))) for x,a in w.items()}
    return backward({x:a for x,a in z.items() if a!=ZERO},rr)


def cheb(n,x):
    a,b=Q(1),Q(x)
    if n==0:
        return a
    for _ in range(1,n):
        a,b=b,2*x*b-a
    return b


def recipe(ell,f,R,d,x):
    a=ell+f+1
    p=Q(0)
    for q in range(ell+1):
        y=Q(1)
        for j in range(ell+1):
            if j!=q:
                y*=Q(x-j,q-j)
        for j in range(1,f+1):
            y*=Q(x-(ell+j),q-(ell+j))
        if not y:
            continue
        p+=y*cheb(d,Q(R+a-2*x,R-a))/cheb(d,Q(R+a-2*q,R-a))
    return p


rng=Random(18141)
amb=0
tel=0
degrees=0
for k in (2,3):
    n=4*k
    refs=[(0 if j%2==0 else 1,Q(12,13),Q(5,13),j+2) for j in range(k)]
    init=ref_anchor(0,refs)
    assert lensq(init)==1
    for trial in range(8):
        T=3
        gate=[]
        listRR=[]
        listP=[]
        listell=[]
        for j in range(T):
            for _ in range(2):
                a,b=rng.sample(range(2*n),2)
                gate.append((a,b,Q(3,5),Q(4,5)))
            listRR.append(gate[:])
            listP.append([(a,rng.randrange(2)) for a in rng.sample(range(n),4+j)])
            listell.append((trial+j)%2)

        def Q_j(v,j):
            ell=listell[j]
            return act(v,listRR[j],listP[j],lambda x:Q(x<=ell))

        def p_j(v,j):
            R,d,f=8*(listell[j]+3),14,2
            return act(v,listRR[j],listP[j],lambda x:recipe(listell[j],f,R,d,x))

        def H_j(v,j):
            return act(v,listRR[j],listP[j],Q)

        true=init
        vp=[init]
        for j in range(T):
            true=Q_j(true,j)
            vp.append(p_j(vp[-1],j))
        W={}
        for j in range(T):
            E=minus(Q_j(vp[j],j),p_j(vp[j],j))
            gap=max(abs(Q(x<=listell[j])-recipe(listell[j],2,8*(listell[j]+3),14,x))
                    for x in range(len(listP[j])+1))
            assert lensq(E)<=gap**2*lensq(vp[j])
            for l in range(j+1,T):
                Z=Q_j(E,l)
                assert lensq(Z)<=lensq(E)
                E=Z
            W=addv(W,E)
        assert W==minus(true,vp[-1])
        tel+=1
        commut=minus(Q_j(Q_j(init,0),1),Q_j(Q_j(init,1),0))
        amb+=bool(commut)
        v=init
        for d in range(1,4):
            v=H_j(v,d-1)
            coords=as_ref(v,refs)
            assert all(sum(bool((x>>(4*j))&15) for j in range(k))<=2*d for x in coords)
            degrees+=1
assert amb>0
print("PASS exact ordered branches and telescope",tel,"noncommuting witnesses",amb)
print("PASS degree/sector checks",degrees)
