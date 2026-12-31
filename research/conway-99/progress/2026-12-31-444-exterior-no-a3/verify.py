"""Integer checks: D3 weights, the four triples, local states and the last zero class."""
from itertools import product,combinations
from collections import Counter
if not __debug__:raise RuntimeError("assertions required")
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def reps(v):return next((a for a in v if a),0)>0
roots=[x for x in product(range(-1,2),repeat=3) if dot(x,x)==2]
units=[x for x in product(range(-2,3),repeat=3) if all(dot(x,r)in(-2,0,2) for r in roots)]
S=[x for x in units if reps(x) and 0 in x]
H=[x for x in units if reps(x) and 0 not in x]
assert len(roots)==12 and len(units)==15 and len(S)==3 and len(H)==4
# Omit each half line and recover the common support partition of its orthogonal roots.
charts=[]
for j,h in enumerate(H):
    sub=[r for r in roots if reps(r) and not dot(r,h)]
    assert len(sub)==3 and all(abs(dot(x,y))==1 for x,y in combinations(sub,2))
    bits=lambda w:tuple(int(bool(dot(w,r))) for r in sub)
    assert len(set(map(bits,S)))==3 and all(sum(bits(s))==2 for s in S)
    chart=tuple(next(i for i,v in enumerate(H) if bits(v)==bits(s)) for s in S)
    assert set(chart)==set(range(4))-{j}
    charts.append(chart)
assert all(len({p[i]for p in charts})==4 for i in range(3))
# Isotropy imposes equal populations across the four half lines.
def cross(v):return [v[0]*v[1],v[0]*v[2],v[1]*v[2]]
assert all(dot(cross(u),cross(v))==-1 for u,v in combinations(H,2))
assert all(dot(cross(u),cross(u))==3 for u in H)
# Possible bidegrees inside one class by the common-neighbor condition.
def ecount(n):
    if n==0:return {0}
    out=set()
    for a in range(2,n//2+1):
        b=n-a
        # Count pairs of neighbors in the smaller shore; no pair can be used three times.
        for deg in product(range(2,min(a,4)+1),repeat=b):
            if sum(v*(v-1)//2 for v in deg)<=a*(a-1):
                out.add(sum(deg))
    return out
assert ecount(4)=={4} and not ecount(5) and ecount(6)=={6,7}
assert [m for m in range(4,13) if ecount(m) and ecount(12-m)]==[4,6,8,12]
assert 76-8*12<0 and 76-8*8<4*4
assert 76-8*6==4*7 and 3*(19-7-7)>4*3+2
# For half sites enumerate counts (same line, total standard, other half, zero).
# Every standard contact opposes that coordinate. Other half contacts need
# not satisfy all sign constraints, but we keep the full local signed equation.
states=set()
for j,h in enumerate(H):
    others=[v for v in units if 0 not in v and abs(dot(h,v))!=3]
    for c in range(5):
        for v in product(range(5),repeat=3):
            if not all(c+t in (3,4)for t in v) or c+sum(v)>6:continue
            if any(c+t==4 and sum(v)>t for t in v):continue
            for l in range(7-c-sum(v)):
                if c==4 and l:continue
                target=[(c-4+2*v[i])*h[i]for i in range(3)]
                if any([sum(x[i]for x in xs)for i in range(3)]==target for xs in product(others,repeat=l)):
                    states.add((c,sum(v),l,6-c-sum(v)-l))
assert states=={(2,3,0,1),(3,1,1,1),(3,0,3,0),(4,0,0,2)}
# At m=4, each H sees 12 standard contacts and has 11 edges.
assert 19-4-4==11
assert all(a+2*d+b==8 and a>=2 for a,b,c,d in product(range(9),repeat=4)
           if a+b+c+d==8 and 2*a+3*(b+c)+4*d==22 and 3*a+b==12)
# No zero site sees any standard in this case.
Z=[]
for v in product(range(3),repeat=4):
    profiles=[sorted(v[t]for t in chart) for chart in charts]
    if all(u in ([0,0,0],[0,0,2],[1,1,1])for u in profiles):Z.append(v)
assert Counter(map(sum,Z))=={0:1,2:4,4:1}
assert not any(2*b+4*c==32 and b<=4 and c<=4 for b in range(12) for c in range(12))
# At most eight dimensions, components A1 and A2 only.
assert max(3*a+b for a in range(5) for b in range(9) if 2*a+b<=8)==12
assert max(3*a+b for a in range(5) for b in range(9) if 2*a+b<=7)==10
print('PASS: D3/A3, 4 charts, 4 half-site states, 6 zero-site profiles, m=4,6,8,12 excluded; caps 12 / 10.')
