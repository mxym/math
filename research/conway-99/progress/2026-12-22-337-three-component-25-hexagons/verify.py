from itertools import combinations,permutations,product
from math import comb
def comps(total,n):
 if n==0:
  if total==0:yield ()
  return
 if n==1:
  if 0<=total<=4:yield (total,)
  return
 for i in range(max(0,total-4*(n-1)),min(total,4)+1):
  for s in comps(total-i,n-1):yield (i,)+s
def gen(degs,low):
 n=len(degs);pairs=list(combinations(range(n),2));idx={e:i for i,e in enumerate(pairs)}
 maxmul=3 if low>=6 else 2
 ms=[0]*len(pairs);seen=set()
 groups=[[j for j,d in enumerate(degs) if d==v] for v in sorted(set(degs), reverse=True)]
 maps=[]
 for el in product(*(permutations(g) for g in groups)):
  p=tuple(x for xs in el for x in xs) # groups in degree order as input
  maps.append([1<<(3*idx[tuple(sorted([p[i],p[j]]))]) for i,j in pairs])
 def recurse(i,ds,multi):
  while i<n and ds[i]==0:i+=1
  if i==n:
   es=[(a,b) for (a,b),v in zip(pairs,ms) for j in range(v)]
   subset={0}
   while True:
    nxt=subset|{y for a,b in es for x,y in [(a,b),(b,a)] if x in subset}
    if nxt==subset:break
    subset=nxt
   if len(subset)<n:return
   ids=[i for i,m in enumerate(ms) if m>0]
   code=sum(ms[i]<<(3*i) for i in ids)
   if code not in seen:
    seen.update(sum(ms[i]*v[i] for i in ids) for v in maps)
    yield es
   return
  if sum(ds[i+1:])<ds[i]:return
  def assign(j,rem,delta):
   if rem==0:
    xx=ds[i];ds[i]=0
    yield from recurse(i+1,ds,multi+delta);ds[i]=xx;return
   if j>=n or sum(ds[j:])<rem:return
   yield from assign(j+1,rem,delta)
   for mm in range(1,min(maxmul,ds[j],rem)+1):
    ex=[0,0,4,6][mm]
    if multi+delta+ex>low:continue
    esidx=idx[(i,j)];ms[esidx]=mm;ds[j]-=mm;yield from assign(j+1,rem-mm,delta+ex);ds[j]+=mm;ms[esidx]=0
  yield from assign(i+1,ds[i],0)
 yield from recurse(0,list(degs),0)
def getcircs(es):
 n=max(max(e) for e in es)+1;adj=[[] for i in range(n)]
 for j,(a,b) in enumerate(es):adj[a].append((b,j));adj[b].append((a,j))
 circles=set()
 def rec(path,edges):
  x=path[-1]
  for y,j in adj[x]:
   if j in edges:continue
   if y==path[0] and len(path)>=2:circles.add(tuple(sorted(edges+[j])))
   elif y not in path and y>path[0] and len(edges)<6:rec(path+[y],edges+[j])
 for x in range(n):rec([x],[])
 return sorted([c for c in circles if len(c)<=6],key=len)
def expand(es,ws):
 n=max(max(edge) for edge in es)+1;edges=[]
 for (a,b),w in zip(es,ws):
  seq=[a,*range(n,n+w),b];edges.extend(zip(seq,seq[1:]));n+=w
 return n,edges
def canonical_form(es,ws,h):
 n=max(max(edge) for edge in es)+1;best=None
 for a,b in product(permutations(range(h)), permutations(range(h,n))):
  perm=a+b
  code=tuple(sorted((min(perm[i],perm[j]),max(perm[i],perm[j]),w) for (i,j),w in zip(es,ws)))
  if best is None or code<best:best=code
 return best
