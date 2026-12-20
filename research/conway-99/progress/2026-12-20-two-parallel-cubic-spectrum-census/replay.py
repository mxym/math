from itertools import product,permutations
from collections import Counter
from functools import lru_cache
from math import gcd
def parts(n,m=1):
 if not n:yield ();return
 for k in range(m,n+1):
  for q in parts(n-k,k):yield (k,)+q
def mats(V):
 if not V:yield ();return
 x,*W=V
 for j,y in enumerate(W):
  for t in mats(W[:j]+W[j+1:]):yield ((x,y),)+t
def matchsig(m):return tuple(sorted(tuple(sorted(e)) for e in m))
def transform(m,p):return matchsig([(p[x],p[y]) for x,y in m])
def graphcases():
 m0=tuple((2*i,2*i+1) for i in range(5))
 group=[tuple(2*p[i]+(h^f[i]) for i,h in product(range(5),range(2))) for p in permutations(range(5)) for f in product(range(2),repeat=5)]
 allmat=list(mats(list(range(10))))
 for part in parts(5):
  m1=[];k0=0
  for k in part:
   m1.extend([(2*(k0+i)+1,2*(k0+(i+1)%k)) for i in range(k)]);k0+=k
  m1=matchsig(m1);gg=[p for p in group if transform(m1,p)==m1];v=set(allmat)
  while v:
   m=min(v);v-=set(transform(m,p) for p in gg)
   yield(m0,m1,m)
def rr(v):
 B={}
 for x in v:
  a=x[:]
  for p,r in sorted(B.items()):
   if a[p]:
    a=[r[p]*v-a[p]*w for v,w in zip(a,r)];g=gcd(*a);a=[v//g for v in a] if g>1 else a
  p=next((p for p,x in enumerate(a) if x),None)
  if p is not None:B[p]=a
 return len(B)
def getG(m):
 g=[[0]*10 for j in range(10)]
 for mm in m:
  for x,y in mm:g[x][y]+=1;g[y][x]+=1
 return g
def comps(g):
 V=set(range(10));out=[]
 while V:
  x=V.pop();st=[x];z=[x]
  while st:
   u=st.pop()
   for v in list(V):
    if g[u][v]:V.remove(v);st.append(v);z.append(v)
  out.append(tuple(sorted(z)))
 return sorted(out,key=lambda x:len(x))
def ccount():
 C=Counter();H=Counter();seen={}
 for m in graphcases():
  G=getG(m);c=comps(G);L=[[u+int(i==j) for j,u in enumerate(r)] for i,r in enumerate(G)]
  h=10-rr(L);C[h]+=1
  if h>=5:H[(tuple(map(len,c)),h)]+=1;seen[tuple(map(len,c)),h]=m
 print('colored forms',sum(C.values()),'minus one',C,'surv',H,flush=True)
 for k,m in seen.items():print(k,m)

def charpoly(g):
 n=len(g);a=[[int(i==j) for i in range(n)] for j in range(n)];c=[1];p=[]
 for k in range(1,n+1):
  a=[[sum(a[i][h]*g[h][j] for h in range(n)) for j in range(n)] for i in range(n)]
  p.append(sum(a[i][i] for i in range(n)))
  v=-sum(c[i]*p[k-i-1] for i in range(k));assert v%k==0;c.append(v//k)
 return tuple(c)
def refined():
 C=Counter();S={};geo=Counter()
 for m in graphcases():
  g=getG(m)
  if any(2 in row for row in g):continue
  if any(sum(g[i][j] for i in range(10) for j in range(i) if ((v>>i)^(v>>j))&1)==2 for v in range(1,1<<9)):continue
  dip=sum(row.count(3) for row in g)//2
  if dip==5:continue
  C[dip]+=1;chi=charpoly(g);S.setdefault(dip,set()).add(chi)
  geo[tuple(map(len,comps(g)))]+=1
 print('colored',C,'spectra',{k:len(v) for k,v in S.items()},'geom',geo,'total chi',len(set.union(*S.values())))
 return S
if __name__=='__main__': refined()
