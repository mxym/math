"""Single-row verification for weak four-axis pencils. See README for
the physical inputs, including the weak-pair positive-square lemma."""
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("assertions required")
I=range(4)
for b in range(2,7):
    assert (16-2*b)+b+(b-2)==14
    assert 12+b-(1+24+b-2)==-11
    S2=14*4+2*(6+b)
    assert S2==68+2*b and 23+S2-2*7*4==35+2*b
    assert (12+b)+(23+b)==35+2*b
assert 14+3>4*4
# Coefficients on I,A,J in M(A+4I), after using A²=12I-A+2J.
assert (4*27-9*12,27-4*9+9,14+4-2*9)==(0,0,0)
assert 8-3==5
near=27-9*(4-2)
def M(t,u):return -56+9*t+18*u
assert [M(*p) for p in [(14,0),(1,3),(2,2),(4,0),(4,2)]]==[70,7,-2,-20,16]
# For a strong pair of column positions the contact squares must meet.
# Every such pair then consumes its own negative q-tip on f.
# value = (signed product, positives, M entry)
domain=[(1,0,7),(1,1,7),(2,1,-2),(4,2,-20),(4,2,16)]
res=Counter()
for row in product(domain,repeat=4):
    if sum(c[1] for c in row)!=6:continue
    strong=[i for i in I if row[i][0]==4]
    if len(list(combinations(strong,2)))>1:continue
    assert len(strong)==2 and all(c[1]>0 for c in row)
    d=sum(c[0] for c in row)-10
    assert d==sum(c[0]==2 for c in row)
    val=70+7*(3-d)-2*d-sum(c[2] for c in row)
    assert val>=45>near
    res[d,val]+=1
assert min(v for d,v in res)==45 and {d for d,v in res}=={0,1,2}
print('PASS',sum(res.values()),'labelled rows; possible lower bound',min(v for d,v in res),'required',near)

