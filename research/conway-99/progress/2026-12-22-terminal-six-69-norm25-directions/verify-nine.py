"""Exact seven/eight square covers and integer 016 supply certificates."""
from collections import deque
from itertools import product, combinations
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

import gzip
from hashlib import sha256
from pathlib import Path
def open_cov(name,size):
    result=set()
    for l in Path(name).read_text().splitlines():
        a=tuple(map(int,l.split()))
        assert len(a)==size and a[0]==0 and a==tuple(sorted(set(a)))
        assert 0<=a[0] and a[-1]<175
        result.add(mask(a))
    return result

def primitive(s, allowed, w):
    allowed=int(allowed,16)
    assert len(w)==50+len(s) and all(isinstance(i,int) and i>=0 for i in w)
    for j in elements(allowed):
        val=sum(w[i] for i in elements(covers[j]))
        val-=sum(w[50+i] for i,a in enumerate(s)if a>>j&1)
        assert val>=0
    assert 35*sum(w[:50])-18*sum(w[50:])<0

def clauses(A):
    S=[]
    for i,h in enumerate(points):
        z=[j for j in A if covers[j]>>i&1]
        assert z
        if len(z)==1:
            y=normals[z[0]]
            S.append(mask(j for j,x in enumerate(normals)
                        if covers[j]>>i&1 and dot(x,y)==0))
    return S

def superpools(cls):
    result=set();count=0
    def run(cand,chosen):
        nonlocal count
        count+=1
        br=None;nmin=176
        for a in cls:
            if a&chosen:continue
            a&=cand;l=a.bit_count()
            if l<nmin:br=a;nmin=l
            if l==0:return
        if br is None:
            total=(1<<175)-1
            for j in elements(chosen):total&=ok[j]
            result.add(total)
            return
        while br:
            b=br&-br;br^=b;cand^=b
            run(cand&ok[b.bit_length()-1],chosen|b)
    run((1<<175)-1,0)
    return count,result

def reflection(n,x):
    u=2*dot(n,x)*pow(dot(n,n),-1,7)%7
    return anti(tuple((a-u*b)%7 for a,b in zip(x,n)))

def stabilizer_gens():
    # Generate the same projective group as all reflections in the fixed
    # direction's perpendicular, without a numerical or external group code.
    rel=[tuple(ix[reflection(n,x)]for x in normals)for n in V
         if first(n)==1 and dot(n,n)!=0 and dot(n,normals[0])==0]
    assert len(rel)==49
    def closure(gs):
        e=tuple(range(175)); S={e}; Q=deque([e])
        while Q:
            a=Q.popleft()
            for b in gs:
                c=tuple(b[i]for i in a)
                if c not in S:S.add(c);Q.append(c)
        return S
    gs=[];G=closure(gs)
    for a in rel:
        if a not in G:gs.append(a);G=closure(gs)
    assert len(G)==672 and len(gs)==5
    return [tuple(1<<j for j in p)for p in gs]

ok=[mask(j for j,y in enumerate(normals) if dot(x,y) not in (3,4))for x in normals]
z=Path(__file__).with_name('nine-duals.json.gz').read_bytes()
assert sha256(z).hexdigest()=='430badc524f446f9c4b9efa7799bbadad001386e90b5e7a139328946c71c18b7'
records=json.loads(gzip.decompress(z))
assert len(records)==3594
nontrivial8=open_cov(sys.argv[1],8)
nontrivial9=open_cov(sys.argv[2],9)
assert (len(nontrivial8),len(nontrivial9))==(1568,1720337)
# Any nine-cover without a seven-cover is minimal or extends a nontrivial
# 8-cover. In the latter case fix a member of that subcover by transitivity.
all9=nontrivial9
for m in nontrivial8:
    for j in range(1,175):
        if not m>>j&1:all9.add(m|1<<j)
