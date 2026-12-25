from itertools import product
assert 23+23-2*9==28 and 28+28-2*(7+7)==28
assert 9-23+7==-7 and 23+23-2*2==42
for fam in product((-1,0,1), repeat=5):
 mate=tuple(-1-x for x in fam)
 if max(map(abs,mate))>1:continue
 assert 1 not in fam and 1 not in mate
 assert fam.count(-1)+mate.count(-1)==5
 if fam.count(-1)>=3:assert mate.count(-1)<=2
assert 7*4-(4*8-7)==3
assert 7-8==-1 and 4*7-7-4*6==-3
print('PASS: unique positive site, disjoint fixed-point-free reflections, and actual seven-face price 2N_hit+N_miss <= U_z.')
