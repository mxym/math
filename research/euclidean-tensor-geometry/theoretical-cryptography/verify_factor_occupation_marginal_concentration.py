#!/usr/bin/env python3
"""Exact occupation violation moments, weights and purification checks."""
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



from itertools import combinations,product


def Conj(z):
    return (z[0],-z[1])


def Cmat(a,n):
    return [[(Q(0),Q(0)) for j in range(n)] for i in range(a)]


def make_product(local):
    state={0:ONE}
    k=0
    for b,x in local:
        state={i+(j<<k):plus(u,v) for i,u in state.items() for j,v in x.items()}
        k+=b
    return state


def real_action(n,rotations):
    R=[[Q(i==j) for j in range(2*n)] for i in range(2*n)]
    for a,c,t,s in rotations:
        x,y=R[a],R[c]
        t2,s2=t*t-s*s,2*t*s
        R[a]=[t2*u+s2*v for u,v in zip(x,y)]
        R[c]=[t2*v-s2*u for u,v in zip(x,y)]
    return R


def Bog(R,query):
    n=len(R)//2
    A,B=Cmat(len(query),n),Cmat(len(query),n)
    for j,(m,desired) in enumerate(query):
        for a in range(n):
            v=(R[2*m][2*a],R[2*m+1][2*a])
            w=(R[2*m][2*a+1],R[2*m+1][2*a+1])
            A[j][a]=cscale(cadd(v,cphase(w,-1)),Q(1,2))
            B[j][a]=cscale(cadd(v,cphase(w,1)),Q(1,2))
        if desired:
            A[j],B[j]=[Conj(z) for z in B[j]],[Conj(z) for z in A[j]]
    return A,B


def sm(vs):
    z=ZERO
    for w in vs:
        z=cadd(z,w)
    return z


def single(v,a,c,m):
    ans={}
    for j,(u,w) in enumerate(zip(a,c)):
        for x,z in v.items():
            old=(x>>j)&1
            coefficient=u if old else w
            if coefficient!=ZERO:
                phase=(-1)**((x&((1<<j)-1)).bit_count())
                add_at(ans,x^(1<<j),cscale(plus(coefficient,z),phase*m))
    return {x:z for x,z in ans.items() if z!=ZERO}


def H(v,A,B):
    ans={}
    for a,b in zip(A,B):
        q=single(v,a,b,1)
        r=single(q,[Conj(t) for t in b],[Conj(t) for t in a],1)
        for x,z in r.items():
            add_at(ans,x,z)
    return {x:z for x,z in ans.items() if z!=ZERO}


def twoop(v,h):
    ans={}
    n=len(h)
    for j in range(n):
        for x,z in v.items():
            if not ((x>>j)&1):
                continue
            y=x^(1<<j)
            s=(-1)**((x&((1<<j)-1)).bit_count())
            for i in range(n):
                if (y>>i)&1 or h[i][j]==ZERO:
                    continue
                p=(-1)**((y&((1<<i)-1)).bit_count())
                add_at(ans,y^(1<<i),cscale(plus(h[i][j],z),s*p))
    return {x:z for x,z in ans.items() if z!=ZERO}


