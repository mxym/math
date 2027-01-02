"""Rebuild the 26 named sites from a Fano and ordinary 016 with mixed P4."""
from itertools import combinations,permutations,product
from collections import Counter,defaultdict
def bits(n):return [i for i in range(n.bit_length()) if n>>i&1]
def bit(xs):return sum(1<<i for i in xs)
bc=int.bit_count
def graph(r):
 n=len(r);return [(q<<n) for q in r]+[bit(i for i,q in enumerate(r)if q>>j&1)for j in range(n)]
def autos(g):
 n=len(g)//2;res=[]
 lookup={q:i for i,q in enumerate(g[n:])}
 for p in permutations(range(n)):
  cols=[bit(p[i]for i in bits(q))for q in g[n:]]
  if all(q in lookup for q in cols):res.append(p+tuple(n+lookup[q]for q in cols))
 return res
def paths(g,defic):
 n=len(g)//2;res=[]
 for a,b in permutations(range(n),2):
  if defic and bc(g[a]&g[b])!=1:continue
  for c,d in permutations(range(n,2*n),2):
   if defic and bc(g[c]&g[d])!=1:continue
   # +a has only -d; +b has -c and -d
   if not(g[a]>>c&1) and g[a]>>d&1 and g[b]>>c&1 and g[b]>>d&1:res.append((a,b,c,d))
 au=autos(g);return res,sorted({min(tuple(p[i]for i in q)for p in au)for q in res})
def augment(adj,i,j):
 adj[i]|=1<<j;adj[j]|=1<<i
def rows(degs,cols):
 n=len(degs);return [a for a in set(permutations(sum(([i]*d for i,d in enumerate(degs)),[]))) if len(a)==len(cols)]
def cross(F,D,A,B,e):
 # common labelled 0,1 (pos low/high),2,3 (neg low/high)
 Frest=[a for a in range(14)if a not in A];Drest=[a for a in range(16)if a not in B]
 fm={s:i for i,s in enumerate(A+tuple(Frest))};dm={s:i for i,s in enumerate(B)};dm.update((s,i+14)for i,s in enumerate(Drest))
 G=[0]*26
 for g,mp in ((F,fm),(D,dm)):
  for i,x in enumerate(g):
   for j in bits(x):augment(G,mp[i],mp[j])
 fs=([fm[i]for i in Frest if i<7],[fm[i]for i in Frest if i>=7])
 ds=([dm[i]for i in Drest if i<8],[dm[i]for i in Drest if i>=8])
 cs=(3,12)
 lone=[next(y for y in ds[s] if not G[y]&cs[1-s]) for s in range(2)]
 for xp in product(*[[None]if not e else fs[s] for s in range(2)]):
  adj=G[:]
  if e:
   for s in range(2):augment(adj,lone[1-s],xp[s])
  opts=[]
  for s in range(2):
   deg=[bc(adj[x]&(cs[1-s]|bit(ds[1-s])))for x in fs[s]]
   cols=[y for y in ds[s] if e or y!=lone[s]]
   assert len(cols)==sum(deg)
   # multiset words of length <=6
   opts.append([list(zip((fs[s][i]for i in a),cols))for a in rows(deg,cols)])
  for a,b in product(*opts):
   h=adj[:]
   for i,j in a+b:augment(h,i,j)
   if all(bc(h[i]&h[j])<=2-((h[i]>>j)&1)for i in range(26)for j in range(i)):yield h
def inputs():
 F=graph([bit((i+j)%7 for j in (0,1,2,4))for i in range(7)])
 D=graph([43,86,89,101,149,172,178,202]);aa,A=paths(F,False);bb,B=paths(D,True)
 assert len(A)==1 and len(B)==2
 return F,D,A[0],B
if __name__=='__main__':
 F,D,A,B=inputs();print(A,B,flush=True)
 for b in B:
  for e in range(2):
   n=sum(1 for x in cross(F,D,A,b,e));print(b,e,n,flush=True)

