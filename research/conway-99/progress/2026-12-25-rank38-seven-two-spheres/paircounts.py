"""The published 022 rectangle inequality, evaluated with the two distinct physical inventories."""
from math import comb
def solve(S,n,U,B):
 w=[0];p=[0]
 for m in range(1,n+1):
  Q=comb(m,2);h=(11*m+Q)//7;H=(3*m//2 if S else 0)
  def ok(k):
   a,b=divmod(k,U)
   return U*a*(a-1)+2*a*b<=20*min(Q-k,k+H+h,(Q+h)//2)
  w.append(max(k for k in range(Q+1)if ok(k)))
  p.append(max(w[k]+p[m-k]for k in range(1,m+1)))
 E=max(p);t=4*E//3;counts=[]
 for k in (5,6,7,8):
  v=[0]
  for j in range(1,t+1):v.append(max([v[-1]]+[v[j-comb(s,3)]+10*s for s in range(k,9)if comb(s,3)<=j]))
  counts.append((v[-1],max(0,B-v[-1])))
 print('S=',S,'E <=',E,'triples <=',t, 'high-support maximum incidence, minimum outside, s>=5/6/7/8:',counts)
 return E,t,counts
if __name__=='__main__':
 assert solve(0,337,466,96326)==(16118,21490,[(107450,0),(64440,31886),(42980,53346),(30640,65686)])
 assert solve(1,227,452,96968)==(11526,15368,[(76800,20168),(46080,50888),(30730,66238),(21920,75048)])