def moments(psi,n,query,rotations,p):
    R=real_action(n,rotations)
    A,B=Bog(R,query)
    for i in range(len(A)):
        for j in range(len(A)):
            norm=sm(plus(x,Conj(y)) for x,y in zip(A[i]+B[i],A[j]+B[j]))
            assert norm==(Q(i==j),Q(0))
            assert sm(plus(x,y) for x,y in zip(A[i]+B[i],B[j]+A[j]))==ZERO
    h=Cmat(n,n)
    pair=Cmat(n,n)
    for i in range(n):
        for j in range(n):
            h[i][j]=sm(cadd(plus(Conj(a[i]),a[j]),cscale(plus(Conj(b[j]),b[i]),-1))
                       for a,b in zip(A,B))
            pair[i][j]=sm(plus(Conj(a[i]),b[j]) for a,b in zip(A,B))
    V=psi
    for a,c,t,s in rotations:
        V=spin(V,a,c,t,s)
    count=lambda x:sum(((x>>j)&1)!=val for j,val in query)
    law=defaultdict(Q)
    for x,z in V.items():
        law[count(x)]+=abs2(z)
    assert sum(law.values())==1
    mu=sum(r*w for r,w in law.items())
    var=sum((r-mu)**2*w for r,w in law.items())
    zer=law[0]
    assert var*(1-zer)>=zer*mu*mu
    q=psi
    for power in range(1,5):
        q=H(q,A,B)
        assert inner(psi,q)==(sum(r**power*w for r,w in law.items()),Q(0))
    if p is not None:
        occ=sum(p[j]*abs2(a[j]) for a in A for j in range(n))
        off=sum((1-p[j])*abs2(b[j]) for b in B for j in range(n))
        assert mu==occ+off
        assert sum(abs2(z) for row in B for z in row)<=2*mu
        Wh=sum(p[j]*abs2(h[i][j]) for i in range(n) for j in range(n))
        qb=sum(abs2(z) for row in pair for z in row)
        assert Wh<=6*mu and qb<=2*mu
        vv=twoop(psi,h)
        d,m=inner(psi,vv)
        assert m==0
        res=inner(vv,vv)[0]-d*d
        assert 0<=res<=8*Wh
    return mu,var


def anisotropic():
    return {0:(Q(23,27),Q(0)),15:(Q(10,27),Q(0)),60:(Q(0),Q(10,27))}


def bi_states(key):
    p=(Q(4,5),Q(3,5))
    val={0:(p[0],Q(0)),3:cphase((p[1],Q(0)),key)}
    return val


rng=Random(1737)
checked=0
for shape in ([(6,anisotropic()),(4,catloc(4,Q(12,13),Q(5,13),1))],
              [(6,anisotropic()),(4,catloc(4,Q(1),Q(0),0))],
              [(2,bi_states(1)),(3,{1:(Q(3,5),Q(0)),2:(Q(0),Q(4,5))}),(2,bi_states(3))]):
    n=sum(b for b,v in shape)
    P=make_product(shape)
    assert inner(P,P)==ONE
    dia=shape[0][0]==6
    # In these coordinates i c_even c_odd = 2n-1.
    pp=[(expectation(P,(2*j,2*j+1))+1)/2 for j in range(n)]
    if dia:
        assert all(0<=q<=Q(1,2) for q in pp)
        for i,j in combinations(range(2*n),2):
            if i//2!=j//2:
                assert expectation(P,(i,j))==0
        assert len(set(pp))>=3
    for t in range(7):
        rot= [(a,c,Q(3,5),Q(4,5)) for a,c in [rng.sample(range(2*n),2) for _ in range(t%5)]]
        query=[(j,rng.randrange(2)) for j in rng.sample(range(n),1+t%(n-1))]
        moments(P,n,query,rot,pp if dia else None)
        checked+=1

# Purification: odd/odd reference ancilla if the data eigenvector is odd.
data=[
    [(Q(9,25),bi_states(1),0),(Q(16,25),{1:ONE},1)],
    [(Q(16,25),bi_states(0),0),(Q(9,25),{2:ONE},1)]]
amp_by_w={Q(9,25):Q(3,5),Q(16,25):Q(4,5)}
pure_local=[]
for dd in data:
    u={}
    for w,v,par in dd:
        for x,z in v.items():
            assert x.bit_count()%2==par
            u[x+(par<<2)]=cscale(z,amp_by_w[w])
    pure_local.append((3,u))
purified=make_product(pure_local)
lab=(0,1,2,3,6,7,8,9)
tests=0
for d in (0,2,4,6,8):
    for I0 in combinations(range(8),d):
        expected=Q(0)
        for a,b in product(*data):
            mode=make_product([(2,a[1]),(2,b[1])])
            expected+=a[0]*b[0]*expectation(mode,I0)
        assert expected==expectation(purified,tuple(lab[i] for i in I0))
        tests+=1
print("PASS exact violation moments and coefficient budgets",checked)
print("PASS direct mixed/purified even data words",tests)
