from itertools import product
from math import comb
# All possible values of two parents, their mates, and differences outside a 2K2 key.
rows=[]
for u,v,ustar,vstar in product((0,-1),repeat=4):
 if u+ustar!=v+vstar:continue
 h=-u-ustar
 assert all(d in (0,-1,1) for d in (u-v,u-vstar))
 if u!=v or u!=vstar:assert h==1
 if h!=1:assert len({u,v,ustar,vstar})==1
 rows.append((u,v,ustar,vstar))
assert len(rows)==6
S2=4*23+2*(2*(-5)+4*2);dot=4*(7+2*2)
assert (S2,dot,S2+30-2*dot)==(88,44,30)
for uv in range(-30,31):
 r,s=60-2*uv,60-2*(dot-uv)
 assert r+s==32
 if min(r,s)>=14:assert sorted((r,s)) in ([14,18],[16,16])
assert {min(k,32-k)for k in range(14,19,2)}=={14,16}
assert all(comb(4+d,2)==6+4*d+comb(d,2)for d in range(8))
assert [e for e in range(22) if 42+8*e<=42-e]==[0]
assert not any(sum(a)==7 for a in product(range(2),repeat=4))
assert [a for a in product(range(3),repeat=4)if sum(a)==8]==[(2,2,2,2)]
print('PASS: two complementary parents; 6 outside rows; cost 14/16 excludes every second pair at all ranks.')
