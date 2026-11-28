#!/usr/bin/env python3
"""Exact checks for the three extremal affine-derivative bent classes."""
from collections import deque, Counter
from itertools import combinations
from math import prod


PAIRS = list(combinations(range(4),2))
FORMS = tuple(range(64))
RAW = ((14,18,29,60),(28,15,33,60),(14,18,29,33))
REPS = tuple(tuple(sorted(xs)) for xs in RAW)


def q(x):
    return (((x>>0)&1)*((x>>5)&1))^(((x>>1)&1)*((x>>4)&1))^(((x>>2)&1)*((x>>3)&1))


def b(x,y):
    return q(x)^q(y)^q(x^y)


def star(x):
    return sum(((x>>i)&1) << (5-i) for i in range(6))


def span(xs):
    out = {0}
    for x in xs:
        out |= {a^x for a in out}
    return out


def act(a,z):
    out = 0
    for k,(i,j) in enumerate(PAIRS):
        if a>>k&1:
            out ^= (((z>>i)&1)<<j) ^ (((z>>j)&1)<<i)
    return out


def pair(a,x,y):
    return (act(a,x)&y).bit_count()%2


NON = tuple(a for a in FORMS if q(a))
assert len(NON)==28
for a in NON:
    assert all(act(star(a),act(a,z))==z for z in range(16))


# These are all elementary coordinate additions of F_2^4.
perm = []
for i in range(4):
    for j in range(4):
        if i==j:
            continue
        basis = [1<<k for k in range(4)]
        basis[i] ^= 1<<j
        out = tuple(sum(pair(a,basis[r],basis[s])<<k
                        for k,(r,s) in enumerate(PAIRS)) for a in FORMS)
        assert len(set(out))==64 and all(q(a)==q(v) for a,v in enumerate(out))
        perm.append(out)

valid = set()
for arr in combinations(NON,4):
    W = span(arr)
    if len(W)!=16:
        continue
    perp = {t for t in FORMS if all(b(x,t)==0 for x in W)}
    if any(x and not q(x) for x in perp):
        continue
    valid.add(arr)
    # Direct check of the full-rank property used to remove affine slices.
    assert all(len({act(a,x) for a in arr})>1 for x in range(1,16))
    assert len(perp)==4
assert len(valid)==7000

parts = []
reached = set()
for arr in REPS:
    queue = deque([arr])
    seen = {arr}
    while queue:
        a = queue.popleft()
        for pi in perm:
            z = tuple(sorted(pi[x] for x in a))
            if z not in seen:
                seen.add(z)
                queue.append(z)
    assert reached.isdisjoint(seen)
    assert seen<=valid
    assert tuple(sorted(star(a) for a in arr)) in seen
    reached.update(seen)
    parts.append(len(seen))
assert reached==valid and parts==[280,3360,3360]


# Exact independent recurrence over all small subspaces.
groups = [{1:(0,)}]
for d in range(6):
    nxt = {}
    for s,u in groups[-1].items():
        for x in range(1,64):
            if s>>x&1:
                continue
            v = u+tuple(x^z for z in u)
            t = sum(1<<z for z in v)
            nxt[t]=v
    groups.append(nxt)
assert [len(x) for x in groups]==[1,63,651,1395,651,63,1]
flat=[(s,u) for g in groups for s,u in g.items()]
qual={s for s,u in flat
      if all(q(x) or any(b(x,y) for y in u) for x in range(1,64))}
assert Counter(s.bit_count().bit_length()-1 for s in qual)=={4:56,5:28,6:1}


def gaussian_binomial(n,r):
    a = prod((2**n-2**j) for j in range(r))
    b = prod((2**r-2**j) for j in range(r))
    assert a % b == 0
    return a//b


count_data = {}
for n in (4,5,6):
    k = 1 << (n-2)
    J = {}
    for mask,u in flat:
        A = [x for x in u if q(x)]
        z = sum(sum(1-2*((x&a).bit_count()%2) for x in A)**k for a in FORMS)
        assert z%64==0
        J[mask] = len(A)**k-z//64-sum(v for t,v in J.items() if mask&t==t)
        assert J[mask]>=0
    dims = [sum(J[mask] for mask in qual if mask.bit_count()==1<<d)
            for d in (4,5,6)]
    r = n-2
    multi = (gaussian_binomial(2*n,r)*prod(2**(2*n-r)-2**j for j in range(r))
             *2**(r+5*k))
    count_data[n] = (dims,multi*sum(dims))
