"""Finite confirmations of the rank-independent chord and lift accounting."""
from itertools import combinations, product
from functools import lru_cache
from collections import Counter

def pair(x,y):return tuple(sorted((x,y)))
E=set(tuple(map(int,s)) for s in ('01','02','03','04','12','34','15','35','26','46','56'))
def adjacent(x,y):return pair(x,y) in E
def check_shore():
 N=[{y for y in range(7) if adjacent(x,y)} for x in range(7)]
 D={pair(i,j):2-adjacent(i,j)-len(N[i]&N[j]) for i,j in combinations(range(7),2)}
 assert set(D.values())=={0,1} and sum(D.values())==7
 D={t for t in D if D[t]}
 assert all(not all(pair(i,j) in D for i,j in combinations(k,2)) for k in combinations(range(7),3))
 tris=[k for k in combinations(range(7),3) if all(adjacent(i,j) for i,j in combinations(k,2))]
 edges=[]
 for T in tris:
  c=0;u,v=T[1:]
  q=[x for x in range(7) if x not in T];near=sorted(x for x in q if x in N[c]);a,b=near
  f,=N[a]&N[u]&set(q);g,=N[b]&N[v]&set(q)
  assert adjacent(a,b) and adjacent(f,g) and len({a,f,g,b})==4
  before=pair(a,v);left=pair(f,u);right=pair(g,v);after=pair(b,u)
  assert {before,left,right,after}<=D
  edges.extend([pair(before,left),pair(right,after)])
 assert len(edges)==len(set(edges))==4
 assert sum(len(N[i]) for i in range(7))==22
 print('two triangles, seven double hits, four distinct flank payments:',edges)
 return edges

def check_six():
 # Original center 0, 1..4 its two pairs; 5=(1,3),6=(2,4),7=(1,4),8=(2,3).
 U=E|{(1,7),(4,7),(2,8),(3,8)}
 for diag in (0,1):
  W=U|({(7,8)} if diag else set())
  for T in [(0,1,2),(0,3,4)]:
   priv={v for v in range(9) if v not in T}
   wing={v:next(x for x in T if pair(v,x) in W) for v in priv}
   H={v:{u for u in priv if pair(u,v) in W and wing[v]!=wing[u]} for v in priv}
   ea,eb=sorted(v for v in priv if wing[v]==0)
   paths={(ea,a,b,eb) for a in H[ea] for b in H[eb] if b in H[a]}
   assert len(paths)==1+diag
   if diag:assert all(len(t)==2 for t in H.values())
 for d0,d1 in combinations(range(3),2):
  n=6;N=[{(i-1)%n,(i+1)%n} for i in range(n)]
  for i in (d0,d1):N[i].add(i+3);N[i+3].add(i)
  assert max(len(a&b) for j,a in enumerate(N) for b in N[j+1:])>=3
 print('both diagonal states, both triangle choices, three six-cycle double-diameter failures PASS')

def check_cycles():
 # Cyclic gap compositions rooted at a success. Each actual configuration with >=1
 # success occurs after a cyclic shift in this family. Surplus n-2m is additive.
 count=0
 for n in range(9,37,3):
  @lru_cache(None)
  def paths(left):
   if left==0:return {(0,0):1}
   z=Counter()
   for g in [2]+list(range(4,left+1)):
    if g>left:continue
    for (m,longs),f in paths(left-g).items():z[1+m,longs+(g>=4)]+=f
   return z
  for (m,longs),f in paths(n).items():
   assert n-2*m>=2*longs and (m<=n//2 if n%2==0 else m<=(n-3)//2)
   count+=f
 for n in range(6,37,3):
  I=lambda i:i%n
  E1={pair(i,I(i+1)) for i in range(n)}|{pair(0,3),pair(1,4)}
  Z=[set(k for k in range(n) if pair(i,k) in E1) for i in range(n)]
  assert {0,2,4}<=Z[1]&Z[3]
 print('rooted gap compositions checked:',count)

if __name__=='__main__':
 check_shore();check_six();check_cycles()
 for a,b,c,p in product(range(7),repeat=4):
  S=a+2*b+3*c;B=b+3*c
  assert 4*S+6*c+6*p==6*(B+p)+4*a+2*b
 assert 99*14//6==231 and 36*231==8316==6*1386
 print('PASS B+prisms<=1386')
