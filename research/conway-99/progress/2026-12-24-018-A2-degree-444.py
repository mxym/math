from itertools import combinations
from math import comb
for e in [9,10]:
    D=108-6*e
    small=(e+2)//3
    assert 3*D-54>99-D/3+(9-2*small)**2
for n,cap in [(6,8),(4,2),(2,0),(0,0)]:
    edges=list(combinations(range(n),2));tri=list(combinations(range(n),3));mx=0
    for bits in range(1<<len(edges)):
        mask=[0]*n
        for j,(a,b) in enumerate(edges):
            if bits>>j&1:mask[a]|=1<<b;mask[b]|=1<<a
        count=sum(bool(mask[x]>>y&1 and mask[y]>>z&1 and mask[z]>>x&1 and not(mask[x]&mask[y]&mask[z])) for x,y,z in tri)
        mx=max(mx,count)
    assert mx==cap
    print(n,mx)
assert 3*18+6*7+116-2*7*12==44 and 55*8==440
print('PASS no-leaf and actual 444 inverse constants')
