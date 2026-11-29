#!/usr/bin/env python3
"""Exact physical/defect embedding, exclusion and sign-law checks."""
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



from itertools import combinations,product
from collections import defaultdict

oddlabels=[a for a in range(16) if a.bit_count()%2]
oddbit={a:i for i,a in enumerate(oddlabels)}
def even_odd_word(x,k):
    ev=[]
    bits=0
    for j in range(k):
        a=(x>>(4*j))&15
        if a.bit_count()%2:
            ev.append(0)
            bits|=1<<(8*j+oddbit[a])
        else:
            ev.append(a)
    return tuple(ev),bits


def occupied(x):
    ev,bits=x
    return {j for j,a in enumerate(ev) if a or (bits>>(8*j))&255}


def illegal(x):
    ev,bits=x
    for j,a in enumerate(ev):
        b=((bits>>(8*j))&255).bit_count()
        if b>1 or (a and b):
            return True
    return False


def lift(v,k):
    return {even_odd_word(x,k):z for x,z in v.items()}


def cnt(x):
    ev,bits=x
    return sum(bool(a) for a in ev)+bits.bit_count()


def addf(bits,i,create):
    if bool((bits>>i)&1)==create:
        return None,0
    return bits^(1<<i),(-1)**((bits&((1<<i)-1)).bit_count())


def model(w,e,om):
    out={}
    for (even,bits),z in w.items():
        for j,E in enumerate(e):
            if even[j]:
                a=E.get(even[j],ZERO)
                A=even[:j]+(0,)+even[j+1:]
                if a!=ZERO:
                    add_at(out,(A,bits),plus(z,conjugate(a)))
            else:
                for q,c in E.items():
                    A=even[:j]+(q,)+even[j+1:]
                    add_at(out,(A,bits),plus(z,c))
        for (a,c),g in om.items():
            y,p=addf(bits,c,True)
            if p:
                x,q=addf(y,a,True)
                if q:
                    add_at(out,(even,x),cscale(plus(g,z),p*q))
            y,p=addf(bits,a,False)
            if p:
                x,q=addf(y,c,False)
                if q:
                    add_at(out,(even,x),cscale(plus(conjugate(g),z),p*q))
    return {x:z for x,z in out.items() if z!=ZERO}


def norm(v):
    return sum(abs2(z) for z in v.values())


def param(j):
    return [(Q(4,5),Q(3,5)),(Q(84,85),Q(13,85)),(Q(12,13),Q(5,13))][j%3]


rng=Random(32250)
lc=0
ic=0
collision_sizes=defaultdict(int)
cases=0
for k in (2,3):
    for rep in range(6):
        refs=[(0 if j%2==0 else 1,*param(rep+j),j+rep) for j in range(k)]
        h=[(a,c,Q(rng.randrange(-7,8),19)) for a,c in
        rng.sample(list(combinations(range(8*k),2)),min(52,10*k))]
        # Guarantee two nontrivial onsite terms to test even creation too.
        h+= [(0,1,Q(2,3)),(8,9,Q(-3,5))]
        u=ref_anchor(0,refs)
        act=nactive(u,h,Q(0))
        mu,im=inner(u,act)
        assert im==0
        D=as_ref(nactive(u,h,mu),refs)
        e=[]
        for j in range(k):
            sub=[(a-8*j,c-8*j,g) for a,c,g in h if a//8==c//8==j]
            loc=[refs[j]]
            v0=ref_anchor(0,loc)
            men,im=inner(v0,nactive(v0,sub,Q(0)))
            assert im==0
            z=as_ref(nactive(v0,sub,men),loc)
            assert all(a and a.bit_count()%2==0 for a in z)
            e.append(z)
        om={}
        for a,c,g in h:
            i,j=a//8,c//8
            if i==j:
                continue
            prefix=(-1)**(sum(refs[l][0].bit_count() for l in range(i))
                           +sum(refs[l][0].bit_count() for l in range(j)))
            for s,x in uv(i,a%8,'c',refs).items():
                for t,y in uv(j,c%8,'c',refs).items():
                    pi_pair=(8*i+oddbit[s],8*j+oddbit[t])
                    add_at(om,pi_pair,cscale(cphase(plus(x,y),1),g*prefix))
        vacuum=even_odd_word(0,k)
        assert model({vacuum:ONE},e,om)==lift(D,k)
        var=inner(act,act)[0]-mu*mu
        assert var==sum(norm(x) for x in e)+norm(om)
        for size in range(k+1):
            for S in combinations(range(k),size):
                for rep2 in range(2):
                    x=sum(rng.randrange(1,16)<<(4*j) for j in S)
                    start=even_odd_word(x,k)
                    f=model({start:ONE},e,om)
                    true=as_ref(nactive(ref_anchor(x,refs),h,mu),refs)
                    pred={}
                    for ww,z in true.items():
                        end=even_odd_word(ww,k)
                        shift=cnt(end)-cnt(start)
                        if abs(shift)==2 or (abs(shift)==1 and end[1]==start[1]):
                            pred[end]=z
                    assert {w:z for w,z in f.items() if not illegal(w)}==pred
                    for o in f:
                        if illegal(o):
                            assert set(S)<=occupied(o) and len(occupied(o)-set(S))<=1
                            assert cnt(o)-cnt(start) in [1,2]
                            evc,odc=o
                            collision={j for j,e_j in enumerate(evc) if
                                ((odc>>(8*j))&255).bit_count()>1 or
                                (e_j and (odc>>(8*j))&255)}
                            assert 1<=len(collision)<=2 and collision<=set(S)
                            collision_sizes[len(collision)]+=1
                            ic+=1
                    lc+=len(pred)
        cases+=1

# Exact independent-sign law for an uncompressed model; odd pairs can occupy
# two different odd labels of a common site, which would be illegal physically.
e=[{3:(Q(2,7),Q(1,7))},{6:(Q(1,5),Q(0))},{5:(Q(3,5),Q(0))}]
e[0]={3:(Q(3,13),Q(4,13))}  # norm 5/13, exactly rational
pairs=[(0,8,Q(2,3)),(1,16,Q(4,7)),(9,17,Q(1,8))]
om={(a,b):(h,Q(0)) for a,b,h in pairs}
weights=[Q(5,13),Q(1,5),Q(3,5)]+[h for a,b,h in pairs]
vac=((0,0,0),0)
W={vac:ONE}
signed=defaultdict(Q)
for sign in product((-1,1),repeat=len(weights)):
    signed[sum(s*w for s,w in zip(sign,weights))]+=Q(1,1<<len(weights))
for p in range(9):
    assert W.get(vac,ZERO)==(sum(w*x**p for x,w in signed.items()),Q(0))
    W=model(W,e,om)
assert ic>0 and lc>0 and min(collision_sizes[1],collision_sizes[2])>0
print("PASS exact vacuum/variance and hard-core cases",cases)
print("PASS matched legal and checked illegal word transitions",lc,ic,dict(collision_sizes))
print("PASS unrestricted independent-sign moments",9)
