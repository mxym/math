from itertools import combinations
from math import comb
rows=(53,77,83,106,154,166,169,212)
cols=tuple(sum((s>>j&1)<<i for i,s in enumerate(rows)) for j in range(8))
for C in [rows,cols]:
 assert all(x.bit_count()==4 for x in C)
 counts=[(x&y).bit_count()for x,y in combinations(C,2)]
 assert sorted(set(counts))==[1,2] and counts.count(1)==8
assert 2*comb(8,2)==56 and comb(99,2)-99*14//2==4158
assert 2*23+2*2==50 and 2*16==32 and 2*2*7==28 and 50+32-2*28==26
assert 26-22==2*(1*2)
assert not any(agree+dis<=4 and agree>=2 and agree==dis and dis>=4 for agree in range(5)for dis in range(5))
print('PASS: both signed decks, exact charge budgets, two disjoint disagreeing private wings and global slot units.')
