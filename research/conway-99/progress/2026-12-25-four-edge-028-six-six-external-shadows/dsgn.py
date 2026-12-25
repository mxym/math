from itertools import combinations,permutations
from collections import Counter
T=list(combinations(range(6),3));idx={t:i for i,t in enumerate(T)}
P=[tuple(idx[tuple(sorted(p[j]for j in t))] for t in T)for p in permutations(range(6))]
def designs():
 out=[];seen=set();raw=0
 for L in combinations(range(20),8):
  if not all(sum(i in T[j] for j in L)==4 for i in range(6)):continue
  if any(sum(i in T[j] and k in T[j]for j in L)>2 for i,k in combinations(range(6),2)):continue
  raw+=1
  if L not in seen:
   out.append(L);seen.update(tuple(sorted(p[i]for i in L)) for p in P)
 return out,raw
def match(sites):
 if not sites:yield();return
 i,*rr=sites
 for j in rr:
  for rest in match([a for a in rr if a!=j]):yield((i,j),)+rest
def orbit(desc):
 L=tuple(sorted(desc));T0=[T[j]for j in L];G=[tuple(L.index(p[i]) for i in L) for p in P if tuple(sorted(p[i]for i in L))==L]
 M=[a for a in match(list(range(8)))if all(len(set(T0[i])&set(T0[j]))<=1 for i,j in a)]
 out=[];seen=set()
 for a in M:
  if a in seen:continue
  out.append(a);seen.update(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in a))for p in G)
 return len(G),len(M),out
if __name__=='__main__':
 out,raw=designs();print(raw,len(out))
 for L in out:print(L,orbit(L)[:2],len(orbit(L)[2]))
