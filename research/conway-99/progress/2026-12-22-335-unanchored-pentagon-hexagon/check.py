from itertools import permutations,combinations
from collections import Counter
def test(l,edge):
 z=list(range(1,5)); pairs=list(combinations(z,2)); forbidden={edge} if edge else set(); names=list(range(5,5+l));n=5+l
 hist=Counter()
 for R in permutations([u for u in pairs if u not in forbidden],l):
  A=[[0]*n for _ in range(n)]
  def E(i,j):A[i][j]=A[j][i]=1
  for j in z:E(0,j)
  if edge:E(*edge)
  for i,u in enumerate(R):
   E(names[i],names[(i+1)%l])
   for j in u:E(names[i],j)
  U=[0]+[1]*(n-1);h=[1]+[0]*4+[-1]*l;v=None
  if l==6:v=names[0]
  if l==5 and edge:v=names[R.index(tuple(sorted(set(z)-set(edge))))]
  if v is not None:U[v]+=1
  c=2 if l==6 else 1;a=3+sum(U)
  norm=35+2*sum(w*(7*b+6)for w,b in zip(U,h))+sum(w*y*(23 if i==j else 2-7*A[i][j]) for i,w in enumerate(U)for j,y in enumerate(U))-22*a*c+99*c*c
  ch=a-9*c;vals=[b+3*w-sum(x*e for x,e in zip(U,row))+c for b,w,row in zip(h,U,A)]
  lower=sum(x*x for x in vals)+abs(-11*ch-sum(vals));hist[ch,norm,lower]+=1
 assert len(hist)==1 and next(iter(hist))[1]<next(iter(hist))[2]
 return dict(hist)
if __name__=='__main__':
 print(test(5,None),test(5,(1,2)),test(6,None))
