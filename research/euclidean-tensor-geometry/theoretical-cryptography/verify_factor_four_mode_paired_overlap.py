#!/usr/bin/env python3
"""Exact quartet algebra and transported-parent checks."""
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


omega=cat(1)
quads={}
D=set()
for w in range(9):
    for I in combinations(range(8),w):
        z=ex(omega,I)
        if z!=ZERO:
            assert abs2(z)==1
            D.add(mask(I))
            if w==4:
                assert z[1]==0
                quads[I]=z[0]
assert Counter(x.bit_count() for x in D)=={0:1,4:14,8:1}
assert all(a^b in D and (a&b).bit_count()%2==0 for a in D for b in D)
cos={x:min(x^d for d in D) for x in range(256)}
dist=defaultdict(Counter)
for x,r in cos.items():
    dist[r][x.bit_count()]+=1
assert Counter(tuple(sorted(val.items())) for val in dist.values())=={
    ((0,1),(4,14),(8,1)):1,
    ((2,4),(4,8),(6,4)):7,
    ((1,1),(3,7),(5,7),(7,1)):8}
P=list(combinations(range(8),2))
def parity(q):
    return (-1)**sum(x>y for i,x in enumerate(q) for y in q[i+1:])
def q4(I,J):
    a=I+J
    return 0 if len(set(a))<4 else parity(a)*quads.get(tuple(sorted(a)),Q(0))
Q4=[[q4(I,J) for J in P] for I in P]
for i in range(28):
    for j in range(28):
        assert sum(Q4[i][l]*Q4[l][j] for l in range(28))==3*(i==j)-2*Q4[i][j]

expected=[8,16,16,16]
saturation=[]
for k in range(1,5):
    syndromes=defaultdict(list)
    for I in combinations(range(8*k),4):
        word=mask(I)
        s=tuple(cos[(word>>(8*j))&255] for j in range(k))
        syndromes[s].append(I)
    assert len(syndromes[(0,)*k])==14*k
    assert max(len(v) for s,v in syndromes.items() if any(s))==expected[k-1]
    if k==2:
        saturation=next(v for s,v in syndromes.items() if len(v)==16 and any(s))
v=cat(2)
w0=stab(v,saturation[0])
acc={}
for I in saturation:
    w=stab(v,I)
    x,y=cscale(inner(w0,w),1/inner(v,v)[0])
    assert y==0 and x in (-1,1)
    for p,z in w.items():
        add_at(acc,p,cscale(z,x))
assert inner(v,acc)==ZERO and inner(acc,acc)[0]==16**2*inner(v,v)[0]


def uv(v,rotations):
    for a,c,t,s in rotations:
        v=spin(v,a,c,t,s)
    return v


def wedge_action(vec,a,c,t,s):
    t2,s2=t*t-s*s,2*t*s
    out=defaultdict(Q)
    for I,z in vec.items():
        ia = a in I
        ic = c in I
        if ia==ic:
            out[I]+=z
            continue
        out[I]+=t2*z
        old,new,cross=(a,c,-s2) if ia else (c,a,s2)
        J=tuple(new if x==old else x for x in I)
        out[tuple(sorted(J))]+=parity(J)*cross*z
    return {I:z for I,z in out.items() if z}


def parent(v,x,k):
    out={w:cscale(z,Q(k)) for w,z in v.items()}
    for I,a in x.items():
        for w,z in stab(v,I).items():
            add_at(out,w,cscale(z,-a/14))
    return {w:z for w,z in out.items() if z!=ZERO}


def matrix_R(k,rotations):
    R=[[Q(i==j) for j in range(8*k)] for i in range(8*k)]
    for a,c,t,s in rotations:
        v,w=R[a],R[c]
        t2,s2=t*t-s*s,2*t*s
        R[a]=[t2*x+s2*y for x,y in zip(v,w)]
        R[c]=[t2*y-s2*x for x,y in zip(v,w)]
    return R


rng=Random(7120)
checked=0
for k,count in ((1,8),(2,14),(3,12)):
    n=8*k
    x={tuple(j+8*i for j in I):a for i in range(k) for I,a in quads.items()}
    v=cat(k)
    norm=inner(v,v)[0]
    assert not parent(v,x,k)
    for trial in range(count):
        rotations=[]
        for _ in range(5):
            a,c=rng.sample(range(n),2)
            t,s=rng.choice([(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),
                        (Q(1),Q(0)),(Q(0),Q(1)),(Q(12,13),Q(-5,13))])
            rotations.append((a,c,t,s))
        V=uv(v,rotations)
        assert inner(V,V)==(norm,Q(0))
        KV=parent(V,x,k)
        mu1=inner(V,KV)[0]/norm
        var=inner(KV,KV)[0]/norm-mu1**2
        assert mu1>=0 and 0<=var<=16*mu1/7
        p=abs2(cscale(inner(v,V),1/norm))
        assert p*(16+7*mu1)<=16
        X=x.copy()
        for a,c,t,s in rotations[::-1]:
            X=wedge_action(X,a,c,t,-s)
        assert sum(z*z for z in X.values())==14*k
        defect=sum((X.get(I,0)-x.get(I,0))**2 for I in X.keys()|x.keys())
        assert defect==28*mu1
        R=matrix_R(k,rotations)
        W=[[sum(R[i][j]**2 for i in range(8*a,8*a+8) for j in range(8*b,8*b+8))/8
            for b in range(k)] for a in range(k)]
        assert all(sum(row)==1 for row in W)
        assert all(sum(row[j] for row in W)==1 for j in range(k))
        L=Q(28*k)
        for i in range(k):
            for j in range(k):
                for a,c in combinations(range(i*8,i*8+8),2):
                    for b,d in combinations(range(j*8,j*8+8),2):
                        L-=(R[a][b]*R[c][d]-R[a][d]*R[c][b])**2
        assert 28*(k-sum(z*z for row in W for z in row))<=L<=6*defect
        best=max(sum(W[pi[j]][j] for j in range(k)) for pi in permutations(range(k)))
        assert 8*(k-best)<=2*L/7
        checked+=1
print("PASS: local spectrum, coset counts, global 16 and exact saturation")
print("PASS: rational transported parents and exterior rounding",checked)
