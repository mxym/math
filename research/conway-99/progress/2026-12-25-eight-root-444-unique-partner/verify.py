from itertools import combinations,product
idx=list(combinations(range(4),2))
match=[(0,5),(1,4),(2,3)]
assert all(set(idx[a]+idx[b])==set(range(4))for a,b in match)
seen=set();both=0
for B in product(range(3),repeat=6):
 wb=[m for m in match if not (B[m[0]]or B[m[1]])]
 for A in product(range(3),repeat=6):
  a,b=sum(A),sum(B)
  if b-a!=6:continue
  choices=[(i,j)for i,j in wb if not(A[i]or A[j])]
  assert len(choices)<=1
  if choices:
   both+=1;i,j=choices[0]
   aa=sum(2-B[k]for k in range(6)if k not in (i,j));bb=sum(2-A[k]for k in range(6)if k not in (i,j))
   assert 0<=a<=2 and 6<=b<=8 and aa==2-a and bb-aa==6
   seen.add((a,aa))
assert seen=={(0,2),(1,1),(2,0)}
print('PASS: all 3^12 same-sign occupancy choices, 3 index matchings,',both,'passing formal one-partner patterns; costs 0/2,1/1,2/0')
