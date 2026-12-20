"""Independent replay: 672 keys per root and 8 joins without the third color;
888 keys per root and no joins when retaining it. Python standard library.
"""
import itertools as it
from collections import Counter,defaultdict
from functools import lru_cache
V=(0,1,2);Z=list(it.permutations(V,2))
def neigh(s,t):
 a,x=divmod(s,6);b,y=divmod(t,6)
 return a==b and (x^y==1 or (x//2!=y//2 and x%2==y%2))
def charts():
 for e in it.product((0,1),repeat=3):
  cands=[]
  for a,b in Z:
   m=3-a-b;chosen=(a,b)[e[m]]
   cands.append((m,3-m-chosen))
  seen=set()
  for slots in it.product(V,repeat=6):
   cs=tuple(sorted(tuple(z[int(slots[k]==i)] for k,z in enumerate(cands)) for i in V))
   if cs in seen:continue
   seen.add(cs)
   if any(any(row.count(v)!=2 for v in V) for row in cs):continue
   for ff in it.product(range(4),repeat=3):
    YY=[]
    for z,(a,b) in enumerate(Z):
     m=3-a-b;v=list(2*x for x in V);v[m]=2*(a,b)[e[m]]+1
     for ii,row in enumerate(cs):
      h=row[z];v.append(2*h+((row[:z].count(h)^((ff[ii]>>h)&1))&1))
     YY.append(tuple(6*i+x for i,x in enumerate(v)))
    yield YY
@lru_cache(None)
def highs(r,c):
 k=3-r;t=3-c-k;out=[]
 for x in V:
  if x==t:continue
  for w in it.product(range(6),repeat=3):
   d=[None]*3;d[k]=2*k+1;d[c]=2*c;d[t]=2*x+1;d+=w
   if all(sum(v//2==y for v in d)==2 for y in V):out.append(frozenset(6*i+v for i,v in enumerate(d)))
 return out
def apply(ri,rj,third):
 # perm local0=ri,local1=rj,local2=third
 return (ri,rj,third)
def wingwords(ys,q,r):
 k=3-r;p=6*k+2*k+1;caps={8*i for i in V}
 nbs={v:k for v in range(36) if neigh(v,p)}
 hs=[[w for w in highs(r,c) if all(len(w&z)<=2 for z in ys)]for c in (0,r)]
 for w,v in it.product(*hs):
  if w&v!={p}:continue
  if any(next(t for t in w if t//6==i)%2==next(t for t in v if t//6==i)%2 for i in range(6) if i!=k):continue
  d=nbs.copy()
  for o,ss in [(0,w),(r,v)]:
   for a in ss-{p}:d[a]=o
  g={a:(q[a],(a%6)//2,h)for a,h in d.items() if a not in caps|{p}}
  if len(g)!=10 or any(z<0 for z,a,c in g.values()) or len(set(g.values()))!=10:continue
  if any(j>bool(h not in Z[z])+1 for j0 in (1,2) for (z,h),j in Counter((v[0],v[j0]) for v in g.values()).items()):continue
  yield d,g
def key(d,g,pm,other,ext):
 # Translate into global coordinates. Each port consists of sorted point labels
 # and the list of edges between them, unmarked sites ignored.
 tv={}
 for v,(z,a,b) in g.items():
  za,zb=Z[z];aa,bb=(pm[a],pm[b]) if pm[0]<pm[other] else (pm[b],pm[a])
  h=3 if v not in d else pm[d[v]]
  tv[v]=(Z.index((pm[za],pm[zb])),aa,bb,h if ext else 0)
 labels=tuple(sorted(tv.values()));ids=sorted(tv,key=tv.__getitem__)
 E=sum(1<<(i*(i-1)//2+j) for i in range(10) for j in range(i) if neigh(ids[i],ids[j]))
 return labels,E
def run():
 pools=[[],[],[]];R=[(0,1,2),(1,0,2),(2,0,1)];views=[defaultdict(set) for i in V];count=0
 for yy in charts():
  count+=1;q=[-1]*36
  for z,word in enumerate(yy):
   for v in word:
    if v not in (0,8,16):q[v]=z
  yy=list(map(frozenset,yy))
  ww=[list(wingwords(yy,q,r)) for r in (1,2)]
  for i,p in enumerate(R):
   pvs=[[]for r in (1,2)]
   for j,ns in enumerate(ww):
    for d,g in ns:
     h=key({},g,p,j+1,False);pvs[j].append((d,g,h));views[i][p[j+1]].add(h)
   pools[i].append(pvs)
 print('charts',count,flush=True)
 out=[]
 for ext in (False,True):
  ps=[]
  for i,p in enumerate(R):
   pat=set()
   for a,b in pools[i]:
    for d,g,h in a:
     if h not in views[p[1]][i]:continue
     for f,w,z in b:
      if z not in views[p[2]][i]:continue
      pat.add((key(f,g,p,1,True),key(d,w,p,2,True)) if ext else (h,z))
   ps.append(pat)
  ix=defaultdict(set)
  for a,c in ps[1]:ix[a].add(c)
  n=sum((b,c) in ps[2] for a,b in ps[0] for c in ix[a])
  print(ext,'keys',*[len(ss) for ss in ps],n,flush=True)
run()
