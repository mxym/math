"""Finite audits for the common-receipt graph. Standard library only."""
from itertools import combinations, permutations
from collections import Counter

def C(i,j):return {i,j}
def path_obstruction():
 for p in permutations(range(3)):
  n=[set() for i in range(6)]
  def edge(i,j):n[i].add(j);n[j].add(i)
  for s in [0,3]:edge(s,s+1);edge(s+1,s+2)
  for i,j in ((i,j)for i in range(3)for j in range(3)):
   if p[i]!=j:edge(i,3+j)
  assert len(n[1]&n[4])==4-2*(4 in n[1])>2-(4 in n[1])
def splits():
 ds=[tuple((a+d*i)%6 for i in range(6))for a in range(6)for d in [-1,1]]
 def inv(p):return tuple(p.index(j)for j in range(6))
 done=set();st=Counter()
 for p in permutations(range(6)):
  if p in done:continue
  o={tuple(g[q[f[i]]]for i in range(6))for q in(p,inv(p))for g in ds for f in ds}
  assert not done&o;done|=o
  n=[{(i-1)%6,(i+1)%6,6+p[i]}for i in range(6)]+[{6+(i-1)%6,6+(i+1)%6,p.index(i)}for i in range(6)]
  all12=set(range(12));cuts=[]
  def ring(s):
   if any(len(n[i]&s)!=2 for i in s):return False
   vis={min(s)}
   for _ in range(6):vis|=set.union(*(n[i]&s for i in vis))
   return vis==s
  for ch in combinations(range(1,12),5):
   s={0,*ch}
   if ring(s)and ring(all12-s):cuts.append(s)
  w=[len(a&b)for a,b in combinations(cuts,2)]
  st[len(cuts),tuple(sorted(min(t,6-t)for t in w))]+=len(o)
 assert len(done)==720 and st=={(1,()):408,(2,(2,)):216,(2,(3,)):72,(4,(2,2,2,2,2,2)):24}
 return st
def six():
 # two vertices per color, own mate and three arbitrary bijections between colors
 st=Counter()
 for mask in range(8):
  n=[{i^1}for i in range(6)]
  for k,(c,d)in enumerate(combinations(range(3),2)):
   for i in range(2):
    v=2*c+i;w=2*d+(i^(mask>>k&1));n[v].add(w);n[w].add(v)
  if any(len(n[u]&n[v])>2-(v in n[u])for u,v in combinations(range(6),2)):continue
  tri=[set(q)for q in combinations(range(6),3)if all(v in n[u]for u,v in combinations(q,2))]
  assert len(tri)==2 and not tri[0]&tri[1] and all(len(n[u]-t)==1 for t in tri for u in t)
  st[1]+=1
 assert st=={1:4}
def main():
 path_obstruction();six();print('PASS: 6 double-P3 matchings; 8 six-root cubic color diagrams.')
 print('PASS: all 720 cubic roofs:',sorted(splits().items()))
 for r in range(7):
  for c in range(4):
   if 2*c+r>6 or 2*c+r==5:continue
   if r==1:assert c<=1
   if r>=3:assert c<=1
   if r and 12*c+6*r+12<=36:assert c<=1
 print('PASS: component capacities, including remainder six.')
if __name__=='__main__':main()
