"""Exact Pauli kernel, weak word tails, affine mixtures and sharp example."""
from fractions import Fraction as F
from itertools import product
from math import prod, factorial
import random

if not __debug__:
    raise RuntimeError("run with normal python3")

Z = (0,0)
one = (1,0)
im = [one,(0,1),(-1,0),(0,-1)]
ident = (0,0,0)

def add(a,b):
    return (a[0]+b[0],a[1]+b[1])

def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def gs(seq):
    r=Z
    for a in seq: r=add(r,a)
    return r

def norm(v):
    return sum(x*x+y*y for x,y in v)

def inner(u,v):
    return gs(mul((x,-y),b) for (x,y),b in zip(u,v))

def phase_dot(x,z):
    return (x&z).bit_count() & 1

def pmul(a,b):
    x,z,p=a; y,w,q=b
    return (x^y,z^w,(p+q+2*phase_dot(z,y))%4)

def adj(a):
    x,z,p=a
    return (x,z,(-p+2*phase_dot(x,z))%4)

def smul(ps,mask):
    a=ident
    for i,b in enumerate(ps):
        if mask>>i&1:
            a=pmul(b,a)
    return a

def herm(x,z):
    return x,z,(x&z).bit_count()%4

def comm(a,b):
    return phase_dot(a[0],b[1])^phase_dot(a[1],b[0])

def action(a,u):
    x,z,p=a
    return [mul(im[(p+2*phase_dot(k^x,z))%4],u[k^x])
            for k in range(len(u))]

def label(a,n):
    return a[0] | (a[1]<<n)

def linear(cols,rhs):
    # Elimination that retains the dependency masks.
    piv={}; ker=[]
    for i,v in enumerate(cols):
        w=1<<i
        while v and v.bit_length() in piv:
            b,c=piv[v.bit_length()]; v^=b; w^=c
        if v: piv[v.bit_length()]=(v,w)
        else: ker.append(w)
    r=rhs; w=0
    while r and r.bit_length() in piv:
        b,c=piv[r.bit_length()]; r^=b; w^=c
    return (None if r else w),ker

def gsum(vs,d):
    return [gs(v[j] for v in vs) for j in range(d)]

def raw_project(u,group):
    return gsum([action(g,u) for g in group],len(u))

def table_kernel(A,T,S,L,K,n):
    k=len(L)
    word=pmul(pmul(adj(T),A),S)
    rhs=label(word,n)
    sol,deps=linear([label(g,n) for g in L+K],rhs)
    if sol is None: return Z
    m=(1<<k)-1
    def value(w):
        p=pmul(pmul(pmul(adj(T),A),smul(L,w&m)),S)
        g=smul(K,w>>k)
        assert p[:2]==g[:2]
        return im[(p[2]-g[2])%4]
    a=value(sol)
    if any(value(sol^h)!=a for h in deps): return Z
    return a

