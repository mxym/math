from affine import *
from collections import Counter
from itertools import combinations,permutations
def neg(z,y):return tuple((-a-b)%3 for a,b in zip(z,y))
def bare(l,m,k):
 ss=[0,l,m];F=[[ID]*3 for _ in range(3)];F[1][2]=k;F[2][1]=inv[k]
 return ss,F
def normal3(rep):
 ss,F=bare(*rep);best=None
 for b in range(3):
  for h in sel[O[ss[b]]]:
   g=[comp[h][F[i][b]]for i in range(3)]
   states=[tuple(dirf[k][t]for t in O[s])for k,s in zip(g,ss)]
   for p in permutations(set(range(3))-{b}):
    i,j=p
    if states[i]not in O or states[j]not in O:continue
    a,d=O.index(states[i]),O.index(states[j])
    if a>d:continue
    t=(a,d,comp[g[j]][comp[F[i][j]][inv[g[i]]]])
    if best is None or t<best:best=t
 return best
def geo(data,only=False):
 ss,F=bare(*data);A=[set()for _ in range(27)];labels=[]
 for i,p in product(range(3),V):
  A[9*i+p]={9*i+q for q in V if q!=p and direct(p,q)in O[ss[i]]}|{9*j+M[F[i][j]][p]for j in range(3)if j!=i}
  labels.append(tuple(row(M[F[i][j]][p],O[ss[j]][0])for j in range(3)))
 R={(9*i+a,9*j+b):2-int(9*j+b in A[9*i+a])-len(A[9*i+a]&A[9*j+b])for i,j in combinations(range(3),2)for a,b in product(V,repeat=2)}
 if min(R.values())<0 or any(neg(labels[a],labels[b])!=labels[c]for (a,b),v in R.items()if b in A[a]for c in A[a]&A[b]):return
 if only:return True
 tup=[];labs=[]
 for u in product(*[range(i*9,i*9+9)for i in range(3)]):
  if not all(R[a,b]>0 for a,b in combinations(u,2)):continue
  P=set(u);s=tuple(labels[v][j]for j,v in enumerate(u))
  if any(len(nei&P)>2-int(k in P)for k,nei in enumerate(A)):continue
  if any(neg(labels[a],labels[b])!=s for a,b in combinations(u,2)if b in A[a]):continue
  tup.append(u);labs.append(s)
 return A,labels,R,tup,labs
def reps():
 c={}
 for l in range(1,9):
  for m in range(l,9):
   for k in range(432):
    si=O[l];sj=O[m]
    if dirf[k][si[0]]==sj[0] or dirf[k][si[0]]==sj[1] and dirf[k][si[1]]==sj[0]:continue
    v=(l,m,k)
    if geo(v,True):c.setdefault(normal3(v),v)
 return c
def matrix(rep,s):
 A,labels,R,tup,labs=geo(rep);rows=[];cs=[{}for _ in tup]
 def row(k):rows.append(k);return len(rows)-1
 P={k:row(v)for k,v in R.items()}
 for i,u in enumerate(tup):cs[i].update({P[k]:1 for k in combinations(u,2)})
 if s:
  for v in range(27):
   nc=Counter(labels[x]for x in A[v]);inds=[i for i,u in enumerate(tup)if v in u]
   rev=lambda t:neg(t,labels[v])
   for t in sorted({min(t,rev(t))for t in set(nc)|{labs[i]for i in inds}if t!=rev(t)}):
    w=rev(t);k=row(nc[w]-nc[t])
    for i in inds:
     d=(labs[i]==t)-(labs[i]==w)
     if d:cs[i][k]=d
 if s>=2:
  for i in range(len(tup)):
   k=row(1);cs[i][k]=1;cs.append({k:1})
 return rows,cs,tup
