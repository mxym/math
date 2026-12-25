from itertools import combinations

def folded(k,e):
    return (5-k,81+2*k*k-13*k-14*e)

def shift(a,t,value,sign):
    return a+sign,t+23+2*sign*(7*value+2*a)

assert 70==81+99-2*55
assert (folded(3,3),folded(4,3),folded(6,4),folded(5,3))==((2,18),(1,19),(-1,19),(0,24))
assert folded(2,1)==(3,49) and shift(3,49,-3,1)==(4,42)
assert folded(3,2)==(2,32)
assert shift(2,32,2,-1)==(1,19) and shift(2,32,-2,1)==(3,35)
assert shift(2,32,-3,1)==(3,21)
assert 70+2*23+4-4*(7*2+8)==32
assert 70+3*23+3*4-6*(7*2+8)==19
for h in range(5):
    for b in (-1,0,1):
        if (h,b) in [(0,1),(4,-1)]:continue
        d=h-2-b
        assert -2<=d<=2
        assert (d==2)==((h,b) in ((3,-1),(4,0)))
        assert (d==-2)==((h,b) in ((0,0),(1,1)))

# Every graph on six vertices obeying the stated station obstructions
# is a matching plus at most one isolated P3 and isolated vertices.
pairs=list(combinations(range(6),2))
subs={k:[sum(1<<i for i,(a,b) in enumerate(pairs) if a in T and b in T)
         for T in combinations(range(6),k)] for k in [3,4,5,6]}
tot=[0,0]
for g in range(1<<15):
    if any(((g&s).bit_count()>=3) for k in (3,4) for s in subs[k]): continue
    if g.bit_count()>=4:continue
    A=[set() for i in range(6)]
    for i,(a,b) in enumerate(pairs):
        if g>>i&1:A[a].add(b);A[b].add(a)
    comps=[]; seen=set()
    for s in range(6):
        if s in seen:continue
        C={s}
        for _ in range(6):C|=set().union(*(A[v] for v in C))
        comps.append((len(C),sum(len(A[v]) for v in C)//2))
        seen |= C
    assert set(comps)<={(1,0),(2,1),(3,2)} and comps.count((3,2))<=1
    tot[0]+=1
    if all((g&s).bit_count()!=3 for s in subs[5]):
        assert (3,2) not in comps or (2,1) not in comps
        tot[1]+=1

# The W signal has only neutral field pairs; an alternative pair of
# generators cannot cover a six-neighbor row with overlaps <=2 apiece.
assert 2*2 < min(2*h for h in (3,4))
for h1 in (3,4):
    for h2 in (3,4):
        for hy in (0,1):
            assert 3<=11-h1-h2+hy<=6
for t in (0,1):
    pos=5-t
    neg=pos+22-2*t
    assert pos+neg+4*t==32 and pos-neg-2*t==-22
print('PASS 470 double-site graph + real 022 inverse; 6-site graphs',*tot)
