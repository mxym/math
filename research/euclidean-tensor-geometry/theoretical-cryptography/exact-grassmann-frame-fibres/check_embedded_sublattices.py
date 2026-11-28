from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def hnfs(index):
    return [(a,b,index//a) for a in range(1,index+1) if not index%a for b in range(a)]


def inside(x,h):
    a,b,c = h
    u,v = x
    return v%c==0 and (u-b*(v//c))%a==0


def lattice(rows):
    i = gcd(*(x*v-y*u for (x,y),(u,v) in combinations(rows,2)))
    if not i:
        return None
    h, = [h for h in hnfs(i) if all(inside(x,h) for x in rows)]
    return h


residue_frames = residue_lattices = inclusion_pairs = 0
for m in (2,3,4):
    rows = list(product(range(m),repeat=2))
    counts = Counter(lattice(tuple(A)+((m,0),(0,m))) for A in product(rows,repeat=3))
    subs = [h for I in range(1,m*m+1) if not m*m%I for h in hnfs(I)
            if inside((m,0),h) and inside((0,m),h)]
    assert set(counts)==set(subs)
    for h in subs:
        favoured = 0
        for g,count in counts.items():
            a,b,c=g
            if inside((a,0),h) and inside((b,c),h):
                favoured += count
            inclusion_pairs += 1
        a,b,c=h
        direct = sum(inside(row,h) for row in rows)**3
        assert favoured==direct and F(favoured,m**6)==F(1,(a*c)**3)
    residue_frames += m**6
    residue_lattices += len(subs)

bounded_frames = embedded = packing = 0
for B in (1,2,3):
    rows=list(product(range(-B,B+1),repeat=2))
    counts=Counter(lattice(U) for U in product(rows,repeat=3))
    counts.pop(None)
    for h,cnt in counts.items():
        a,b,c=h
        available=sum(inside(x,h) for x in rows)
        assert cnt<=available**3
        assert available*(a*c)<=25*B*B
        packing += 1
    bounded_frames += sum(counts.values())
    embedded += len(counts)


def mobius(n):
    mu=[0,1]+[0]*(n-1)
    for a in range(2,n+1):
        mu[a]=-sum(mu[b] for b in range(1,a) if not a%b)
    return mu


rank_one = ray_atoms = 0
for d,B in product((2,3,4),range(2,8)):
    direct = Counter()
    for x in product(range(-B,B+1),repeat=d):
        g=gcd(*x)
        if g:
            v=tuple(y//g for y in x)
            direct[2*(B//max(map(abs,v)))] += 1
    mu=mobius(B)
    primes=[0]+[sum(mu[a]*((2*(t//a)+1)**d-1) for a in range(1,t+1))
                for t in range(1,B+1)]
    checked=Counter()
    for t in range(1,B+1):
        oriented=primes[t]-primes[t-1]
        assert oriented%2==0
        f=2*(B//t)
        checked[f] += f*(oriented//2)
    assert direct==checked
    for q in (d-2,d-1,d):
        assert sum(m**q*p for m,p in direct.items())==sum(m**q*p for m,p in checked.items())
    rank_one += 1
    ray_atoms += len(direct)

print('row residues / residue lattices / inclusions / bounded frames / embedded lattices / packing / rank-one panels / atoms:',
      residue_frames,residue_lattices,inclusion_pairs,bounded_frames,embedded,packing,rank_one,ray_atoms)
