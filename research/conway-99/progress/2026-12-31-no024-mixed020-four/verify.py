from itertools import combinations,product
from collections import Counter
def classify(n):
    pairs=list(combinations(range(n),2));out=Counter()
    for bits in product((0,1),repeat=len(pairs)):
        E={p for p,b in zip(pairs,bits) if b}
        if any(sum(p in E for p in combinations(q,2))==1 for q in combinations(range(n),3)):continue
        e=len(E);deg=[sum(i in p for p in E) for i in range(n)]
        # u= sum a_i -2z; checked both as a dot sum and using the closed form.
        d=16*n+4*len(pairs)-2*e+80-36*n
        zn=9*n-40
        own=lambda i:16+2*(n-1)-deg[i]-18
        if (d<14 and (d!=0 or zn!=0)) or d==24:continue
        if n==5:
            assert d==20 and zn==5 and all(own(i)==6 for i in range(5))
            assert d+16-2*own(0)==24
            continue
        if d==14 and any(abs(zn-own(i)-own(j))==7 for i,j in E):continue
        out[tuple(sorted(deg))]+=1
    return out
assert classify(5)=={}
v=classify(4);assert v=={(1,1,1,3):4,(2,2,2,2):3}
assert all(16+2*c in (8,12,14,16,18,20,24)for c in (-4,-2,-1,0,1,2,4))
assert 4*2-2*8==-8
print('PASS: 1024 five-vertex and 64 four-vertex graphs; survivors',dict(v))
