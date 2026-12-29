"""Independent maximum clique, via integer dot products and coloring; no stored graphs."""
from itertools import product
def dot(x,y):return (sum(a*b for a,b in zip(x,y))+2*x[-1]*y[-1])%7
def dis(x,y):return (dot(x,x)+dot(y,y)-2*dot(x,y))%7
def omega(pts,edge):
 adj=[sum(1<<j for j in range(len(pts)) if i!=j and edge(x,pts[j])) for i,x in enumerate(pts)]
 best=[];nodes=0
 def dfs(S,chosen):
  nonlocal best,nodes
  nodes+=1
  order=[];bound=[];left=S;q=0
  while left:
   q+=1;s=left
   while s:
    a=s&-s;s^=a;left^=a;i=a.bit_length()-1;s&=~adj[i];order.append(i);bound.append(q)
  for i,c in zip(reversed(order),reversed(bound)):
   if len(chosen)+c<=len(best):return
   if len(chosen)+1>len(best):best=chosen+[i]
   t=S&adj[i]
   if t:dfs(t,chosen+[i])
   S^=1<<i
 dfs((1<<len(pts))-1,[])
 assert all(edge(pts[i],pts[j]) for i in best for j in best if i!=j)
 return len(best),nodes
space=list(product(range(7),repeat=4));D=lambda x:dot(x,x)
for third in (3,4):
 u=next(x for x in space if D(x)==third)
 pts=[x for x in space if D(x) in (3,4) and dis(x,u) in (3,4)]
 n,v=omega(pts,lambda x,y:(-4*dis(x,y))%7 in (2,5))
 assert (len(pts),n)==(210,5);print('three Fano anchors:',third,len(pts),n,v)
for t,limit in [(4,5),(5,7)]:
 pts=[x for x in space if (D(x)+t*t)%7==1]
 n,v=omega(pts,lambda x,y:(t*t+dot(x,y))%7 in (t,-t%7))
 assert (len(pts),n)==(350,limit);print('one 026 split anchor:',t,len(pts),n,v)
print('PASS: dot and independent-color branch bounds give 8, 6 and 8.')
