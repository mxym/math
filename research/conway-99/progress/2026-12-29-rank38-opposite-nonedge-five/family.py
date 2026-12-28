from itertools import combinations,permutations
from functools import lru_cache
from collections import Counter
def msk(C):return sum(1<<i for i in C)
def family(n):
 V=list(range(n));pairs=list(map(msk,combinations(V,2)));M=[*map(msk,combinations(V,3)),*pairs];E=[msk(i for i,b in enumerate(pairs)if (z&b)==b)for z in M];live=[]
 def go(i,occ,G):
  if i==len(M):
   d=[sum(1 for a in G if a>>j&1)for j in V]
   if max(d or [0])>4:return
   T=tuple(sorted(G+sum(([1<<j]*(4-dd)for j,dd in enumerate(d)),[])));v=len(T)
   if v>12 or 6*n>22+4*n-v:return
   live.append(tuple(sorted([0]*(12-v)+list(T))));return
  go(i+1,occ,G)
  if not (occ&E[i]):go(i+1,occ|E[i],G+[M[i]])
 go(0,0,[])
 S=set(live);orb={}
 perms=[[msk(p[i]for i in V if z>>i&1)for z in range(1<<n)]for p in permutations(V)]
 for z in sorted(S):
  if z in orb:continue
  for pi in perms:orb[tuple(sorted(pi[a]for a in z))]=z
 assert set(orb)==S;return sorted(set(orb.values()))
if __name__=='__main__':
 for n in (4,5):
  F=family(n);print(n,len(F),Counter((len([x for x in z if x]),sum(x.bit_count()==3 for x in z))for z in F));
  if n==5:
   for i,z in enumerate(F):print(i,*z)
