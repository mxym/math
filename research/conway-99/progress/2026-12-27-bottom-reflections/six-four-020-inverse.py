from itertools import combinations,product, permutations
from math import comb
def stock(mand):
 c=[[2-sum(i in a and j in b for a,b in mand) for j in range(3)] for i in range(3)]
 r=[2-sum(i in a for a,b in mand) for i in range(3)]
 s=[2-sum(j in b for a,b in mand) for j in range(3)]
 ans=0
 for rows in product(*[[q for q in product(*(range(w+1) for w in cap)) if sum(q)==deg] for cap,deg in zip(c,r)]):
  if any(sum(row[j] for row in rows)!=s[j] for j in range(3)):continue
  g=1
  for i,j in product(range(3),repeat=2):g*=comb(c[i][j],rows[i][j])
  ans+=g
 return ans
print('merged',stock([((0,1),(0,1))]))
for a,b in product((0,2),repeat=2):
 print(a,b,stock([((0,1),(b,)),((a,),(0,1))]))
assert stock([((0,1),(0,1))])==50
assert [stock([((0,1),(b,)),((a,),(0,1))]) for a,b in product((0,2),repeat=2)]==[10,20,20,24]
ans=max(50*n0+8*n1 for n0 in range(31) for n1 in range(101) if 3*n0+2*n1<=200)
assert ans==1940
print('PASS worst whole-axis upper',ans)
