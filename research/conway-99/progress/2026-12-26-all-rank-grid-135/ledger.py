from affine import *
from collections import Counter,defaultdict
from itertools import combinations
pairs=list(combinations(range(4),2))
def neg(z,y):return tuple((-a-b)%3 for a,b in zip(z,y))
def geometry(data):
 l,m,n,x,y,z=data;ss=[0,l,m,n];F=[[ID]*4 for _ in range(4)]
 for i,j,k in [(1,2,x),(1,3,y),(2,3,z)]:F[i][j]=k;F[j][i]=inv[k]
 A=[set()for _ in range(36)];labels=[]
 for i,p in product(range(4),V):
  v=9*i+p;A[v].update(9*i+q for q in V if q!=p and direct(p,q)in O[ss[i]])
  A[v].update(9*j+M[F[i][j]][p]for j in range(4)if j!=i)
  labels.append(tuple(row(M[F[i][j]][p],O[ss[j]][0])for j in range(4)))
 R={(9*i+a,9*j+b):2-int(9*j+b in A[9*i+a])-len(A[9*i+a]&A[9*j+b])for i,j in pairs for a,b in product(V,repeat=2)}
 tup=[];labs=[]
 for u in product(*[range(i*9,i*9+9)for i in range(4)]):
  if not all(R[a,b]>0 for a,b in combinations(u,2)):continue
  P=set(u);s=tuple(labels[v][j]for j,v in enumerate(u))
  if any(len(nei&P)>2-int(k in P)for k,nei in enumerate(A)):continue
  if any(neg(labels[a],labels[b])!=s for a,b in combinations(u,2)if b in A[a]):continue
  tup.append(u);labs.append(s)
 return A,labels,R,tup,labs
def matrix(data,stage=2):
 A,labels,R,tup,labs=geometry(data);rows=[];cols=[{}for i in tup]
 def put(rhs,k=None):
  rows.append(rhs);return len(rows)-1
 P={k:put(v)for k,v in R.items()}
 for i,u in enumerate(tup):cols[i].update({P[k]:1 for k in combinations(u,2)})
 if stage>0:
  for v in range(36):
   cs=Counter(labels[y]for y in A[v])
   rev=lambda x:neg(labels[v],x)
   path=[j for j,u in enumerate(tup)if v in u]
   types={min(s,rev(s))for s in set(cs)|{labs[j]for j in path}if s!=rev(s)}
   for z in sorted(types):
    w=rev(z);rid=put(cs[w]-cs[z]);ks=0
    for j in path:
     m=(labs[j]==z)-(labs[j]==w)
     if m:cols[j][rid]=m
 if stage>1:
  triples={}
  for j,u in enumerate(tup):
   for p in combinations(u,3):
    if p not in triples:triples[p]=put(1)
    cols[j][triples[p]]=1
  for r in triples.values():cols.append({r:1})
 return rows,cols,tup
