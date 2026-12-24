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
def okr(g):
 n=len(g);M=[[0 if i==j else 2 if g[i]>>j&1 else 4 for j in range(n)]for i in range(n)]
 r,_=grank(M)
 if r==6:
  det=next((q for x in I.combinations(range(n),6) if (q:=grank([[M[i][j]for j in x]for i in x])[1])),None)
  assert det;return det in (1,2,4)
 return r<6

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
def gtest(M):
 ra=grank(M)[0]
 if ra>6:return False
 if ra<6:return True
 return next(v in (1,2,4) for x in I.combinations(range(len(M)),6) if (v:=grank([[M[i][j]for j in x]for i in x])[1]))
def extendone(M,T):
 return [r+[s]for r,s in zip(M,T)]+[T+[0]]
def exts(g,K,tmax):
 old=[sum(1<<j for j,t in enumerate(K)if t>>i&1)for i in range(7)]
 M=[[0 if i==j else 2 if g[i]>>j&1 else 4 for j in range(7)]for i in range(7)]
 # 0..11 all X,12 represents o. n never selected by a pencil-external row through p.
 anchors=[]
 for L in I.combinations(range(13),4):
  b=sum(1<<i for i in L);k=[(r&b).bit_count() for r in old]
  if max(k)>2:continue
  v=[1<<l for l in k];G=extendone(M,v)
  if gtest(G):anchors.append((b,G,v))
 if tmax<=1:return anchors
 pairs=[]
 for i,(a,G,v)in enumerate(anchors):
  for j,(b,_,w)in enumerate(anchors[:i]):
   k=(a&b).bit_count()
   if k>2:continue
   Q=extendone(G,w+[1<<k])
   if gtest(Q):pairs.append((i,j,Q))
 if tmax<=2:return anchors,pairs
 E={(i,j)for i,j,Q in pairs};trip=[]
 for i,j,Q in pairs:
  for h in range(j):
   if (i,h)not in E or(j,h)not in E:continue
   c,_,u=anchors[h];a,b=anchors[i][0],anchors[j][0]
   if gtest(extendone(Q,u+[1<<(a&c).bit_count(),1<<(b&c).bit_count()])):trip.append((i,j,h))
 return anchors,pairs,trip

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
n,extra=map(int,sys.argv[1:3]);lo,hi=(map(int,sys.argv[3:5])if len(sys.argv)>3 else (0,1000));counts=Counter()
for gi,g in enumerate(sorted(makeG(n))):
 if not lo<=gi<hi or not ots(g,6,'+'):continue
 for ix,K in enumerate(sheets(g)):
  old=[8192|sum(1<<j for j,t in enumerate(K)if t>>i&1)for i in range(n)]
  sets=[old]
  if extra:
   a,b,c=exts(g,K,3)
   ids=([t[:2]for t in b]if extra==2 else c)
   sets=[old+[a[v][0]for v in ii]for ii in ids]
  q=0
  for ji,S in enumerate(sets):
   if not goodsets(S):continue
   for M,L in genboards(S):
    print(json.dumps([gi,ix,ji,q,M,S,L],separators=(',',':')),flush=True);q+=1
  counts[gi]+=q
 print('GEN',gi,counts[gi],file=sys.stderr,flush=True)
print('TOTAL',sum(counts.values()),file=sys.stderr,flush=True)
