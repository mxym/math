"""Finite shell-count arithmetic. No external packages."""
from fractions import Fraction as F
from itertools import product
items=[('A',r,r-int((r+1)%7==0),r*(r+1),r+1) for r in range(1,23)]+[('D',r,r,2*r*(r-1),4) for r in range(4,12)]
items.sort(key=lambda x:F(x[3],x[2]),reverse=True)
out=[]
def search(start,R,C,N,det,sing,P):
 if N>750 and ((sing and C<=36) or (not sing and (C<38 or det in (1,2,4)))):out.append(tuple(sorted(P)))
 for i in range(start,len(items)):
  ty,r,c,n,delta=items[i]
  if N+F((38-C)*n,c)<=750:break
  if R+r>54 or C+c>38:continue
  search(i,R+r,C+c,N+n,det*delta%7,sing or c<r,P+[(ty,r)])
search(0,0,0,0,1,False,[])
want=[(('A',17),('A',21)),(('A',22),('D',5),('D',11)),(('A',19),('A',19)),(('A',1),('A',22),('D',4),('D',11))]
assert set(out)==set(want) and len(out)==4
def types(P):
 ranges=[[F(i*(n+1-i),n+1)for i in range((n+1)//2+1)]if t=='A'else [F(0),F(1),F(n,4)]for t,n in P]
 ans=[]
 for c in product(*[range(len(a))for a in ranges]):
  vals=tuple(a[i]for a,i in zip(ranges,c));s=sum(vals)
  assert s.denominator%7
  if 0<s<=F(42,11) and s.numerator%7==0:ans.append((c,vals))
 return ans
for P in want:
 Q=types(P);print(P,'allowed sites:',[c for c,v in Q])
 if ('D',11)in P:assert all(v[P.index(('D',11))]==0 for c,v in Q);continue
 if P[0]==P[1]:assert all(sum(v)==F(7,2) for c,v in Q) and F(7,2)*99!=7*38;continue
 assert len(Q)==3
 for x in range(100):
  for y in range(100-x):
   counts=(x,y,99-x-y)
   assert any(sum(v[j]*s for (c,v),s in zip(Q,counts))!=7*P[j][1]for j in range(2))
print('All components with more than 750 oriented roots fail. Count is a bound, not existence.')
