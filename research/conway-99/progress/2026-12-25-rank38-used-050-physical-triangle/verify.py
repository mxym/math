"""Exhaust the finite norm-one, positive-product cliques and local sign tables."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
from math import comb
def clique(d):
 def ip(a,b):return (sum(i*j for i,j in zip(a,b))+2*a[-1]*b[-1])%7
 def allowed(x):return x in (6,3)
 V=[v for v in product(range(7),repeat=d)if ip(v,v)==1]
 Q=[v for v in V if allowed(v[0])]
 Q.sort(key=lambda x:-sum(allowed(ip(x,y))for y in V if allowed(y[0])))
 nbr=[sum(1<<j for j,y in enumerate(Q)if allowed(ip(x,y)))for x in Q]
 best=0;nodes=0
 def search(P,depth):
  nonlocal nodes,best
  nodes+=1;best=max(best,depth);order=[];n=0;p=P
  while p:
   a=p;n+=1
   while a:
    b=a&-a;j=b.bit_length()-1;a^=b;p^=b;order.append((j,n));a&=~nbr[j]
  for i,n in reversed(order):
   if depth+n<=best:return
   search(P&nbr[i],depth+1);P^=1<<i
 search((1<<len(Q))-1,0)
 return len(V),len(Q),best+1,nodes
def hd(a,b):return sum(x!=y for x,y in zip(a,b))
def shortok(x,y): # one endpoint pair x,y, same pair of signs agreeing at each of their two vertices
 return not any(len([j for j in range(6)if x[2+j]==y[2+j]==s])>=2 for s in(1,-1))
def allowed(x,y):
 if not shortok(x,y):return False
 # 13 positive-product pairs give small half-differences with independent shores
 for i,j in [(0,1)]+[(a,b)for a in(0,1)for b in range(2,8)]:
  if x[i]==y[i]==-x[j]==-y[j]:return False
 return True
def ok_groups(ns,sg):
 for t in product(*(range(-n,n+1)for n in ns)):
  k=sum(map(abs,t));v=56*k-6*sum(x*x for x in t)+20*sum((sg if(i,j)==(1,2)else 1)*t[i]*t[j]for i,j in combinations(range(len(t)),2))
  if k%2 and v<50 or not k%2 and v and v<80:return False
 return True
if __name__=='__main__':
 for d,N,m,k in [(4,350,91,6),(5,2352,651,8)]:
  a,b,c,n=clique(d);assert (a,b,c)==(N,m,k);print('field',d,a,b,c,'exact search nodes',n)
 K=[v for v in product((-1,1),repeat=8)if sum(v[:2])==sum(v[2:])]
 assert len(K)==70 and min(hd(x,y)for x in K for y in K if allowed(x,y))==6
 three=list(product((-1,1),repeat=3))
 def slots(v):return {(i,j,v[i])for i,j in combinations(range(3),2)if v[i]==v[j]}
 for A in combinations(three,6):
  if len(set().union(*(slots(x)for x in A)))<sum(len(slots(x))for x in A):continue
  assert all(len(slots(x))==1 for x in A)
  assert all(any((i,j,-s) in set().union(*(slots(x)for x in A))for i,j,s in slots(y))for y in three)
 assert 8*4>22+2*comb(8,2)-8*comb(4,2) and 7*4>22
 L={}
 for k in(1,2,3):
  for sg in((1,-1)if k==3 else (1,)):
   ns=[a for a in combinations_with_replacement(range(1,9),k)if ok_groups(a,sg)]
   L[k,sg]={a for a in ns if sum(a)>=7}
 assert L=={(1,1):{(7,)},(2,1):{(1,6)},(3,1):{(1,1,5),(1,1,6),(2,2,3)},(3,-1):set()}
 print('PASS: all-support triangle, signed edge inventory, and equilateral eight excluded.')
