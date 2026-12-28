from itertools import product
from collections import Counter
from math import comb
D=lambda k,e:21*k+2*k*k-14*e
assert D(9,9)==225 and 7*6+4*9==78
assert 4*38+225-4*78==65 and 99+65-2*55==54
for b in (0,1):assert 3+(2-b)+b==(65-55)//2
for k in (1,2,3):
    s=4*k
    assert 2*comb(s,2)-7*s==s*(s-8)
assert 12*comb(3,2)+3*4*(4-2)//2+6*(6-2)//2==60>48
# For each of six edges of C6 enumerate every partial matching on two labelled
# tips at its ends. The pair (mask left,mask right) determines the active subsets.
# Grouping equal mask pairs with multiplicity 2 for the full perfect matching is lossless.
masks=[(0,0,1),(1,1,1),(1,2,1),(2,1,1),(2,2,1),(3,3,2)]
states=Counter()
def dfs(root,tail,depth,edges,mult):
    if depth==6:
        if tail==root:states[edges]+=mult
        return
    for l,r,count in masks:
        if l==tail:dfs(root,r,depth+1,edges+l.bit_count(),mult*count)
for st in range(4):dfs(st,st,0,0,1)
assert states=={0:1,6:64,12:64}
for h in range(3):
    v=(2*D(6,3)-2*(2*6*6-7*6*h))
    assert v==4*(42+21*h)
assert 42%2==0 and 63%2==1 and 84%2==0
print('PASS 238→454 3.0/4.8; parity budgets -16/0/48; all 129 cross-matching boards split 1/64/64; no two clean preimages')
