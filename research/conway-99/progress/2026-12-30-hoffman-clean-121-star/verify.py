from itertools import combinations
from math import comb
P=range(7)
# The Fano complement row-intersection calculation needs no unique labelling.
blocks=list(map(set,combinations(P,4)))
assert all(len((set(P)-a)&(set(P)-b))==1 for a,b in combinations(blocks,2)if len(a&b)==2)
assert 7*comb(4,2)==2*comb(7,2)
assert 2*(49-7*4)==42
assert [(a,b)for a in range(1,8)for b in range(1,8)if (a-b)%7==0 and not(a>=2 and b>=2)]==[(1,1)]
for f in range(2):
 g=1076-44*f
 n=next(k for k in range(78)if 18*k+13*(77-k)>=g)
 assert n==(15,7)[f]
targets=[(h,l)for h in range(5)for l in range(11)if 2*h+l>=14]
assert targets==[(2,10)]+[(3,l)for l in range(8,11)]+[(4,l)for l in range(6,11)]
print('21 opposite nonedges / 42 possible centers / <=2 crossing-crossing. Clean weights >=1076 or 1032: >=15 or 7 centers. PASS')
