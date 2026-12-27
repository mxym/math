from itertools import combinations,product
I=range(7); lines=[{(k+j)%7 for j in (0,1,3)} for k in I]
D=[[int(j not in lines[i]) for j in I] for i in I]
assert all(sum(r)==4 for r in D)
assert all(sum(D[i][j]*D[h][j] for j in I)==2 for i,h in combinations(I,2))
rows={}
for X in combinations(I,2):
 for Y in combinations(I,2):
  e=sum(D[i][j] for i in X for j in Y); assert e>=1
  if e==2:assert not(any(all(D[i][j] for i in X) for j in Y) and any(all(D[i][j] for j in Y) for i in X))
  rows[e]=rows.get(e,0)+1
assert sum(rows.values())==441
for t in (2,3):
 good=[]
 for c in range(16):
  wminus=c+18-6*t;gp=7-t-c
  if min(wminus,gp)>=0 and 2*wminus<=3*gp:good.append(c)
 assert good==([0] if t==2 else [0,1,2])
for a,b,k,e in product(range(6),range(6),range(6),range(1,5)):
 low=1+2*e+a+b
 if low<=8-e-k:
  assert e in (1,2)
  if e==2:assert low>=5 and a+b+k<=1
print('PASS: 441 Fano rectangles',rows,'and both blind inventories')