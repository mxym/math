"""Exact replay of alternating Pauli graph normalization and chain leaves."""

from itertools import combinations, combinations_with_replacement, permutations
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("normal python3 required")

def span_solve(cols, rhs):
    basis = {}
    for j, col0 in enumerate(cols):
        c, w = col0, 1<<j
        while c and c.bit_length() in basis:
            a, b = basis[c.bit_length()]
            c ^= a
            w ^= b
        if c:
            basis[c.bit_length()] = (c,w)
    w = 0
    while rhs:
        j = rhs.bit_length()
        if j not in basis:
            return len(basis), None
        a, b = basis[j]
        rhs ^= a
        w ^= b
    return len(basis), w

def parity(x):
    return x.bit_count()&1

def adjacent(a, cols):
    n = a + len(cols)
    out = [0]*n
    for j,col in enumerate(cols,start=a):
        out[j] = col
        for i in range(a):
            if col>>i & 1:
                out[i] |= 1<<j
    return out

def masks(n, groups):
    even, equal = [], []
    for x in range(1,1<<n):
        p = [parity(x&g) for g in groups]
        if not any(p):
            even.append(x)
        if all(v==p[0] for v in p):
            equal.append(x)
    return even, equal

def is_bad(adj, x):
    b = x
    while b:
        i = (b&-b).bit_length()-1
        if not parity(adj[i]&x):
            return False
        b &= b-1
    return True

def chain(adj, central, block):
    vals = [adj[i]&block for i in central]
    return all((x&y)==x or (x&y)==y for x,y in combinations(vals,2))

def corners(adj, sites, leaf_masks):
    vecs = [[(adj[i]&g).bit_count() for i in sites] for g in leaf_masks]
    limits = [(min(v),max(v)) for v in vecs]
    return [i for j,i in enumerate(sites)
            if all(vec[j] in limit for vec,limit in zip(vecs,limits))]

def complete_order(adj,a,leaf_masks,tail=0):
    sites = list(range(a))
    spare = list(range(a,len(adj)))
    active = (1<<a)-1
    ret = []
    while True:
        ready = [j for j in spare if (adj[j]&active) in (0,active)]
        ret += ready
        spare = [j for j in spare if j not in ready]
        if not sites:
            assert not spare
            return ret,None
        if len(sites)<=tail:
            return ret+sites+spare,None
        choices = corners(adj,sites,leaf_masks)
        if not choices:
            return None,sites
        i = choices[0]
        ret.append(i)
        sites.remove(i)
        active ^= 1<<i

def alt_witness(adj,stuck,groups):
    yy,zz = groups[1:]
    u = min(stuck,key=lambda j:(yy&adj[j]).bit_count())
    v = max(stuck,key=lambda j:(yy&adj[j]).bit_count())
    w = min(stuck,key=lambda j:(zz&adj[j]).bit_count())
    t = max(stuck,key=lambda j:(zz&adj[j]).bit_count())
    assert len({u,v,w,t})==4
    core = sum(1<<j for j in [u,v,w,t])
    y1 = (adj[w]&adj[t]) & yy & ~adj[u]
    y3 = adj[v] & yy & ~(adj[w]|adj[t])
    z1 = (adj[u]&adj[v]) & zz & ~adj[w]
    z3 = adj[t] & zz & ~(adj[u]|adj[v])
    assert all(z for z in [y1,y3,z1,z3])
    m = core | (y1&-y1) | (y3&-y3) | (z1&-z1) | (z3&-z3)
    assert m.bit_count()==8 and all(not parity(m&g) for g in groups)
    assert is_bad(adj,m)

def cutrank(adj,order):
    past = 0
    full = (1<<len(order))-1
    mx = 0
    for i in order:
        past |= 1<<i
        cols = [adj[j]&(full^past) for j in order if past>>j & 1]
        mx = max(mx,span_solve(cols,0)[0])
    return mx

def gs(a,b):
    return (a[0]+b[0],a[1]+b[1])

def gm(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])

def neg(a,s):
    return (-a[0],-a[1]) if s else a

