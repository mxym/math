from itertools import combinations_with_replacement,product
from math import comb
for a,b in [(4,3),(-3,-4)]:
    e2=50+23+22-2*a-2*6+2*b
    assert e2==81
    for j in combinations_with_replacement((2,3,4),3):
        assert e2+54+2*sum(j)-2*3*21<=33<35
slots=[k for k in range(16) if k.bit_count() in (2,3)]
ok=0
for f in combinations_with_replacement(slots,4):
    d=[sum(k>>i&1 for k in f) for i in range(4)]
    if max(d)>2:continue
    assert d==[2]*4 and all(k.bit_count()==2 for k in f)
    ok+=1
assert ok
assert -4*6+3*22-2*22==-2
assert 44+2*((-2)-4*(-1))==48>46
def beta(m,k):
    a,r=divmod(m,k)
    return (k-r)*comb(a,2)+r*comb(a+1,2)
for m in range(19):
    assert min(8*beta(m,9),16*max(0,m-10))>=9*(m-10)
assert beta(18,9)==9 and 18//9==2
assert 9*(2364-2310)==486 and (486+7)//8==61 and (61+9)//10==7
print('PASS two third-pin norms, 10 product triples,',ok,'balanced slot multisets, mass 48>46, global 8E>=486+18(n0+n3)')