def obtain(n,ex,h,echo=True):
 n3=2*ex-2*h;high=h+n3;ls=n-high;d=[4]*h+[3]*n3;models=[];label=0;cores=0
 for es in gen(d,ls):
  cores+=1;cy=getcircs(es);wsmax=[0]*len(es)
  wtest=[(i,j) for i in range(len(es)) for j in range(i) if es[i]==es[j]]
  perms_aut=[]; neigh=[(min(a,b),max(a,b)) for a,b in es]
  for ha,ordy in product(permutations(range(h)),permutations(range(h,high))):
   p=ha+ordy;targ=[tuple(sorted((p[a],p[b]))) for a,b in es]
   if sorted(targ)==neigh:perms_aut.append(targ)
  seen=set(); dcount=0
  for ws in comps(ls,len(es)):
   if any(ws[i]<ws[j] for i,j in wtest):continue
   if h==2 and any(a<2 and b<2 and ws[i]<2 for i,(a,b) in enumerate(es)):continue
   if any(len(c)+sum(ws[j] for j in c)<6 for c in cy):continue
   if h==2:
    _,ed=expand(es,ws);a={u if v==0 else v for u,v in ed if min(u,v)==0};b={u if v==1 else v for u,v in ed if u==1 or v==1};
    if a&b:continue
   k=tuple(zip(es,ws))
   if k in seen:continue
   seen.update(tuple(sorted(zip(order,ws))) for order in perms_aut)
   c6=[c for c in cy if len(c)+sum(ws[j] for j in c)==6];dcount+=1
   hits=sum(any(min(es[j])<h for j in cc) for cc in c6)
   models.append((es,ws,len(c6),hits))
  if echo: print('core',cores,dcount,flush=True)
 if echo:print('stats',n,ex,h,cores,len(models),'min',min((c for e,w,c,k in models),default=None),'hat',min((k for e,w,c,k in models),default=None),flush=True)
 return models

def mclass(es,w,m,h=0):
 high=max(max(e) for e in es)+1
 p=set(range(h))|{i+h for i in range(high-h) if (m>>i)&1}
 q=set(range(h))|({*range(h,high)}-p)
 n,ed=expand(es,w);ne=[set() for _ in range(n)]
 for x,y in ed: ne[x].add(y);ne[y].add(x)
 if len(p)!=4 or len(q)!=4 or any(len(ne[j]&r)>1 for r in (p,q) for j in r):return None
 ep=sum(x in p and y in p for x,y in ed);eq=sum(x in q and y in q for x,y in ed)
 c6=[{v for j in c for v in es[j]} for c in getcircs(es) if len(c)+sum(w[j] for j in c)==6]
 return ep,eq,sum(bool(v&p) and bool(v&q) for v in c6)
def innermins():
 ans={}
 for es,w,nc,_ in obtain(13,4,0,False):
  for m in range(256):
   z=mclass(es,w,m)
   if not z:continue
   ep,eq,cc=z
   if ep==eq:ans[ep]=min(ans.get(ep,100),cc)
 assert ans=={0:7,1:7,2:5},ans
 # enumerate the four antipodal two-edge paths plus the eight ring edges
 es=sorted([(min(i,(i+1)%8),max(i,(i+1)%8)) for i in range(8)]+[(i,i+4) for i in range(4)])
 w=[int((b-a)%8==4) for a,b in es]
 bs={}
 for m in range(256):
  z=mclass(es,w,m)
  if z:
   a,b,cc=z
   assert a==b
   bs[a]=min(bs.get(a,100),cc)
 assert bs=={0:12,1:12,2:10},bs
 assert min(6+bs[k]+ans[3-k] for k in bs if 3-k in ans)==23
 print('13-site minima',dict(sorted(ans.items())),'12-site minima',dict(sorted(bs.items())))
if __name__=='__main__':
 for n,e,h,want in [(13,4,0,[7,8,9,10]),(13,4,2,[11]),(12,3,2,[8])]:
  rows=obtain(n,e,h,False);counts=sorted(c for _,_,c,_ in rows);assert counts==want
  if h:assert all(c==hat for _,_,c,hat in rows)
  print(n,e,h,counts)
 innermins()
