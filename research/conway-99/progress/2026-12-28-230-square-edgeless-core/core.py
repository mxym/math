from itertools import combinations,permutations
from collections import defaultdict,Counter
from functools import lru_cache
from native import parse,rows,bits
native_rows=(53,77,83,106,154,166,169,212)
nn=[r<<8 for r in native_rows]+[sum((r>>i&1)<<j for j,r in enumerate(native_rows)) for i in range(8)]
idx={r:i+8 for i,r in enumerate(nn[8:])};PP=[]
for pp in permutations(range(8)):
 rr=[sum(((v>>i)&1)<<pp[i] for i in range(8)) for v in nn[8:]]
 if all(v in idx for v in rr):PP.append(pp+tuple(idx[v] for v in rr))
assert len(PP)==8 and all((nn[u]>>v&1)==(nn[f[u]]>>f[v]&1) for f in PP for u in range(16) for v in range(16))
@lru_cache(None)
def relabel(a,b):
 best=None;acc=[]
 for par in ((a,b),(b,a)):
  for f in PP:
   aa=tuple(par[0][x] for x in f);orig=dict(zip(aa,range(16)))
   for h in PP:
    bb=tuple(par[1][x] for x in h);rest=tuple(x for x in bb if x not in orig);T=aa+rest;D=orig|dict(zip(rest,range(16,len(T))))
    k=tuple(D[x] for x in bb)
    if best is None or k<best:best=k;acc=[]
    if k==best:acc.append(T)
 return acc,best
@lru_cache(262144)
def moved(m,T):return sum(((m>>v)&1)<<i for i,v in enumerate(T))
def signature(p):
 i,I,N,rot,v,G,K,w,W,_,_,_=p;rep,k=relabel(*v)
 return(k,)+min((tuple(moved(G[u],t) for u in t),tuple(moved(K[u],t) for u in t),tuple(w[u] for u in t),tuple(W[u] for u in t)) for t in rep)
def group(lines):
 ds=defaultdict(list);keys={}
 for i,line in enumerate(lines):
  k=keys.setdefault(signature(parse(line)),i);ds[k].append(i)
 return ds
def exterior(p,ms):
 i,I,N,rot,v,g,k,w,W,l,m,listed=p;nt=[sum(1<<z for z in a) for a in v]
 ww=[[sum(1<<u for t,u in enumerate(vv) if h>>t&1) for h in ms] for vv in v];join=nt[0]&nt[1];d=defaultdict(list)
 for x in ww[1]:d[x&join].append(x)
 Paux=sum(1<<j for j in rot);ng=[sum(1<<j for j in range(N) if z[j]<0) for z in (w,W)]
 res={(1<<u)|(1<<v):2-(g[u]>>v&1)-(g[u]&g[v]).bit_count() for u,v in combinations(range(N),2)}
 ex=[]
 for x in ww[0]:
  for y in d[x&join]:
   h=x|y;q=h&15;s=sum((h>>z&1)<<j for j,z in enumerate(rot));a=(q&3).bit_count();b=(s&3).bit_count()
   if max(a,b)>1 or any((g[z]&h).bit_count()>2-(h>>z&1) for z in range(N)):continue
   if any(res[1<<u|1<<v]==0 for u,v in combinations(bits(h),2)):continue
   if any(c and any(g[u]&h&n for u in bits(h&n)) for n,c in zip(ng,(a,b))):continue
   if any((h&n).bit_count()>4-4*c+m.bit_count() for n,c,m in zip(ng,(a,b),(q,s))):continue
   k=h.bit_count();top=1 if k>=3 else res[h] if k==2 else 14 if k==1 else 99
   ex.append((h,q+16*(not a),s+16*(not b),top))
 return ex
def base(p,ms):
 ex=exterior(p,ms);z=list(p);z[-1]=ex;z[-2]=z[-3]=[0]*32
 U,rs=rows(z,ms)
 def allrows():
  yield from rs
  for j,target in enumerate((99-p[2],26-p[7].count(-1),26-p[8].count(-1),4)):
   yield Counter({i:1 for i,(h,u,v,cap) in enumerate(ex) if (True,u<16,v<16,u<16 and v<16)[j]}),target
 return U,allrows()

