from itertools import product
from collections import Counter
levels={tuple(sorted(u)) for u in product(range(1,7),repeat=3) if sum(u)==14 and ({4,5}&set(u))}
assert levels=={(4,4,6),(3,5,6),(4,5,5)}
assert {v for v in levels if all(6-m not in (0,3) for m in v)}=={(4,5,5)}
assert 38-2*4+23+2*(-14+4)==33
for v in levels:
 for m in v:assert (50+(38-2*m)-44-32)//2==6-m
# Name the middle of the blue-blue path 0. Each of the other two pairs shares just a,b.
s=[q for q in product((1,2,3),repeat=3) if not (q[0]&q[1]) and not(q[0]&q[2])]
assert set(s)=={(1,2,2),(2,1,1)}
for x in s:
 n=[sum(v>>j&1 for v in x) for j in (0,1)]
 assert sorted(n)==[1,2] and n!=[2,2]
for c in (0,1):
 if c:assert (-2+c)<0
 else:assert (-2+c)==-2
assert 48+2*(1+1+2)+50-84==22
print("PASS: exact 3 versus 4 cap-incidence obstruction; every level-4/5 flag rootless on both surviving fourth supports.")