def amplitude(adj, y, weights, order=None):
    n=len(adj)
    if order is None:
        r=(0,0)
        for u in range(1<<n):
            z=parity(u&y)
            v=(1,0)
            for i in range(n):
                if (u>>i)&1:
                    z ^= parity(adj[i]&u&((1<<i)-1))
                    v=gm(v,(0,weights[i][1]))
                else:
                    v=gm(v,(weights[i][0],0))
            r=gs(r,neg(v,z))
        return r
    states={0:(1,0)}
    future=(1<<n)-1
    for i in order:
        future ^= 1<<i
        nxt={}
        for h,v in states.items():
            for x in (0,1):
                q = (h&future)^((adj[i]&future) if x else 0)
                w = (0,weights[i][1]) if x else (weights[i][0],0)
                nxt[q]=gs(nxt.get(q,(0,0)),
                          neg(gm(v,w), x*((h^y)>>i&1)))
        states=nxt
    return states[0]

exh = good = tied = witnesses = 0
maxcut = 0
rng=Random(1826)
for a,b,c in product(range(1,5),range(1,3),range(1,3)):
    n=a+b+c
    group_masks=[(1<<a)-1,((1<<b)-1)<<a,((1<<c)-1)<<(a+b)]
    ve,va=masks(n,group_masks)
    for cols in product(range(1<<a),repeat=b+c):
        adj=adjacent(a,cols)
        ok0=not any(is_bad(adj,x) for x in ve)
        ok1=not any(is_bad(adj,x) for x in va)
        assert ok0 == ok1
        if all(chain(adj,range(a),g) for g in group_masks[1:]):
            order,stuck=complete_order(adj,a,group_masks[1:])
            assert ok0 == (order is not None)
            if ok0:
                w=cutrank(adj,order)
                assert w<=4
                maxcut=max(maxcut,w)
                good+=1
            else:
                alt_witness(adj,stuck,group_masks)
                witnesses+=1
        else:
            assert not ok0
        exh+=1

# Extra threshold charts with 5 central vertices and repeated cut positions.
for perm in permutations(range(5)):
    for p,q in combinations_with_replacement(range(6),2):
        for r,s in [(0,0),(1,3),(2,2),(2,4),(3,4),(5,5)]:
            adj=adjacent(5,[(1<<p)-1,(1<<q)-1,
                             sum(1<<i for i in perm[:r]),
                             sum(1<<i for i in perm[:s])])
            gr=[31,96,384]
            ve,va=masks(9,gr)
            order,stuck=complete_order(adj,5,gr[1:])
            assert (order is not None)==(not any(is_bad(adj,x) for x in ve))
            assert (order is not None)==(not any(is_bad(adj,x) for x in va))
            if order is None:
                alt_witness(adj,stuck,gr)
            else:
                assert cutrank(adj,order)<=4
            tied+=1

# Independently generate arbitrary isotropic spaces and re-find an alternating
# matrix by an overdetermined binary linear system on its off-diagonal entries.
conv = 0
for n in range(1,8):
    full=(1<<n)-1
    for q in range(96):
        r=max(0,n-q%5)
        L=[]
        while len(L)<r:
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            g=x|(z<<n)
            if all(not parity((x&(h>>n))^(z&(h&full))) for h in L):
                if span_solve(L,g)[1] is None:
                    L.append(g)
        words=[0]
        for g in L:
            words += [g^h for h in words]
        if not all(((g&full)&~(g>>n)) for g in words[1:]):
            continue
        X,Z0=[g&full for g in L],[g>>n for g in L]
        rhs=sum(parity(x&z)<<i for i,(x,z) in enumerate(zip(X,Z0)))
        cols=[sum(((z>>j)&1)<<i for i,z in enumerate(Z0))
              for j in range(n)]
        _,s=span_solve(cols,rhs)
        assert s is not None
        X=[x^(s&z) for x,z in zip(X,Z0)]
        assert span_solve(X,0)[0]==r
        assert all(not parity(x&z) for x,z in zip(X,Z0))
        U=list(combinations(range(n),2))
        cols=[sum(((((x>>i)&1)<<j)|(((x>>j)&1)<<i))<<(t*n)
                  for t,x in enumerate(X)) for i,j in U]
        rhs=sum(z<<(t*n) for t,z in enumerate(Z0))
        _,v=span_solve(cols,rhs)
        assert v is not None
        adj=[0]*n
        for t,(i,j) in enumerate(U):
            if v>>t&1:
                adj[i]|=1<<j
                adj[j]|=1<<i
        for x,z in zip(X,Z0):
            assert sum(parity(x&adj[i])<<i for i in range(n))==z
        conv+=1

