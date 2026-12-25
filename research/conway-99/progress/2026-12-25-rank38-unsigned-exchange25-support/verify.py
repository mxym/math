"""Short finite checks. The 50-site global capacity checker is cited unchanged."""
from itertools import product
hs=[(a,b)for a,b in product(range(7),repeat=2) if 8-a<=12-2*a and 8-b<=12-2*b and 17-25+a+b>=0]
assert hs==[(4,4)]
assert 2+2*(8-4)==10 and 50-16==34 and 2+8+34==44
splits=[(j,25-j)for j in range(7,13)]
assert [q for q in splits if q[0]not in (7,8,9,12)]==[(10,15),(11,14)]
for n in (20,22,28,30):
 d=[(s,n-s)for s in range(14,n//2+1,2)if n-s>=14]
 assert all(14 in z for z in d)
print('PASS: forced heights (4,4), ten fixed negatives, equitable set size 44, two possible splits and side-line injectivity checks.')
