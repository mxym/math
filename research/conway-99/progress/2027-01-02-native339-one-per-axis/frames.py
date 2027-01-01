from itertools import permutations
import collections
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import sys,json
from pathlib import Path
import gzip,base64,hashlib
HERE=Path(__file__).resolve().parent
def loadup(path):
 global gfor,orbit,ext,narrow,adds,arc,known,allowed
 sys.path.insert(0,str(path))
 from model import ext,narrow,adds
 from orbit import gfor,orbit
 data=gzip.decompress(base64.b64decode(''.join(f.read_text().strip()for f in sorted(path.glob('certificate-*.b64')))))
 assert hashlib.sha256(data).hexdigest()=='2ccfeae08724146303f7eb1cdcfdf14579df28ddd0d26988fb26b2cbc32ea4c9'
 cases=json.loads(data);arc={tuple(w):v[1]for w,k,v in cases if k=='role' and sum(m.bit_count()==1 for m in w)==2}
 known=list(sorted(arc));assert len(known)==7
 allowed=set().union(*(set(orbit(w))for w in known))
def before(L):
 g=gfor(L);e,D,Y,C=ext(g);assert narrow(g,e,D,Y,C)
 for layer in arc[tuple(L)]:
  for r,ls in layer.items():
   omit={m for m,_ in ls};D[int(r)]=[m for m in D[int(r)]if m not in omit]
 return g,e,D,Y,C
