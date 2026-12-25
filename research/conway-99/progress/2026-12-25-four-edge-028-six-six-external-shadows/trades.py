import dsgn
from itertools import combinations, permutations
from collections import Counter
def pre(L):
 edge=[]
 for i,j in combinations(range(6),2):
  edge.extend([(i,j)]*(2-sum({i,j}<=set(dsgn.T[e])for e in L)))
 edge=tuple(edge);Gs=[]
 for p in permutations(range(6)):
  box={tuple(sorted(p[x]for x in dsgn.T[k]))for k in L}
  if box!={dsgn.T[k]for k in L}:continue
  Gs.append({e:tuple(sorted((p[e[0]],p[e[1]])))for e in set(edge)})
 return edge,Gs
def templates(X,Y):
 e,A=pre(X);f,B=pre(Y)
 allset={tuple(sorted(zip(e,s)))for s in permutations(f)};orbit=[]
 while allset:
  z=min(allset)
  cand={tuple(sorted((g[p],h[q])for p,q in z))for g in A for h in B}
  oot=allset.intersection(cand)
  assert oot==cand
  allset-=cand;orbit.append(z)
 return orbit
if __name__=='__main__':
 L=dsgn.designs()[0];print([pre(l)[0]for l in L]);print([[len(templates(x,y))for y in L]for x in L])
