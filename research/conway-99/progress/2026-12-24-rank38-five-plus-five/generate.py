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
  ks=[-1]+[v for v in range(n)if ms[i]&ms[j]&(1<<v)]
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
def inverse(M):
 n=len(M)
 A=[r[:]+[int(i==j)for j in range(n)] for i,r in enumerate(M)]
 for i in range(n):
  k=next(k for k in range(i,n)if A[k][i]%7);A[k],A[i]=A[i],A[k]
  v=pow(A[i][i]%7,-1,7);A[i]=[u*v%7 for u in A[i]]
  for j in range(n):
   if j!=i:
    v=A[j][i];A[j]=[(a-v*b)%7 for a,b in zip(A[j],A[i])]
 return [r[n:] for r in A]
def sols(g,K):
 n=len(g);M=[[0 if i==j else 2 if g[i]>>j&1 else 4 for j in range(n)]for i in range(n)]
 r=grank(M)[0]; k=6-r
 if k==0:return
 I0=next(qq for qq in I.combinations(range(n),r)if grank([[M[i][j]for j in qq]for i in qq])[1])
 H=[[M[i][j]for j in I0]for i in I0];inv=inverse(H);dt=grank(H)[1]%7;D=[1]*(k-1)+[dt];other=[i for i in range(n)if i not in I0]
 vtx=list(I.product(range(7),repeat=k))
 def dot(a,b):return sum(z*u*v for z,u,v in zip(D,a,b))%7
 def solve(v):return [sum(a*b for a,b in zip(t,v))%7 for t in inv]
 def prod(w,c):return sum(y*z for y,z in zip(w,c))%7
 basis=[([M[i][j]for j in I0],solve([M[i][j]for j in I0]))for i in range(n)]
 remain={i:[h for h in vtx if (dot(h,h)+prod(*basis[i]))%7==0]for i in other}
 old=[8192|sum(1<<j for j,t in enumerate(K)if t>>i&1)for i in range(n)]
 orig=[]
 for q in I.combinations(range(13),4):
  b=sum(1<<v for v in q);h=[(b&t).bit_count()for t in old]
  if max(h)>2 or not goodsets(old+[b]):continue
  P=[1<<t for t in h]; w=[P[j]for j in I0];c=solve(w);rem=tuple(h for h in vtx if (dot(h,h)+prod(w,c))%7==0)
  if rem:orig.append((b,w,c,rem,P))
 known=set()
 for rr in I.product(*(remain[i]for i in other)):
  if any((dot(rr[a],rr[b])+prod(basis[i][0],basis[j][1]))%7!=M[i][j]for a,i in enumerate(other)for b,j in enumerate(other[:a])):continue
  # For cutoff symmetry, use exactly the same set of allowed coordinates rather than restricting by a hypothetical orbit.
  A=[(b,w,c,h)for b,w,c,vs,P in orig for h in vs if all((dot(h,v)+prod(w,basis[i][1]))%7==P[i] for i,v in zip(other,rr))]
  R=tuple((b,h)for b,w,c,h in A)
  if R in known:continue
  known.add(R);yield old,A,dot
import sys,json
lo=int(sys.argv[1]);hi=int(sys.argv[2]);n=5
def autos(g):
 return [p for p in I.permutations(range(5))if all((g[i]>>j&1)==(g[p[i]]>>p[j]&1)for i in range(5)for j in range(i))]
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
  if not ms:continue
  for old,A,dot in sols(g,K):
   k=len(A[0][3])if A else 1
   diag=[dot([int(i==j)for j in range(k)],[int(i==j)for j in range(k)])for i in range(k)]
   F=[[b,w,c,h] for b,w,c,h in A]
   print(json.dumps([gi,ix,old,F,diag,ms],separators=(',',':')),flush=True)
   cnt+=1
 print('mateorbits5',gi,len(seen),cnt,file=sys.stderr,flush=True)
