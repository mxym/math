import itertools as I
from collections import Counter
def canon(g):
 n=len(g);col=[a.bit_count()for a in g]
 while 1:
  sh=[(col[i],tuple(sorted(col[j]for j in range(n)if g[i]>>j&1))) for i in range(n)]
  key={s:i for i,s in enumerate(sorted(set(sh)))};new=[key[s]for s in sh]
  if new==col:break
  col=new
 groups=[[i for i in range(n)if col[i]==c]for c in sorted(set(col))]
 # within a WL-cell all twins need no reorder
 opts=[]
 for G in groups:
  if all((g[i]|(1<<i))==(g[G[0]]|(1<<G[0]))for i in G) or all(g[i]==g[G[0]] for i in G):opts.append([G])
  else:opts.append(I.permutations(G))
 return min(tuple(sum((1<<l)for l,j in enumerate(order)if g[i]>>j&1)for i in order)for q in I.product(*opts)for order in [sum((list(s)for s in q),[])])
def nextgs(gs):
 ns=set()
 for g in gs:
  n=len(g)
  for m in range(1<<n):
   if any(g[i]&m for i in range(n)if m>>i&1):continue
   h=tuple(a+((m>>i&1)<<n) for i,a in enumerate(g))+(m,)
   ns.add(canon(h))
 return ns
def makeG(n):
 G={()}
 for i in range(1,n+1):G=nextgs(G)
 return G
def sheets(g):
 n=len(g); allm=(1<<n)-1; unknown=tuple(allm&~(g[j]|(1<<j))for j in range(n))
 def walk(used,ms,blocks):
  eg=sum(m.bit_count()for m in ms)//2
  if any(used[i]+(ms[i].bit_count()+1)//2>3 for i in range(n)):return
  if not eg:
   plus=[i for i,x in enumerate(used) for _ in range(3-x)]
   tot=len(blocks)+len(plus)
   if tot<=12:yield tuple(sorted(blocks+[1<<i for i in plus]+[0]*(12-tot)))
   return
  i=next(i for i,v in enumerate(ms)if v);j=(ms[i]&-ms[i]).bit_length()-1
  ks=[-1]
  for k in ks:
   blk=[i,j]+([k]if k>=0 else []); uu=used[:]; rr=ms.copy();b=sum(1<<v for v in blk)
   for v in blk:uu[v]+=1;rr[v]&=~b
   yield from walk(uu,rr,blocks+[b])
 yield from walk([0]*n,list(unknown),[])
def goodsets(S):
 shares=[x&y for x,y in I.combinations(S,2)]
 for a,b,c in I.combinations(S,3):
  w=a&b&c
  if w.bit_count()>=2:return False
  if w.bit_count()==1 and all(x&y==w for x,y in I.combinations((a,b,c),2)):return False
 if any((a&b&c&d).bit_count()>=2 for a,b,c,d in I.combinations(S,4)):return False
 return True
def matchings(remaining,never):
 if not remaining:yield [];return
 ib=remaining&-remaining;i=ib.bit_length()-1;opts=remaining^ib
 w=opts&~never[i]
 while w:
  jb=w&-w;j=jb.bit_length()-1; w-=jb
  for z in matchings(opts^jb,never):yield [(i,j)]+z
import sys,json
n=int(sys.argv[1]);lo=0;hi=999;assert n in (3,4,5,6)
def autos(g):
 return [p for p in I.permutations(range(n))if all((g[i]>>j&1)==(g[p[i]]>>p[j]&1)for i in range(n)for j in range(i))]
for gi,g in enumerate(sorted(makeG(n))):
 if gi<lo or gi>=hi:continue
 seen=set();cnt=0;hits=0
 for ix,K in enumerate(sheets(g)):
  X=[8192|sum(1<<j for j,t in enumerate(K)if t>>i&1)for i in range(n)]
  if not goodsets(X):continue
  G=autos(g);tr=[[sum(1<<p[i]for i in range(n)if t>>i&1)for t in K]for p in G]
  never=[0]*14
  for s in X:
   for j in range(12):
    if s>>j&1:never[j]|=s
  pairs=[(a,b)for a,b in I.combinations(X,2)if (a&b).bit_count()==1]
  ms=[]
  for m in matchings(4095,never):
   lut={a:b for i,j in m for a,b in((i,j),(j,i))}
   if any(not any((x>>i)&(y>>lut[i])&1 for i in lut)for x,y in pairs):continue
   key=min(tuple(sorted((min(u[i],u[j]),max(u[i],u[j]))for i,j in m))for u in tr)
   if key in seen:continue
   seen.add(key);ms.append(m+[(12,13)])

  for im,m in enumerate(ms):
   print(gi,ix,im,n,*X,*(t for e in m for t in e))
