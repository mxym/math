import itertools as I
from collections import Counter
from functools import lru_cache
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
def grank(B,p=7):
 A=[r[:]for r in B];n=len(A);d=1;ra=0
 for j in range(n):
  k=next((k for k in range(ra,n)if A[k][j]%p),None)
  if k is None:continue
  if k!=ra:A[k],A[ra]=A[ra],A[k];d=-d
  z=A[ra][j]%p;d=d*z%p
  for k in range(ra+1,n):
   t=A[k][j]*pow(z,-1,p)%p
   A[k]=[(a-t*b)%p for a,b in zip(A[k],A[ra])]
  ra+=1
 return ra,d if ra==n else 0
def makeG(n):
 G={()}
 for i in range(1,n+1):G=nextgs(G)
 return G
def ots(g,d,e):
 n=len(g);M=[[0 if i==j else 2 if g[i]>>j&1 else 4 for j in range(n)]for i in range(n)]
 r,_=grank(M)
 if r<d:return True
 if r>d:return False
 return next(q in ((1,2,4) if e=='+' else (3,5,6)) for x in I.combinations(range(n),d)if(q:=grank([[M[i][j]for j in x]for i in x])[1]))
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
  ks=[-1]+[v for v in range(n)if ms[i]&ms[j]>>0&(1<<v)]
  for k in ks:
   blk=[i,j]+([k]if k>=0 else []); uu=used[:]; rr=ms.copy();b=sum(1<<v for v in blk)
   for v in blk:uu[v]+=1;rr[v]&=~b
   yield from walk(uu,rr,blocks+[b])
 yield from walk([0]*n,list(unknown),[])
def goodsets(S):
 shares=[x&y for x,y in I.combinations(S,2)]
 for a,b,c in I.combinations(S,3):
  w=a&b&c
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
def genboards(S):
 n=len(S);never=[0]*14
 for r in S:
  for i in range(14):
   if r>>i&1:never[i]|=r
 never[12]|=1<<13;never[13]|=1<<12
 def vtx(x):
  while x:
   l=x&-x;yield l.bit_length()-1;x-=l
 def edge(i,j):
  return 1<<(min(i,j)*14+max(i,j))
 P=sum(0 for i in ());P=0
 for r in S:
  for i,j in I.combinations(vtx(r),2):P|=edge(i,j)
 pairs=[(x,y) for x,y in I.combinations(S,2) if (x&y).bit_count()==1]
 H=[0]*4; first=None
 for M0 in matchings((1<<12)-1,never):
  M=M0+[(12,13)]; H[0]+=1;f={i:j for i,j in M}|{j:i for i,j in M}
  if any(not any(y>>f[i]&1 for i in vtx(x))for x,y in pairs):continue
  H[1]+=1;opts=[]
  for r in S:
   W=[t for t in M if all(not (r>>i&1)for i in t)];assert len(W)==3
   rows=[]
   for b in range(8):
    g=[u[::-1] if b>>i&1 else u for i,u in enumerate(W)]
    v=edge(g[0][0],g[1][0])|edge(g[0][1],g[2][0])|edge(g[1][1],g[2][1])
    if not v&P:rows.append(v)
   if not rows:break
   opts.append(rows)
  if len(opts)<n:continue
  H[2]+=1
  def rec(D,xs,added):
   if not xs:yield added;return
   ds={k:[v for v in a if not v&D]for k,a in xs.items()}
   if not all(ds.values()):return
   i=min(ds,key=lambda i:len(ds[i])); vv=ds.pop(i)
   for v in vv:yield from rec(D|v,ds,{**added,i:v})
  for sc in rec(P,dict(enumerate(opts)),{}):
   yield M,[[[j//14,j%14]for j in vtx(sc[i])]for i in range(len(S))]


import sys,json
GS=sorted(makeG(6));assert len(GS)==38
alive=[(gi,g) for gi,g in enumerate(GS)if ots(g,4,'-')]
assert len(alive)==1 and alive[0][0]==16
total=0
for gi,g in alive:
 for ix,K in enumerate(sheets(g)):
  S=[8192|sum(1<<j for j,t in enumerate(K)if t>>i&1)for i in range(6)]
  if not goodsets(S):continue
  for q,(M,L) in enumerate(genboards(S)):
   print(json.dumps([gi,ix,0,q,M,S,L],separators=(',',':')))
   total+=1
assert total==219872
print('RAW',total,file=sys.stderr)
