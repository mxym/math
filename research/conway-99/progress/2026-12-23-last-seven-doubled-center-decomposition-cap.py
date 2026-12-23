from itertools import product,combinations
from collections import Counter
D=(1,1,1,3)
def dot(x,y):return sum(a*b*d for a,b,d in zip(x,y,D))%7
V=[x for x in product(range(7),repeat=4) if dot(x,x)==6 and x<tuple(-a%7 for a in x)]
n=len(V);U=(1<<n)-1
M=[sum(1<<j for j,w in enumerate(V)if i!=j and dot(v,w)not in(1,6))for i,v in enumerate(V)]
C=Counter();best=0;ex={};N19={}
def extra(S):
 C['base']+=1
 hit=Counter();B=[]
 for k in range(n):
  if S>>k&1:continue
  mask=S&~M[k]
  if mask.bit_count()>1:continue
  B.append((k,mask))
 cnt=0
 for (i,a),(j,b)in combinations(B,2):
  if a&b:continue
  neg=1-(M[i]>>j&1)
  if neg and (a or b):continue
  score=a.bit_count()+b.bit_count()+neg
  if score<=2:hit[score]+=1
 if hit:C.update({('s',k):v for k,v in hit.items()})
 C['min-holes',min(hit,default=3)]+=1
def rec(P,S,k):
 if k==20:extra(S);return
 col=0;order=[];cc=[];rem=P
 while rem:
  col+=1;av=rem
  while av:
   b=av&-av;i=b.bit_length()-1;order.append(i);cc.append(col);rem^=b;av&=~(b|M[i])
 for i,c in zip(order[::-1],cc[::-1]):
  if k+c<20:return
  rec(P&M[i],S|1<<i,k+1);P^=1<<i
assert n==175
rec(M[0],1,1)
assert C==Counter({'base':420,('min-holes',3):420}), C
print('PASS: 175 rays; all 420 normalized independent twenties have no admissible two-point extension.')
