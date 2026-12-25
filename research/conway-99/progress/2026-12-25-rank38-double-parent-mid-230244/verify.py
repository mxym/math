from itertools import combinations,product
def bounds(n,E):
 a=[set()for _ in range(n)]
 for i,j in E:a[i].add(j);a[j].add(i)
 return a,all(len(a[i]&a[j]) <= 2-(j in a[i]) for i,j in combinations(range(n),2))
for n in range(1,6):
 e=list(combinations(range(n),2))
 for m in range(1<<len(e)):
  a,ok=bounds(n,[q for i,q in enumerate(e)if m>>i&1])
  assert not(ok and min(map(len,a))>=3)
# Positive P3 on sites 4,5,6 where 4,6 are the leaves; square is 0..3.
cyc=[(0,1),(1,2),(2,3),(3,0)]
checked=0
for e1,e2 in product(cyc,repeat=2):
 if set(e1)&set(e2):continue
 for mask in range(1,16): # any attempt to supply the required third neighbor to vertex 5
  E=cyc+[(4,5),(5,6)]+[(4,i)for i in e1]+[(6,i)for i in e2]+[(5,i)for i in range(4)if mask>>i&1]
  assert not bounds(7,E)[1]
  checked+=1
assert checked==60
for F in (70,56):
 options=[(a,F-a)for a in range(28,F//2+1,14)if (F-a)%14==0 and F-a>=28]
 assert options==([(28,42)]if F==70 else [(28,28)])
 assert F-14>28
assert (30-22)//2==4 and (44-22)//2==11 and 4//2==11//4==2
assert 43*44//2==946
Q={(0,-1),(1,0),(1,-1)};U={(b,a)for a,b in Q};assert Q.isdisjoint(U)
print('PASS: all labeled hosts up to five; 60 square-crossing attempts; real splitting tariffs 3/2 and native 028/042 angle inventories')