rng = random.Random(50897)
nk = nt = nb = 0
for n in [1,2,3]:
    d=1<<n
    cp=[herm(x,z) for x,z in product(range(d),repeat=2)]
    for rep in range(12):
        # Integer-amplitude stabilizer state. H below omits its common sqrt2.
        state=[one]+[Z]*(d-1)
        for _ in range(10):
            j=1<<rng.randrange(n)
            k=1<<rng.randrange(n)
            mode=rng.randrange(3)
            if mode==0:
                state=[add(state[x^j] if x&j else state[x],
                           mul(im[2 if x&j else 0],
                               state[x] if x&j else state[x^j]))
                       for x in range(d)]
            elif mode==1:
                state=[mul(im[bool(x&j)],state[x]) for x in range(d)]
            elif j!=k:
                state=[state[x^k if x&j else x] for x in range(d)]
        K=[]
        for a in cp[1:]:
            astate=action(a,state)
            if astate==state: p=a
            elif action((a[0],a[1],(a[2]+2)%4),state)==state:
                p=a[0],a[1],(a[2]+2)%4
            else: continue
            if linear([label(g,n) for g in K],label(p,n))[0] is None:
                K.append(p)
        assert len(K)==n
        L=[]
        for _ in range(rng.randrange(n+1)):
            cand=[a for a in cp if not any(comm(a,b) for b in L)
                  and linear([label(g,n) for g in L],label(a,n))[0] is None]
            a=rng.choice(cand)
            L.append((a[0],a[1],(a[2]+2*rng.randrange(2))%4))
        O=rng.choice([a for a in cp if not any(comm(a,b) for b in L)])
        grp=[smul(L,w) for w in range(1<<len(L))]
        _,dependencies=linear([label(g,n) for g in L+K],0)
        h=len(dependencies)
        scale2=(1<<(len(L)+h))*norm(state)
        t=4+rep%3
        words=[rng.choice(cp) for _ in range(t)]
        configs=range(1<<t)
        wds=[smul(words,s) for s in configs]
        coeff=[raw_project(action(w,state),grp) for w in wds]
        for j,v in enumerate(coeff):
            assert norm(v) in [0,scale2]
        for u,v in product(configs,repeat=2):
            for A in [ident,O]:
                ref=inner(coeff[u],action(A,coeff[v]))
                guess=table_kernel(A,wds[u],wds[v],L,K,n)
                assert ref==mul((scale2,0),guess)
                nk+=1
        nums=[rng.choice([(12,5,13),(15,8,17),(60,11,61),(7,24,25)])
              for _ in range(t)]
        den=prod(a[2] for a in nums)
        a=[mul(im[s.bit_count()%4],(prod(nums[i][(s>>i)&1]
                for i in range(t)),0)) for s in configs]
        vectors=[[mul(a[s],v) for v in coeff[s]] for s in configs]
        s0=rep%4
        short=[s for s in configs if s.bit_count()<=s0]
        def sigma(z,s): return -1 if phase_dot(z,s) else 1
        def approx(z,ss):
            return gsum([[mul((sigma(z,s),0),u) for u in vectors[s]]
                         for s in ss],d)
        def direct(z):
            v=state[:]
            for i,P in enumerate(words):
                c,b,_=nums[i]
                v=[add(mul((c,0),x),mul((0,b*sigma(z,1<<i)),y))
                   for x,y in zip(v,action(P,v))]
            return raw_project(v,grp)
        rows=[rng.randrange(1,1<<t) for _ in range(rep%3)]
        anchor=rng.randrange(1<<t)
        kept=[x for x in configs if all(sigma(x,r)==sigma(anchor,r)
                                        for r in rows)]
        err=0
        full=[0,0]
        trunc=[0,0]
        exmom=[0,0,0]
        for z in configs:
            v=direct(z); u=approx(z,short)
            assert v==approx(z,configs)
            err+=norm([add(x,mul((-1,0),y)) for x,y in zip(v,u)])
            dsq=norm([add(x,mul((-1,0),y)) for x,y in zip(v,vectors[0])])
            for j in range(3): exmom[j]+=dsq**(j+1)
            if z in kept:
                full[0]+=norm(v); full[1]+=inner(v,action(O,v))[0]
                trunc[0]+=norm(u); trunc[1]+=inner(u,action(O,u))[0]
        parseval=sum(norm(vectors[s]) for s in configs if s not in short)
        assert err==(1<<t)*parseval
        tail=sum(F(x*x+y*y,den**2) for s,(x,y) in enumerate(a)
                 if s not in short)
        lam=sum(F(b*b,d0*d0) for _,b,d0 in nums)
        assert F(parseval,den**2*scale2)<=tail<=lam**(s0+1)/factorial(s0+1)
        for j,v in enumerate(exmom):
            q=2*(j+1)
            bb=sum(F(x*x+y*y,den**2)*(q-1)**s.bit_count()
                   for s,(x,y) in enumerate(a) if s)
            assert F(v,(1<<t)*(scale2*den**2)**(j+1))<=bb**(j+1)
            nt+=1
        for k,A in enumerate([ident,O]):
            for sel,expect in [(configs,full[k]),(short,trunc[k])]:
                total=Z
                for u,v in product(sel,repeat=2):
                    mom=0 if linear(rows,u^v)[0] is None else sigma(anchor,u^v)
                    w=table_kernel(A,wds[u],wds[v],L,K,n)
                    conj_a_u=(a[u][0],-a[u][1])
                    total=add(total,mul((mom,0),mul(mul(conj_a_u,a[v]),w)))
                assert total[1]==0
                assert total[0]*scale2*len(kept)==expect
                nb+=1

# Independently multiply the 2x2 constant-axis word in Z[z]/(z^(8L)+1),
# keeping the numerator of 2R=(z+z^-1)I+(z-z^-1)X.
for L in range(1,6):
    mod=8*L; t=4*L
    for sign in [-1,1]:
        a,b={0:1},{}
        for _ in range(t):
            ab,new_b={},{}
            for p,v in a.items():
                for e in [-1,1]:
                    q,r=divmod(p+e,mod)
                    u=v*(-1 if q%2 else 1)
                    ab[r]=ab.get(r,0)+u
                    new_b[r]=new_b.get(r,0)+u*sign*e
            for p,v in b.items():
                for e in [-1,1]:
                    q,r=divmod(p+e,mod)
                    u=v*(-1 if q%2 else 1)
                    new_b[r]=new_b.get(r,0)+u
                    ab[r]=ab.get(r,0)+u*sign*e
            a={k:v for k,v in ab.items() if v}
            b={k:v for k,v in new_b.items() if v}
        assert not a and b=={4*L:sign*(1<<t)}

print("Pauli coset versus direct kernels:",nk)
print("hypercontractive even-moment and affine pair checks:",nt,nb)
print("coherent rarity witnesses (both signs):",10)
print("dense weak signs and calibrated rarity: exact checks pass")