# Multiple independent leaf classes, with a jointly generated corner order.
transfer=0
for g in range(1,5):
    for j in range(18):
        a=2+j%3
        cols=[]
        gr=[(1<<a)-1]
        at=a
        for h in range(g):
            order0=[]
            for i in reversed(range(a)):
                where=rng.randrange(2)
                order0=([i]+order0) if where else (order0+[i])
            hsize=rng.randrange(1,3)
            for _ in range(hsize):
                c=rng.randrange(a+1)
                cols.append(sum(1<<i for i in order0[:c]))
            gr.append(((1<<hsize)-1)<<at)
            at+=hsize
        adj=adjacent(a,cols)
        order,stuck=complete_order(adj,a,gr[1:])
        assert order is not None and stuck is None
        assert cutrank(adj,order)<=g+2
        ve,_=masks(at,gr)
        assert not any(is_bad(adj,x) for x in ve)
        weights=[(rng.randrange(1,4),rng.randrange(-3,4))
                 for _ in range(at)]
        for y in [0,rng.randrange(1<<at),rng.randrange(1<<at)]:
            assert amplitude(adj,y,weights,order)==amplitude(adj,y,weights)
            transfer+=1

# Three orders can lack a common corner on an odd central set without
# producing a nonzero compatible word under all-even class constraints.
adj=adjacent(3,[1,3,2,6,4,5])
gr=[7,24,96,384]
assert complete_order(adj,3,gr[1:])[0] is None
assert not any(is_bad(adj,x) for x in masks(9,gr)[0])

# Independently detect any compatible support in a leaf star by searching only
# central supports and testing each even leaf selection by a linear span.
def support_by_span(adj,a,leaf_masks):
    for S in range(1,1<<a):
        if parity(S):
            continue
        basis=[]
        for g in leaf_masks:
            slots=[adj[j]&S for j in range(a,len(adj)) if g>>j&1
                   and parity(adj[j]&S)]
            if slots:
                basis += [y^slots[0] for y in slots[1:]]
        if span_solve(basis,S)[1] is not None:
            return True
    return False

strict = 0
for a,g,reps in [(4,3,0),(5,3,80),(6,4,80),(7,5,80)]:
    aa=tuple(range(a))
    if reps:
        orders=[tuple(tuple(rng.sample(aa,a)) for _ in range(g))
                for _ in range(reps)]
    else:
        orders=[(aa,p,q) for p,q in product(permutations(aa),repeat=2)]
    for ps in orders:
        cols=[sum(1<<i for i in p[:b]) for p in ps
              for b in range(1,a)]
        gr=[((1<<(a-1))-1)<<(a+(a-1)*i) for i in range(g)]
        adj=adjacent(a,cols)
        order,_=complete_order(adj,a,gr,tail=3)
        assert (order is not None) != support_by_span(adj,a,gr)
        if order is not None:
            assert cutrank(adj,order)<=g+4
        strict+=1

aa=4
cols=[S for i in range(4) for S in
      (1<<((i+1)%4),(1<<((i+1)%4))|(1<<i))]
gr=[3<<(4+i*2) for i in range(4)]
adj=adjacent(4,cols)
assert complete_order(adj,4,gr,tail=3)[0] is None
assert not support_by_span(adj,4,gr)

print("strict many-leaf cases:",strict)
print("two-leaf matrices:",exh,"unbiased:",good,"eight-site:",witnesses)
print("extra tied charts:",tied,"max replayed basic cutrank:",maxcut)
print("diagonal conversions:",conv,"complex transfers:",transfer)
print("alternating chain leaves: exact checks pass")
