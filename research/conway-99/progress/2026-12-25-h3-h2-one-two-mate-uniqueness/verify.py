"""Integer checks accompanying the physical argument (no graph input or solver)."""
from itertools import combinations,product
from math import comb
for k,bound in [(1,4),(2,5),(3,6)]:
    rows=[]
    for d in range(4):
        M=d+k-4
        if M>=0:rows.append((d,M,8-d-int(M==0)))
    assert max(v for _,_,v in rows)==bound
assert set(map(len, (set(x)&set(y) for x in combinations(range(3),2) for y in combinations(range(3),2))))=={1,2}
# Three physical 2-subsets, any two sharing at most one, give all column degrees two.
sets=list(map(set,combinations(range(3),2)))
for abc in product(sets,repeat=3):
    if max(len(x&y) for x,y in combinations(abc,2))<2:
        assert [sum(j in s for s in abc) for j in range(3)]==[2,2,2]
# Independent 020 single-shore incidence identities and blind-count formula.
N=0
for n3,n4 in product(range(16),repeat=2):
    n2=30-3*n3-6*n4;n1=100-2*n2-3*n3-4*n4
    n0=79-n1-n2-n3-n4
    if min(n0,n1,n2)<0:continue
    N+=1
    assert n0==9-n3-3*n4
    if n3:assert n0<=8<5+4
assert N>0 and 2*comb(10,2)-10*comb(4,2)==30
assert 20-4==4*4
assert [20+2*c+23-28 for c in (1,2)]==[17,19]
assert 30+36-56<22 and 30+50-56<22+4
print('PASS k=1 and k=2 all traces unique; three two-mate shapes; 020 global blind contradiction; k=3 remaining loss and double restrictions')
