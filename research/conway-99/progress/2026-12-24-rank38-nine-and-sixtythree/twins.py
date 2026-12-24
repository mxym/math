def grank(B,p=7):
 A=[r[:]for r in B];n=len(A);d=1;ra=0
 for j in range(n):
  k=next((k for k in range(ra,n)if A[k][j]%p),None)
  if k is None:continue
  if k!=ra:A[k],A[ra]=A[ra],A[k];d=-d
  z=A[ra][j]%p;d=d*z%p
  for k in range(ra+1,n):
   t=A[k][j]*pow(z,-1,p)%p
   A[k]=[(a-t*b)%p for a,b in zip(A[k],A[ra])]
  ra+=1
 return ra,d if ra==n else 0

import itertools as I,json,sys
from collections import Counter
C=I.combinations
def masks(cols):
 return [sum(1<<i for i,z in enumerate(cols)if t in z)for t in range(10)]
def test(S):
 M=[[0 if i==j else 1<<(S[i]&S[j]).bit_count()for j in range(10)]for i in range(10)]
 r,_=grank(M)
 if r>6:return (r,None)
 if r!=6:return r,True
 d=next(x for q in C(range(10),6) if (x:=grank([[M[i][j]for i in q]for j in q])[1]))
 return r,d in (1,2,4)
h=Counter();surv=[]
# Special row 4=z at twin block 0. Rows 0,1 and 2,3 are the two double terminal pairs.
for A in C(range(1,5),2):
 for B in C(range(1,5),2):
  special=(*A,*B,0)
  for E in C(tuple(C(range(5),2)),5):
   cols=[[j for j in range(5) if special[j]==i]+[5+k for k,e in enumerate(E)if i in e]for i in range(5)]
   if not all(len(c)==3 for c in cols):continue
   c=[w for w in cols for _ in range(2)]+[[0,1,4],[2,3,4],[0,1],[2,3]]
   S=masks(c);assert all(s.bit_count()==4 for s in S)
   if any((a&b).bit_count()>2 for a,b in C(S,2)):continue
   key=test(S);h[key]+=1
   if key[1]:surv.append([c,S])
assert h=={(8,None):204,(7,None):24}
print('COUNTS',h,'SURV',len(surv),file=sys.stderr)
for row in surv:print(json.dumps(row,separators=(',',':')))
