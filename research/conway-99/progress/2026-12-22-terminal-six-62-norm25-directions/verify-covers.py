"""Exact seven/eight square covers and integer 016 supply certificates."""
from collections import deque
from itertools import product
import json, sys
from pathlib import Path

F = range(7)
V = list(product(F, repeat=4))
def dot(x, y):
    return (x[0]*y[0] + x[1]*y[1] + x[2]*y[2] + 3*x[3]*y[3]) % 7

def first(x):
    return next((a for a in x if a),0)

normals = [x for x in V if dot(x,x)==2 and 1<=first(x)<=3]
points = [x for x in V if dot(x,x)==0 and first(x)==1]
assert len(normals)==175 and len(points)==50
covers = [sum(1<<i for i,p in enumerate(points) if dot(p,x)==0) for x in normals]
assert all(x.bit_count()==8 for x in covers)
near = [[j for j,u in enumerate(covers) if u>>i&1] for i in range(50)]
all_bits = (1<<50)-1
out, nodes = set(), 0
def search(uncovered, candidates, left, chosen):
    global nodes
    nodes += 1
    if not uncovered:
        if left:
            return  # size-8 supersets of seven-covers are handled separately.
        found = tuple(sorted(chosen))
        assert found not in out
        out.add(found)
        return
    u=uncovered.bit_count()
    if not left or u>8*left:
        return
    minimum=max(1,u-8*(left-1))
    gains={j:(uncovered & covers[j]).bit_count() for j in candidates}
    gains={j:w for j,w in gains.items() if w>=minimum}
    if sum(sorted(gains.values(),reverse=True)[:left])<u:
        return
    ordered=min(([j for j in near[i] if j in gains]
                 for i in range(50) if uncovered>>i&1),key=len)
    ordered.sort(key=lambda j:-gains[j])
    active=set(gains)
    for j in ordered:
        active.remove(j)
        search(uncovered & ~covers[j], sorted(active), left-1, chosen+[j])

def elements(m):
    while m:
        b=m&-m
        yield b.bit_length()-1
        m^=b

def mask(L):
    return sum(1<<j for j in L)

def anti(x):
    return tuple((-i)%7 for i in x) if first(x)>3 else tuple(x)

# Orthogonal transitivity on square directions lets us fix the first member.
search(all_bits & ~covers[0],range(1,175),6,[0])
ix={x:i for i,x in enumerate(normals)}
all_tangents=set()
for j,x in enumerate(normals):
    for p in points:
        if dot(p,x)==0:
            a=tuple(sorted(ix[anti([(u+t*v)%7 for u,v in zip(x,p)])] for t in F))
            assert len(set(a))==7
            all_tangents.add(a)
of_base={a for a in all_tangents if 0 in a}
assert len(all_tangents)==200 and len(of_base)==8 and out==of_base
print('All 7-covers: truncated tangent lines; 8 through the fixed direction.',flush=True)

# Retain only eight-covers with no seven-cover subset.
if len(sys.argv)>1:
    # Optional independently enumerated covers supplied by the C++ search.
    rawsets={tuple(map(int,l.split())) for l in Path(sys.argv[1]).read_text().splitlines()}
    assert len(rawsets)==1568
    assert all(len(x)==8 and 0 in x and len(set(x))==8 and mask(x)>0 for x in rawsets)
    # In this mode the C++ enumeration establishes completeness. In default
    # mode every cover is enumerated here without external data or a compiler.
    for a in rawsets:
        U=0
        for j in a:U|=covers[j]
        assert U==all_bits
else:
    out.clear();search(all_bits & ~covers[0],range(1,175),7,[0])
    assert len(out)==1876
    ts=[mask(a) for a in all_tangents]
    rawsets={a for a in out if not any(mask(a)&b==b for b in ts)}
assert len(rawsets)==1568
sets={mask(a) for a in rawsets}

# Use reflections in nonsingular directions of the fixed normal's perp.
def refl(n,x):
    c=2*dot(n,x)*pow(dot(n,n),-1,7)%7
    return anti([(a-c*b)%7 for a,b in zip(x,n)])
perms=[tuple(1<<ix[refl(n,x)] for x in normals)
       for n in V if first(n)==1 and dot(n,n)!=0 and dot(n,normals[0])==0]
assert len(perms)==49
ok=[mask(j for j,y in enumerate(normals) if dot(x,y) not in (3,4))for x in normals]

def superpools(cls):
    own=set();cnt=0
    def run(cand,chosen):
        nonlocal cnt
        cnt+=1
        br=None;ww=176
        for a in cls:
            if a&chosen:continue
            a&=cand;l=a.bit_count()
            if l<ww:br=a;ww=l
            if l==0:return
        if br is None:
            total=(1<<175)-1
            for j in elements(chosen):total&=ok[j]
            own.add(total)
            return
        while br:
            b=br&-br;br^=b;cand^=b
            run(cand&ok[b.bit_length()-1],chosen|b)
    run((1<<175)-1,0)
    return cnt,own

records=json.loads(Path(__file__).with_name('eight-duals.json').read_text())
assert len(records)==7
visited=set()
for A, sz, branch_nodes, certificates in records:
    curr=mask(A)
    assert curr in sets and curr not in visited
    seen={curr}
    q=deque([curr])
    while q:
        k=q.popleft()
        z=list(elements(k))
        for g in perms:
            t=sum(g[j] for j in z)
            if t not in seen:
                seen.add(t);q.append(t)
    assert len(seen)==sz and seen<=sets and not visited&seen
    visited|=seen
    singles=[]
    for i,h in enumerate(points):
        possible=[j for j in A if covers[j]>>i&1]
        assert possible
        if len(possible)==1:
            y=normals[possible[0]]
            singles.append(mask(j for j,x in enumerate(normals)
                                if covers[j]>>i&1 and dot(x,y)==0))
    if branch_nodes:
        n,pools=superpools(singles)
        assert n==branch_nodes
    else:
        pools={(1<<175)-1}
    assert pools=={int(a,16) for a,_ in certificates}
    for h,w in certificates:
        h=int(h,16)
        assert h in pools and len(w)==50+len(singles)
        assert all(isinstance(x,int) and x>=0 for x in w)
        for j in elements(h):
            coefficient=sum(w[i] for i in elements(covers[j]))
            coefficient-=sum(w[i+50] for i,S in enumerate(singles) if S>>j&1)
            assert coefficient>=0
        rhs=35*sum(w[:50])-18*sum(w[50:])
        assert rhs<0
        print('8-cover orbit',sz,'singleton extensions',len(singles),
              'candidate directions',h.bit_count(),'strict RHS',rhs,flush=True)
assert visited==sets
print('Verified all seven 8-cover orbits, none satisfies the necessary 016 quotas.')
