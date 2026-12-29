from itertools import combinations,permutations,product
from collections import defaultdict,Counter
import json
from pathlib import Path
R=json.loads((Path(__file__).resolve().parent/'cores.json').read_text());trans=lambda a:[sum((x>>j&1)<<i for i,x in enumerate(a))for j in range(9)]
C=[t for a in R for t in (a,trans(a))]
pm=list(combinations(range(4),2));mp=[1<<a|1<<b for a,b in pm]
Ps=[[sum((x>>p[i]&1)<<i for i in range(4))for x in range(16)]for p in permutations(range(4))]
rs=[]
for s,y in enumerate(C): # row nine negatives, column nine positives
 for D in combinations(range(9),4):
  m=[sum((z>>i&1)<<j for j,i in enumerate(D))for z in y]
  for H in combinations(range(9),2):
   hh=set(H)
   if any(z.bit_count() not in ((2,3)if i in hh else(1,2))for i,z in enumerate(m)):continue
   co=(y[H[0]]&y[H[1]]).bit_count();rs.append((s,D,H,m,co))
def key(H,m,co):
 u=tuple(sorted(m[i]for i in H));return u,tuple(sum(x&w==w for x in m)for w in mp),co
lib=defaultdict(set)
for s,D,H,m,co in rs:
 for p in Ps:
  a,b,c=key(H,[p[x]for x in m],co);lib[a,b].add(c)
cnt=Counter();dic=[]
for s,D,H,m,co in rs:
 a,b,_=key(H,m,co);wanted=tuple(2+sum(x&w==w for x in a)-z for w,z in zip(mp,b))
 if any(co+k-(a[0]&a[1]).bit_count()<=2 for k in lib[a,wanted]):
  cnt[s,D]+=1;dic.append((s,D,H,m,co))

