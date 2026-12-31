from itertools import combinations,product
from collections import Counter
import math
pc=int.bit_count
def mask(S):return sum(1<<i for i in S)
def make(share):
 # shared: (a,b) number common labels in two colors
 a,b=share
 LA=list(range(4));RA=list(range(4,8));LB=LA[:a]+list(range(8,12-a));RB=RA[:b]+list(range(12-a,16-a-b))
 na=16-a-b; labels=list(range(na)); L=set(LA+LB); allset=mask(labels); star=tuple((mask(l),mask(r)) for l,r in [(LA,RA),(LB,RB)]);ss=star[0][0]|star[0][1];common=ss&(star[1][0]|star[1][1]); 
 def q(l,r):
  Q={0:17,mask(l):3,mask(r):3}
  for i,j in combinations(l+r,2): Q[(1<<i)|(1<<j)]=5 if (i in l)==(j in l) else 1
  return Q
 Qs=q(LA,RA),q(LB,RB); keys=[i|j for i,j in product(*Qs) if not((i^j)&common)]
 return labels,L,star,Qs,keys

def build(share, usepsd=True):
 labels,L,star,Qs,keys=make(share)
 def cij(i,j):return 22 if i==j else 8 if (i in L)==(j in L) else 1
 U=[[cij(i,j) for j in labels] for i in labels];H=[[(9*u-44)//7 for u in r]for r in U];n=len(labels)
 # multiplication by inverse H computed via two piecewise color sums. 18I+4(sig within)-5(diff)
 def resid(m):
  cnt=(len(L),n-len(L));ys=[9*((m>>i)&1)-2 for i in labels];sy=[sum(ys[i] for i in labels if (i in L)==(k==0)) for k in range(2)]
  # coeff sum c = inv [[18+4p,-5p],[-5q,18+4q]] sy
  p,q=cnt;den=(18+4*p)*(18+4*q)-25*p*q
  t=((18+4*q)*sy[0]+5*p*sy[1],5*q*sy[0]+(18+4*p)*sy[1])
  en=sum(y*y for y in ys)*den-sum(sy[i]*(4*t[i]-5*t[i^1]) for i in range(2))
  return en,18*den
 keys=[m for m in keys if (lambda z: z[0]<=28*z[1])(resid(m)) or not usepsd]
 N=len(keys);rows=[];rhs=[]
 def add(row,b):rows.append(list(row));rhs.append(b)
 def eq(row,b):rr=list(row);add(rr,b);add([-u for u in rr],-b)
 def F(t):return [int(m&t==t) for m in keys]
 def inter(t):return sum(1<<i for i in t)
 for (l,r),Q in zip(star,Qs):
  for x,num in Q.items():eq((int(m&(l|r)==x) for m in keys),num)
 for i,j in combinations(labels,2):
  I=(1<<i)|(1<<j)
  if not any(I&~(l|r)==0 for l,r in star):eq(F(I),U[i][j])
 for i,j,k in combinations(labels,3):
  if U[i][j]==U[i][k]==U[j][k]==8:
   f=F(mask([i,j,k]));add(f,4);add([-u for u in f],-3)
 for l,r in star:
  ns=mask(labels)^(l|r)
  wrong=[0]*N
  for i in labels:
   if not ns>>i&1:continue
   same=(l if i in L else r);opp=(r if i in L else l)
   eq((int(m&same==same and m>>i&1)for m in keys),1)
   oppf=[int(m&opp==opp and m>>i&1)for m in keys]
   add(oppf,1);wrong=[u+v for u,v in zip(wrong,oppf)]
  add(wrong,2)
 return keys,rows,rhs,H,U,star,Qs
