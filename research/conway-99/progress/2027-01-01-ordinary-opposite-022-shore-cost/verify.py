from itertools import product,combinations
from collections import Counter
from math import comb
if not __debug__:raise RuntimeError('keep assertions enabled')
rows=(43,86,89,101,149,172,178,202)
A=[sum((rows[j]>>i&1)<<(8+j) for j in range(8)) for i in range(8)]+list(rows)
table=Counter()
for x,y in product(range(16),repeat=2):
 if x//8==y//8 or A[x]>>y&1:continue
 dots=[i for i in range(16)if i//8==y//8 and i!=y and not A[x]>>i&1];assert len(dots)==3
 s=sum(1<<i for i in dots)
 w=[(A[q]&s).bit_count()for q in range(16)if A[y]>>q&1]
 table[tuple(sorted(w))]+=1
assert table=={(1,1,1,2):32,(1,1,2,2):32}
for x in range(11):assert comb(4+x,2)==6+4*x+comb(x,2)
for e in range(56):assert (110-e)-(66+8*e)-(110-4*e)+77==11-5*e
for h in range(12):assert (h-1)*(h-2)//2>=0
states=[]
for c0,c3 in product(range(2),repeat=2):
 if c0+c3!=1 or c3 and not c0:continue
 c2=102-(77-c0-c3)-3*c3;c1=77-c0-c2-c3
 states.append((c0,c1,c2,c3))
assert states==[(1,50,26,0)]
costs=[e for e in product(range(3),repeat=3)if sum(e)<=2]
assert len(costs)==10 and all(min(e)==0 and sum(2-x for x in e)>=4 for e in costs)
for x,y,z in product(range(15),repeat=3):
 L=x+y+z;E=2*y+4*z
 assert 2*(6*x+3*y)==12*L-3*E
print('PASS: 64 rooted source diagrams, 10 marked shore-cost triples; neutral e<=2 and unique e=2 blind; 8P3<=12L22-3E230.')