assert len(all9)==1945530
gs=stabilizer_gens();seen=set();ndual=0
for A,expected,expected_nodes,duals in records:
    a=mask(A)
    assert a in all9 and a not in seen
    orb={a};Q=deque([a])
    while Q:
        b=Q.popleft(); ii=list(elements(b))
        for g in gs:
            c=sum(g[i]for i in ii)
            if c not in orb:orb.add(c);Q.append(c)
    assert len(orb)==expected and not seen&orb and orb<=all9
    seen|=orb
    cls=clauses(A)
    n,pools=superpools(cls)
    assert n==expected_nodes and pools=={int(p,16)for p,_ in duals}
    for p,y in duals:primitive(cls,p,y);ndual+=1
assert seen==all9 and ndual==824
print('All 3,594 nontrivial nine-cover orbits excluded; 824 exact duals.',flush=True)

# Nine-covers extending a truncated tangent. The 200 seven-covers form a
# single isometry orbit (transitivity on a norm-2 direction, and on the
# singular directions of its nondegenerate ternary perpendicular).
u=normals[0]; w=next(h for h in points if dot(h,u)==0)
T=[ix[anti(tuple((a+t*b)%7 for a,b in zip(u,w)))] for t in F]
single0={i for i,h in enumerate(points)if sum(covers[j]>>i&1 for j in T)==1}
assert len(single0)==49
good=[j for j,x in enumerate(normals)if j not in T and dot(x,w)!=0]
def need_dual(a,b):
    # Two outsiders must dirty 16 distinct baseline singleton points,
    # since 18*34 > 7*35+2*(218-35). In good they avoid the radical point,
    # and so disjoint footprints are the only remaining case.
    if covers[a]&covers[b]:return False
    cls=clauses(T+[a,b])
    assert len(cls)==33
    # If no mass perpendicular to w supplies seven singleton points, its
    # unit capacity drops to six, and 6*35+2*(218-35) < 18*33.
    return any(sum(S>>j&1 for S in cls)>=7
               for j,x in enumerate(normals)if dot(x,w)==0)
rem={(i,j)for i,j in combinations(good,2) if need_dual(i,j)}
assert len(rem)==1176

q=next(x for x in V if dot(x,x)==0 and dot(x,w)==1 and dot(x,u)==0)
v=next(x for x in V if dot(x,x)==2 and dot(x,u)==dot(x,q)==dot(x,w)==0)
basis=(w,u,q,v)
coords={tuple(sum(c*a[i]for c,a in zip(t,basis))%7 for i in range(4)):t
        for t in product(F,repeat=4)}
assert len(coords)==2401
sup=[x for x in V if dot(x,x)==2]
Tc=[coords[x]for x in normals]; grp=set()
for c in range(1,7):
    W=tuple(c*x%7 for x in w)
    for j in T:
        for eps in (1,6):
            U=tuple(eps*x%7 for x in normals[j])
            for Q in V:
                if dot(Q,Q) or dot(W,Q)!=1 or dot(U,Q):continue
                for E in sup:
                    if dot(E,W) or dot(E,U) or dot(E,Q):continue
                    G=(W,U,Q,E)
                    pp=tuple(ix[anti(tuple(sum(t[k]*G[k][i]for k in range(4))%7
                                          for i in range(4)))]for t in Tc)
                    assert {pp[j]for j in T}==set(T)
                    grp.add(pp)
assert len(grp)==588
more=json.loads(Path(__file__).with_name("nine-tangent-orbits.json").read_text())
assert len(more)==4
for a,b,size,n,duals in more:
    orb={tuple(sorted((g[a],g[b])))for g in grp}
    assert len(orb)==size and orb<=rem
    rem-=orb
    cls=clauses(T+[a,b])
    nc,pools=superpools(cls)
    assert n==nc and pools=={int(z,16)for z,_ in duals}
    for z,y in duals:primitive(cls,z,y)
assert not rem
print('All four surviving tangent-plus-two orbits excluded; no nine-cover can meet the physical quotas.',flush=True)
