"""Rootless 99-graph, balanced +-3-field of norm 14; enumerate the seven two-on-each-side footprints."""
from itertools import permutations,combinations
from collections import Counter
def cap(i,j,E):
 return 2-int(bool(E[i]>>j&1))-(E[i]&E[j]).bit_count()
def graph(n,edges):
 E=[0]*n
 for i,j in edges:E[i]|=1<<j;E[j]|=1<<i
 return E
I=[(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(5,6),(1,5),(3,5),(2,6),(4,6)]
S=graph(14,I+[(a+7,b+7)for a,b in I]+[(0,7)])
H=[(i,j)for i,j in combinations(range(7),2)if cap(i,j,S)]
assert len(H)==7 and all(cap(i,j,S)==1 and not i==0 for i,j in H);HI={e:k for k,e in enumerate(H)}
aut=set()
for p in permutations(range(1,7)):
 a=(0,)+p
 if all((S[i]>>j&1)==(S[a[i]]>>a[j]&1) for i,j in combinations(range(7),2)):aut.add(tuple(HI[tuple(sorted((a[i],a[j])))]for i,j in H))
def orbit(P):
 Pi=[P.index(i)for i in range(7)]
 return {tuple(a[x[b[j]]]for j in range(7))for x in (P,Pi)for a in aut for b in aut}
def core(P,eg=()):
 edge=I+[(i+7,j+7)for i,j in I]+[(0,7)]+[(14+k,v)for k,s in enumerate(P)for v in H[k]+tuple(7+j for j in H[s])]+[(14+i,14+j)for i,j in eg]
 Q=graph(21,edge);return Q
def classify():
 seen=set();result={};counts=Counter()
 for p in permutations(range(7)):
  if p in seen:continue
  ob=orbit(p);seen|=ob;assert p==min(ob);c=core(p)
  ct=Counter( (i, j) for i in range(7)for j in range(7,14)for k in range(cap(i,j,c)))
  good=min(cap(i,j,c)for i,j in combinations(range(21),2))>=0
  if good:assert sum(ct.values())==61
  counts[good]+=1
  if good:result[p]=len(ob)
 assert len(seen)==5040;print('aut',len(aut),'canonical',sum(counts.values()),'good canonical',len(result),'labelled',sum(result.values()))
 return result
if __name__=='__main__':classify()
