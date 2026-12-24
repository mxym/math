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
def gtest(M):
 ra=grank(M)[0]
 if ra>6:return False
 if ra<6:return True
 return next(v in (1,2,4) for x in I.combinations(range(len(M)),6) if (v:=grank([[M[i][j]for j in x]for i in x])[1]))
def extendone(M,T):
 return [r+[s]for r,s in zip(M,T)]+[T+[0]]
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
def cap(S,need):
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
 P=0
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
  def rec(D,xs):
   if not xs:return True
   ds=[[v for v in a if not v&D]for a in xs]
   if not all(ds):return False
   i=min(range(len(ds)),key=lambda i:len(ds[i]))
   return any(rec(D|v,ds[:i]+ds[i+1:])for v in ds[i])
  if rec(P,opts):
   H[3]+=1
   if first is None:first=M
   if H[3]>=need:break
 return H,first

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
def goext(g,K,ex):
 n=len(g);M=[[0 if i==j else 2 if g[i]>>j&1 else 4 for j in range(n)]for i in range(n)]
 if grank(M)[0]!=6:return None
 I6=next(qq for qq in I.combinations(range(n),6)if grank([[M[i][j]for j in qq]for i in qq])[1])
 inv=inverse([[M[i][j]for j in I6]for i in I6]); old=[8192|sum(1<<j for j,t in enumerate(K)if t>>i&1)for i in range(n)]
 a=[];fp=Counter()
 for L in I.combinations(range(13),4):
  x=sum(1<<i for i in L); k=[(r&x).bit_count() for r in old]
  if max(k)>2:continue
  v=[1<<c for c in k]; w=[v[i]for i in I6]; c=[sum(r[j]*w[j]for j in range(6))%7 for r in inv]
  if sum(y*z for y,z in zip(w,c))%7 or any(sum(M[i][j]*c[l]for l,j in enumerate(I6))%7!=v[i] for i in range(n)):continue
  if goodsets(old+[x]):a.append((x,w,c))
 E=[0]*len(a)
 for i,(x,w,c)in enumerate(a):
  for j,(y,t,d)in enumerate(a[:i]):
   k=(x&y).bit_count()
   if k<=2 and sum(y*z for y,z in zip(w,d))%7==1<<k and goodsets(old+[x,y]):E[i]|=1<<j;E[j]|=1<<i
 def rec(p,s):
  if len(s)==ex:
   fp['tuples']+=1;S=old+[a[i][0]for i in s]
   if goodsets(S):
    fp['ok']+=1;h,m=cap(S,1)
    fp.update({str(i):c for i,c in enumerate(h)})
    if m:fp['s']+=1;return s,m
   return None
  while p.bit_count()>=ex-len(s):
   b=p&-p;i=b.bit_length()-1;p-=b
   w=rec(p&E[i],s+[i])
   if w:return w
  return None
 ans=rec((1<<len(a))-1,[]);return fp,ans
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
def scan(g,K,ex):
 seen=set();fp=Counter()
 for old,A,dot in sols(g,K):
  fp['emb']+=1;E=[0]*len(A)
  for i,(x,w,c,h)in enumerate(A):
   for j,(y,t,d,l)in enumerate(A[:i]):
    k=(x&y).bit_count()
    if k<=2 and (sum(a*b for a,b in zip(w,d))+dot(h,l))%7==1<<k and goodsets(old+[x,y]):
     E[i]|=1<<j;E[j]|=1<<i
  def rec(p,S):
   if len(S)==ex:
    key=tuple(sorted(S)); 
    if key in seen:return False
    seen.add(key);fp['tuples']+=1;s=old+list(key)
    if not goodsets(s):return False
    fp['ok']+=1;h,M=cap(s,1);fp.update({str(i):v for i,v in enumerate(h)})
    return bool(M)
   while p.bit_count()>=ex-len(S):
    b=p&-p;i=b.bit_length()-1;p-=b
    if rec(p&E[i],S+[A[i][0]]):return True
   return False
  if rec((1<<len(A))-1,[]):fp['s']+=1;break
 return fp
import sys
n=int(sys.argv[1]);ex=10-n;assert n in (6,7)
h=[Counter(),Counter()];cnt=Counter();graphs=sorted(makeG(n));accepted=0;admitted=0
for gi,g in enumerate(graphs):
 if not ots(g,6,'+'):continue
 accepted+=1; sheets_n=0
 for K in sheets(g):
  sheets_n+=1; full=goext(g,K,ex)
  if full is not None:
   z,ans=full;assert not ans;h[0].update(z);cnt[0]+=1
  else:
   z=scan(g,K,ex);assert not z['s'];h[1].update(z);cnt[1]+=1
 admitted+=bool(sheets_n)
print(n,len(graphs),accepted,admitted,dict(cnt),[dict(z) for z in h])
if n==6:
 assert (len(graphs),accepted,admitted,cnt[0],cnt[1])==(38,28,27,149,12)
 assert [[z[k] for k in ('tuples','ok','0','1','2','3')]for z in h]==[[48822,44869,4135782,1014992,12656,0],[1017,911,63465,5510,106,0]]
 assert h[1]['emb']==204
else:
 assert (len(graphs),accepted,admitted,cnt[0],cnt[1])==(107,13,8,33,0)
 assert h[0]['ok']==186 and h[0]['3']==0
print('PASS')