assert count_data[4]==([168000,0,0],29711465384509440000)
assert count_data[5]==([4812192000,95218744320,257709957120],
                       39634352867712687143652041368692326400)
for n in range(4,13):
    ell=2*n-6
    s=n-4
    gl=lambda d: prod(2**d-2**j for j in range(d))
    sp=2**(s*s)*prod(2**(2*i)-1 for i in range(1,s+1))
    assert gl(2*s)%sp==0
    ext=(gaussian_binomial(2*n,ell)*gaussian_binomial(ell,2)*
         (gl(2*s)//sp)*(63*62)*2**(12*s+ell+20)*168000)
    assert ext%25==0
    if n==4:
        assert ext==count_data[4][1]
    # Integer EA orbit stabilizer sizes, an extra accounting check.
    whole=2**(4*n+1)*gl(2*n)
    for cls in (ext//25,12*ext//25):
        assert whole%cls==0


def eval_quad(a,z):
    return sum(1 for k,(i,j) in enumerate(PAIRS)
               if (a>>k&1) and (z>>i&1) and (z>>j&1))%2


def table(arr,s):
    out=[]
    for x in range(1<<(8+2*s)):
        z=x&15
        v=x>>4&3
        u=x>>6&3
        w=x>>8
        add=sum((w>>2*i&1)*(w>>(2*i+1)&1) for i in range(s))
        out.append((eval_quad(arr[v],z)+(u&v).bit_count()+add)%2)
    return out


def fwt(a):
    row=a[:]
    j=1
    while j<len(row):
        for i in range(0,len(row),2*j):
            for k in range(i,i+j):
                x,y=row[k],row[k+j]
                row[k]=x+y
                row[k+j]=x-y
        j*=2
    return row


def anf(f):
    n=len(f).bit_length()-1
    out=f[:]
    for j in range(n):
        for x in range(len(out)):
            if x>>j&1:
                out[x]^=out[x^(1<<j)]
    return out


def derivative(f,a):
    return [f[x]^f[x^a] for x in range(len(f))]


checks=0
for arr in RAW:
    for s in range(3):
        f=table(arr,s)
        n=8+2*s
        assert {abs(x) for x in fwt([1-2*b for b in f])}=={1<<(n//2)}
        assert max(x.bit_count() for x,c in enumerate(anf(f)) if c)==4
        L=[]
        for a in range(len(f)):
            c=f[0]^f[a]
            l=sum((f[1<<i]^f[a^(1<<i)]^c)<<i for i in range(n))
            if all(f[x]^f[x^a]==(c^((l&x).bit_count()%2))
                   for x in range(len(f))):
                L.append(a)
        assert L==list(range(0,len(f),64))
        checks+=1
    # No four-dimensional M-subspace by literal derivative checking,
    # independently of the Pfaffian geometry.
    f=table(arr,0)
    compatible=[]
    for a in range(256):
        d=derivative(f,a)
        compatible.append(sum(1<<b for b in range(256)
                         if all(d[x]==d[x^b] for x in range(256))))
    cur={1:(0,)}
    for targetdim in range(1,5):
        nxt={}
        for mask,u in cur.items():
            available=(1<<256)-1
            for b in u:
                available &= compatible[b]
            available &= ~mask
            while available:
                pt=available&-available
                a=pt.bit_length()-1
                v=u+tuple(x^a for x in u)
                vv=sum(1<<x for x in v)
                nxt[vv]=v
                available&=~(vv^mask)
        cur=nxt
        if targetdim==3:
            assert cur
    assert not cur

print("PASS four-form families and congruence orbits",len(valid),parts)
print("PASS small-space recurrences and integer truth-table counts",len(flat),count_data)
print("PASS explicit Walsh/affine-derivative checks and full core M-search",checks,len(REPS))
