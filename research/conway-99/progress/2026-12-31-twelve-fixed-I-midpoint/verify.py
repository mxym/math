from itertools import combinations,product,combinations_with_replacement
from math import comb
f=lambda x:x*(x+1)//2
for d in range(15):
 offs=[d-4-2*w for w in [-1,0,1]]
 for x,y in product(offs,repeat=2):
  assert f(x)+f(y)==(x-y)**2//4+2*f((x+y)//2)
 assert min(f((x+y)//2) for x,y in product(offs,repeat=2))==(int(d==0)+(comb(d-5,2)if d>=7 else 0))
 assert f(d-1)==comb(d,2)
def permitted(a,b,c):
 z=(a+b-c)//2
 return not ((a==b==14 and z>4) or (a==b==16 and z>4) or ({a,b}=={14,16}and z==6)or(a==b==18 and z in(9,11)))
tri=[r for r in combinations_with_replacement([14,16,18],3)if all(permitted(r[i],r[(i+1)%3],r[(i+2)%3])for i in range(3))]
assert tri==[(16,18,18)]
for n,expected in enumerate([0,0,0,3,3,0]):
 if n<3:continue
 edges=list(combinations(range(n),2));count=0
 for C in product((16,18),repeat=len(edges)):
  col=dict(zip(edges,C))
  count+=all(sum(col[e]==16 for e in combinations(v,2))==1 for v in combinations(range(n),3))
 assert count==expected
for t in range(2,7):
 limit=[k for k in range(16)if 0<=t*t-3*t+6-3*k<=6]
 assert min(limit)=={2:0,3:0,4:2,5:4,6:6}[t]
for s,b in zip(range(7,11),[15,11,9,9]):
 for e in range(2*s+1):
  assert 99+(4*s-2*e+2*s*s-3*14*s)//2==b-e
print('PASS all station degrees 0..14, one triangle pattern, 3 colorings on four labels and 0 on five; blind 15/11/9/9')