def calc(L):
 g=gfor(L);e,D,Y,C=ext(g);narrow(g,e,D,Y,C)
 stats=Counter();other=[]
 qs=[(None,6+2*i,7+2*i)for i in range(6)]
 for xs in product(*qs):
  p=[i for i,a in enumerate(xs)if a is None];miss=[sum(i%2==s for i in p)for s in (0,1)]
  if max(miss)>1 or miss[0]!=miss[1]:continue
  stats['all']+=1;S=sum(1<<a for a in xs if a is not None);df=[1+(S>>i&1)-(S&g[i]).bit_count()for i in range(18)]
  if min(df)<0 or max(df)>1:continue
  sug=[0,0]
  for i,d in enumerate(df):
   if d:sug[1-((i if i<6 else(i-6)//2)%2)]|=1<<i
  if any((sug[j]&63).bit_count()!=miss[j] or (not miss[j] and sug[j])for j in range(2)):continue
  if any(any((sug[j]&(1<<i|3<<(6+2*i))).bit_count()>1 for i in range(6)) for j in (0,1)):continue
  if any(sug[j] and sug[j] not in D[sug[j]&63]for j in (0,1)):continue
  stats['roles']+=1
  for adj in range(2 if miss==[1,1]else 1):
   vertices=list(i for i in range(18)if S>>i&1);gg=g.copy();index=[]
   for j,m in enumerate(sug):
    if not m:continue
    if j and adj:m|=1<<18
    q=len(gg);gg=[h+((m>>a&1)<<q)for a,h in enumerate(gg)]+[m];vertices.append(q);index.append(q)
   if any((gg[a]&gg[b]).bit_count()+(gg[a]>>b&1)>2 for a,b in combinations(range(len(gg)),2)):continue
   tm=sum(1<<x for x in vertices)
   if any((gg[a]&tm).bit_count()!=2 for a in vertices):continue
   group=[(x if x<6 else(x-6)//2)for x in vertices if x<18]
   if index:group+=[next(i for i in p if i%2==j)for j in range(2)]
   # Each cycle vertex is opposite precisely one nonadjacent vertex of the other color.
   for a,b in combinations(range(6),2):
    s,t=group[a],group[b]
    if s%2==t%2:continue
    if xs[s] is None or xs[t] is None:continue
    tri=lambda i: [i,6+2*i,7+2*i]
    c=sum((gg[x]>>y)&1 for x in tri(s)for y in tri(t));h=(gg[vertices[a]]>>vertices[b])&1
    if (not h and c!=2) or c not in (2,3):break
   else:stats['two']+=1;other.append((xs,tuple(sug),adj))
 return stats,other
def lift(L):
 g,e,D,Y,C=before(L)
 pp=[i for i in (0,2,4)];oo=[1,3,5]
 oldtri=[[i,6+2*i,7+2*i]for i in range(6)]
 first=pp+oo;tt=[[oldtri[j] for j in range(s,6,2)] for s in (0,1)]
 tm0=[sum(1<<u for t in ll for u in t)for ll in tt];res=collections.Counter();surv=[]
 def valid(g):return all((g[a]&g[b]).bit_count()+(g[a]>>b&1)<=2 for a,b in combinations(range(len(g)),2))
 for xs,sug,adj in calc(L)[1]:
  assert all(any(xs[j] is None for j in range(s,6,2)) for s in range(2))
  miss=[next(j for j in range(s,6,2)if xs[j] is None)for s in range(2)]
  tip=[18+3*s+next(k for k,j in enumerate(range(1-s,6,2))if sug[s]>>j&1)for s in range(2)]
  roots=[x if x is not None else tip[j%2]for j,x in enumerate(xs)];cm=sum(1<<x for x in roots if x<18)
  ddom=[]
  for j in range(6):
   s,jj=divmod(j,3);sr=1-s+2*jj;lst=[m for m in D[1<<sr]if not m&tm0[s] and (m==sug[s]if 18+j==tip[s]else not (m&cm))]
   ddom.append(lst)
  res['base']+=1
  for mm in product(*ddom):
   gg=g+[0]*6
   for k,m in enumerate(mm):
    for u in range(18):
     if m>>u&1:adds(gg,18+k,u)
   for s in (18,21):
    for a,b in combinations(range(s,s+3),2):adds(gg,a,b)
   if not valid(gg):continue
   res['24']+=1
   for kk in range(1,4): # W-extra A-B must have size >=2 in the second B6 frame (includes both triangles)
    if kk<2:continue
    for J in combinations(range(3),kk):
     for T in permutations(range(3),kk):
      X=gg.copy()
      for a,b in zip(J,T):adds(X,18+a,21+b)
      if not valid(X):continue
      z=sum(1<<x for x in roots)
      if any((m&z).bit_count()!=1+((z>>u)&1)for u,m in enumerate(X)):continue
      # rebuild the physical six-cycle and its tips; numeric orientation is free
      order=[roots[0]]
      for step in range(5):
       nb=[u for u in roots if u not in order and X[order[-1]]>>u&1]
       if not nb:break
       order.append(nb[0])
      if len(order)!=6 or not(X[order[0]]>>order[-1]&1):continue
      tri=[oldtri[j] if xs[j] is not None else list(range(18+3*(j%2),21+3*(j%2)))for j in range(6)]
      tips=[[u for u in tri[roots.index(x)] if u!=x]for x in order]
      word=tuple(sum(((X[u]>>v)&1)<<(2*p+q)for p,u in enumerate(tips[a])for q,v in enumerate(tips[b]))for a in (0,2,4)for b in(1,3,5))
      if word not in allowed:continue
      res['seven']+=1
      # 4 triangles per shore correction each has <=3 +1, <=1 negative double (and then at most2 +1), no positive double.
      bad=False
      for s in (0,1):
       tp=tm0[s]|(7<<(18+3*s));sg=[1 if tp>>a&1 else -1 for a in range(24)] # every named station is in one of two 12-sets
       f=[1+3*((tp>>a)&1)-(tp&m).bit_count()-2*sg[a] for a,m in enumerate(X)]
       if min(f)<-2 or max(f)>1 or f.count(-2)>1 or f.count(1)+f.count(-2)>3:bad=True
       if any(X[a]>>b&1 for a,b in combinations([j for j,x in enumerate(f) if x==1],2)) and f.count(-2):bad=True
      if bad:continue
      res['bothCorrection']+=1;surv.append((xs,sug,adj,mm,X))
 return res,surv