CORES=R
K=defaultdict(list)
for s,d,h,m,co in dic:
 def shift(v,t):return sum(1<<(i+t)for i in v)
 K[s//2].append((shift(d,0 if s%2 else 9),shift(h,9 if s%2 else 0)))

def bits(x):return tuple(i for i in range(18)if x>>i&1)
def bts(v):return sum(1<<i for i in v)
def core(ci):
 ms=CORES[ci]; A=list(w<<9 for w in ms)+trans(ms)
 def cap(i,j):return 2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()
 X=[]
 for n in (2,3):
  for aa,bb in product(combinations(range(9),n),combinations(range(9,18),n)):
   ss=aa+bb; x=sum(1<<i for i in ss)
   if any(cap(i,j)<=0 for i,j in combinations(ss,2)):continue
   if all((A[i]&x).bit_count()+(x>>i&1)<=2 for i in range(18)):X.append(x)
 return A,cap,X
def highsets(ci,threshold):
 A,cap,X=core(ci);keys=K[ci];dd=sorted({d for d,h in keys})
 dm=[sum(1<<i for i,(d,h)in enumerate(keys)if d==z)for z in dd]
 pairs=[(1<<i|1<<j,cap(i,j))for i,j in combinations(range(18),2)if cap(i,j)>0]
 side=lambda x:(x>>9==0 or x&511==0)
 ps=[(x,c)for x,c in pairs if side(x)]; n=len(ps);ps+=[(x,c)for x,c in pairs if not side(x)]
 atom=[sum(1<<j for j,m in enumerate(X)if (m&z)==z)for z,c in ps]
 killed=[sum(1<<i for i,(d,h)in enumerate(keys)if (m&d).bit_count()>=3 or ((m&d).bit_count()==2 and m&h))for m in X]
 excl=[sum(1<<j for j,u in enumerate(X)if (m&u).bit_count()>2)for m in X]
 use=[[i for i,(z,c)in enumerate(ps)if (m&z)==z]for m in X];leaves=[];nodes=0
 def visit(opts,rem,live,chosen):
  nonlocal nodes
  nodes+=1
  if sum(bool(a&live)for a in dm)<threshold:return
  unfinished=[(atom[i]&opts)for i in range(n)if rem[i]>0]
  if not unfinished:leaves.append(tuple(sorted(chosen)));return
  c=min(unfinished,key=int.bit_count)
  while c:
   b=c&-c;c-=b;j=b.bit_length()-1
   new=opts&~excl[j]; rr=list(rem)
   for i in use[j]:
    rr[i]-=1
    assert rr[i]>=0
    if not rr[i]:new&=~atom[i]
   visit(new,rr,live&~killed[j],chosen+[X[j]])
   opts^=b
 visit((1<<len(X))-1,[c for t,c in ps],(1<<len(keys))-1,[])
 return leaves,nodes

from itertools import combinations_with_replacement
from functools import lru_cache
def tryone(ci,S):
 A,cap,X=core(ci);pp=[(1<<i|1<<j,cap(i,j))for i in range(9)for j in range(9,18)]
 cc=Counter(S);cc.update({t:c-sum(z&t==t for z in S)for t,c in pp});assert min(cc.values())>=0
 cc+=Counter();CC=sorted(cc);h=lambda m:m.bit_count()//2;keys=K[ci]
 def solve(d,n):
  must=[x for x in CC if (x&d).bit_count()>=2]
  if any((x&d).bit_count()>2 or x&n for x in must):return False
  # Every doubled D pair is a high exterior point, with multiplicity one.
  assert all(cc[x]==1 for x in must)
  eh=sum((A[i]&n).bit_count()for i in bits(d));mn=7-len(must);fc=sum(map(h,must))-(16-eh);maxo=3-fc
  if maxo<mn:return False
  groups=[]
  for i in bits(d):
   k=4-(A[i]&n).bit_count()-sum(x>>i&1 for x in must)
   opts=[x for x in CC if x&d==1<<i and not x&n]
   groups.append([z for z in combinations_with_replacement(opts,k)if all(cc[x]>=m for x,m in Counter(z).items()) and sum(map(h,z))<=maxo-(mn-k)])
  if not all(groups):return False
  tar0=tuple(-4*((d>>i&1)-(n>>i&1))-(A[i]&d).bit_count()+(A[i]&n).bit_count()+sum(x>>i&1 for x in must)for i in range(18))
  pa=[x for x in CC if not(x&d)];pa0=tuple((x,cc[x]) for x in pa)
  @lru_cache(None)
  def plus(T):
   if min(T)<0:return False
   if not max(T):return True
   alpha=bts([i for i,v in enumerate(T)if v]); ok=[x for x in pa if x&alpha==x]
   def dfs(tt,room,opts):
    if not max(tt):return True
    if room<=0 or max(tt)>room:return False
    av=bts([i for i,t in enumerate(tt)if t]);opts=[(v,c)for v,c in opts if v&av==v and c]
    k,rank=min(((i,[j for j,(v,c)in enumerate(opts)if v>>i&1])for i in bits(av)),key=lambda a:len(a[1]))
    if sum(opts[j][1]for j in rank)<tt[k]:return False
    for j in rank:
     v,c=opts[j];opts[j]=(v,c-1)
     zz=tuple(tt[i]-(v>>i&1)for i in range(18))
     if dfs(zz,room-1,opts):return True
     opts[j]=(v,0)
    return False
   return dfs(T,5,[(v,cc[v])for v in ok])
  for choice in product(*groups):
   y=sum(choice,())
   if sum(map(h,y))>maxo:continue
   T=tuple(t+sum(x>>i&1 for x in y)for i,t in enumerate(tar0))
   if plus(T):return True
  return False
 acc=defaultdict(list)
 for d,n in keys:
  if solve(d,n):acc[d].append(n)
 return len(acc),sum(map(len,acc.values()))
def autos(a):
 n=len(a);cols=[sum((r>>j&1)<<i for i,r in enumerate(a))for j in range(n)]; D=[[(p&q).bit_count()for q in a]for p in a]
 def perm(ss,mask):
  k=len(ss)
  if k==n:
   tab=[sum((1<<ss[i])for i in range(n)if z>>i&1)for z in cols]
   if set(cols)==set(tab):yield ss+tuple(9+cols.index(z)for z in tab)
  else:
   for j in range(n):
    if mask>>j&1 and all(D[k][i]==D[j][v]for i,v in enumerate(ss)):yield from perm(ss+(j,),mask^(1<<j))
 return list(perm((),511))
def group(ci,leaves):
 aut=autos(CORES[ci]); masks=sorted(set().union(*map(set,leaves)));maps=[{x:sum(1<<v for j,v in enumerate(pm)if x>>j&1)for x in masks}for pm in aut]; cl=defaultdict(list)
 for l in leaves:cl[min(tuple(sorted(mp[x]for x in l))for mp in maps)].append(l)
 return cl
