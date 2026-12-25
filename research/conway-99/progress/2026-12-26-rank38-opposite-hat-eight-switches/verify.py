"""Exact native/physical neighbor sieve; no dependencies, all finite-field scalars mod 7."""
from itertools import product
from functools import cache
from math import comb
def T(n,k):
 if not k: return 0 if n==0 else 10**30
 q,r=divmod(n,k);return k*comb(q,2)+q*r
def full(n):return 2*comb(n,2)+2*T(4*n,8)+T(3*n,22)+T(3*n,49)
def small(k):
 n=9;budget=11;h=n-k;inv=pow(k+1,-1,7);total=0
 for eta in product((1,3),repeat=5-k): # both square classes for each diagonal; no isometry dedup needed
  def ip(A,B):
   a,z=A;b,w=B
   return (2*(sum(v*t for v,t in zip(a,b))-inv*sum(a)*sum(b))+sum(l*x*y for l,x,y in zip(eta,z,w)))%7
  A=[]
  for es in product(range(5),repeat=k):
   cost=sum(es)
   if not(1<=cost<=budget-h+1):continue
   for z in product(range(7),repeat=5-k):
    v=(tuple(4+e for e in es),z)
    if ip(v,v)==1:A.append((cost,v))
  A.sort(); nodes=0
  @cache
  def ep(i,j):return (ip(A[i][1],A[j][1])-4)%7
  def dfs(ch,left,lo):
   nonlocal nodes
   nodes+=1
   if len(ch)==h: raise AssertionError(('survivor',k,eta,ch))
   for j in range(lo,len(A)):
    cost=A[j][0]
    if cost*(h-len(ch))>left:break
    x=[ep(i,j)for i in ch]
    if any(e>4 for e in x):continue
    cost+=sum(x)
    if cost<=left:dfs(ch+(j,),left-cost,j)
  dfs((),budget,0);total+=nodes
  print(f'{k}-frame, residual {eta}: labels={len(A)}, nodes={nodes}, leaves=0')
 return total
def main():
 assert (full(9),6*comb(9,2)-full(9))==(205,11)
 assert full(5)>5*comb(5,2) and full(3)>4*comb(3,2)
 assert T(9,2)==16
 v=[]
 for es in product(range(5),repeat=5):
  u=[4+x for x in es]
  n2=(2*(sum(x*x for x in u)-pow(6,-1,7)*sum(u)**2))%7
  if n2==1:v.append(sum(es))
 assert min(e for e in v if e>0)==4
 assert (-(6*4))%7==4 and 3*4>11 and 4*4>11
 s=sum(small(k)for k in (3,4))
 print(f'PASS fixed pools, high/easy extremes and all {s} low-frame integer nodes; nine leaves zero.')
if __name__=='__main__':main()
