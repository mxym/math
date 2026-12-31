from itertools import combinations as cb,product,permutations
from collections import Counter
edges=list(cb(range(8),2)); paircols=[()]+edges
def pattern(bits):
 G=[[0]*8 for _ in range(8)]
 for (i,j),b in zip([(i,j)for i in range(8)for j in range(i)],bits):G[i][j]=G[j][i]=1-2*int(b)
 return G
def configs(G):
 def patterns(k):
  for I in cb(range(8),k):
   s={i:(1 if i==I[0]else G[i][I[0]])for i in I}
   if all(G[i][j]==s[i]*s[j]for i,j in cb(I,2)):yield s
 # orbit under all signed permutations preserving G
 act=[]
 for p in permutations(range(8)):
  a=[1]+[G[p[0]][p[i]]*G[0][i]for i in range(1,8)]
  if all(G[i][j]==a[i]*a[j]*G[p[i]][p[j]]for i,j in edges):
   for global_ in(-1,1):act.append((p,[v*global_ for v in a]))
 def ims(r):return min(tuple(sorted(tuple(sorted((p[i],a[i]*v)for i,v in row.items()))for row in r)) for p,a in act)
 ns={};seen=set()
 for s in patterns(4):
  k=ims((s,));ns[k]=ns.get(k,0)+1
 for a,b in cb(patterns(3),2):
  if set(a)&set(b):continue
  for z in(-1,1):
   k=ims((a,{i:z*s for i,s in b.items()}));ns[k]=ns.get(k,0)+1
 return ns
def fields(G,key):
 rr=[dict(i)for i in key];pairs=[]
 for i,j in edges:
  for s in (-1,1):
   t={i:s,j:s*G[i][j]}
   if not any(all(r.get(k,0)==x for k,x in t.items())for r in rr):pairs.append(t)
 outs=rr+pairs if len(rr)==1 else pairs
 O=(rr if len(rr)==2 else [])+[{i:s} for r in rr for i,s in r.items() for _ in range(len(r)-2)]
 assert len(O)==8
 names=O+outs; name=[tuple(r.get(i,0)for i in range(8))for r in names]+[(0,)*8]
 return name
