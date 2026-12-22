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

from collections import Counter
def catalog(n,e,h):
 res=[]
 if e==2 and h==2:
  ws=(2,2,2,2 if n==10 else 3); es=[(0,1)]*4; _,ed=expand(es,ws)
  return [(n,ed,[3,3]+[0]*(n-2),(2,0,0),6 if n==10 else 3,es,ws)]
 for es,w,cc,hc in obtain(n,e,h,False):
  ednx,ed=expand(es,w); assert ednx==n
  high=max(max(ab) for ab in es)+1
  datum=sorted((a,b,v) for (a,b),v in zip(es,w))
  aut=[]
  for ha,od in product(permutations(range(h)),permutations(range(h,high))):
   perm=ha+od;targ=sorted((min(perm[a],perm[b]),max(perm[a],perm[b]),v) for a,b,v in datum)
   if targ==datum:aut.append(perm)
  A=[set() for _ in range(n)]
  for a,b in ed:A[a].add(b);A[b].add(a)
  for m in range(1<<(high-h)):
   p=set(range(h))|{i+h for i in range(high-h) if (m>>i)&1};q=set(range(h))|({*range(h,high)}-p)
   if any(sum(1<<(perm[i]-h) for i in p if i>=h)<m for perm in aut):continue
   if any(len(A[i]&S)>2-(i in S) for i in range(n) for S in (p,q)):continue
   if any(len(A[a]&A[b])+(a in p and b in p)+(a in q and b in q)>2-(a in A[b]) for a,b in combinations(range(n),2)):continue
   mP=sum(a in p and b in p for a,b in ed);mQ=sum(a in q and b in q for a,b in ed)
   labs=[(i in p)+2*(i in q) for i in range(n)]
   res.append((n,ed,labs,(len(p),mP,mQ),cc,es,w))
 return res
shapes=[(10,2,0),(10,2,2),(11,3,0),(11,2,2),(12,3,2),(12,4,0),(13,4,0),(13,4,2)]
L={x:catalog(*x) for x in shapes}
profiles=[[(10,2,0),(12,4,0),(13,4,2)],[(10,2,2),(12,4,0),(13,4,0)],[(11,3,0),(11,3,0),(13,4,2)],[(11,3,0),(12,3,2),(12,4,0)],[(11,2,2),(12,4,0),(12,4,0)]]
def instances(prof):
 for v in product(*[enumerate(L[x]) for x in prof]):
  ix=[z[0] for z in v]; rs=[z[1] for z in v]
  if any(prof[i]==prof[j] and ix[i]>ix[j] for i in range(3) for j in range(i+1,3)):continue
  if any((r[0]==12 and len(r[1])==16 or r[0]==13 and (10,2,2) in prof) and r[3][0]!=4 for r in rs):continue
  if tuple(map(sum,zip(*(r[3] for r in rs))))!=(10,3,3):continue
  yield ix,rs

def replay(rootname,gs,cert,cnt,margin):
    # For each component, aggregate local blocks by (size,root1 hits,root2 hits).
    # Min cost and exact count suffice for the final direct product.
    W=dict(cert)
    offset=0;total=0;parts=[]
    for n,es,labs in gs:
        nr=[0]*n
        for a,b in es:nr[a]|=1<<b;nr[b]|=1<<a
        P=sum(1<<i for i,z in enumerate(labs) if z&1);Q=sum(1<<i for i,z in enumerate(labs) if z&2)
        if rootname=='q':P,Q=Q,P
        k=[2-((P>>i)&1)-(P&row).bit_count() for i,row in enumerate(nr)]
        total+=sum(W.get(offset+i,0)*j for i,j in enumerate(k))
        bg=0
        for i,x in enumerate(k):
            if x==0:bg|=1<<i
        nope=[]
        for i,j in combinations(range(n),2):
            free=2-((nr[i]>>j)&1)-(nr[i]&nr[j]).bit_count()-((P>>i)&(P>>j)&1)-((Q>>i)&(Q>>j)&1)
            assert free>=0
            if not free:nope.append((1<<i)|(1<<j))
        dd={}
        for s in range(1<<n):
            if s&bg:continue
            sz=s.bit_count();a=(s&P).bit_count();b=(s&Q).bit_count()
            if sz>7 or a>1 or b>2:continue
            if any(s&t==t for t in nope):continue
            if any((s&x).bit_count()+((P>>i)&1)>2-((s>>i)&1) for i,x in enumerate(nr)):continue
            price=sum(W.get(offset+i,0) for i in range(n) if (s>>i)&1);key=(sz,a,b)
            old=dd.get(key,(0,price));dd[key]=(old[0]+1,min(price,old[1]))
        parts.append(dd)
        offset+=n
    # Across components the two hats cannot occur in distinct components.
    # Two distinct negatives in different components thus share at most one
    # known root, no negative common neighbor, and are nonadjacent.
    assert sum(any(z==3 for z in labs) for _,_,labs in gs)==1
    l=0;qmin=None
    for a,b,c in product(*(d.items() for d in parts)):
        triples=[a,b,c]
        if sum(key[0] for key,_ in triples)!=7 or sum(key[1] for key,_ in triples)!=1 or sum(key[2] for key,_ in triples)>2:continue
        amt=a[1][0]*b[1][0]*c[1][0];cost=sum(v[1] for _,v in triples)
        l+=amt;qmin=cost if qmin is None else min(qmin,cost)
    assert l==cnt and total==margin<0 and qmin is not None and qmin>=0,(l,cnt,total,margin,qmin)
def check():
    alg=SOLUTIONS;expected=REMAIN
    rs={(z,tuple(ix)):(root,n,price,coeff) for z,ix,root,tag,n,price,coeff in alg if tag=='exact'}
    assert len(rs)==len(alg)
    totals=[];remain=[]
    for z,pr in enumerate(profiles):
        cs=list(instances(pr));totals.append(len(cs))
        for ix,gg in cs:
            table=rs.pop((z,tuple(ix)),None)
            if table is None:remain.append([z,ix]);continue
            root,n,target,w=table;replay(root,[r[:3] for r in gg],w,n,target)
    assert totals==[0,27,4,7,2] and remain==expected and not rs,(totals,remain)
    print('order/excess/hats configuration counts:',totals)
    print('near-zero impossibilities:',len(alg),'remaining',remain)
    for z,ix in remain:
        gg=[L[p][i] for p,i in zip(profiles[z],ix)]
        def clean(r):
            _,_,labs,_,_,es,w=r
            return sum(
                all(any(labs[x]&c for j in cy for x in es[j]) for c in (1,2))
                for cy in getcircs(es) if len(cy)+sum(w[j] for j in cy)==6
            )
        total=sum(r[4] for r in gg); both=sum(clean(r) for r in gg)
        assert total==28 and both>=25
        print('remaining cycle counts',z,ix,total,both)
SOLUTIONS=[[1,[0,1,55],"p","exact",7704,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[20,1],[21,1],[30,1],[32,1],[34,1]]],[1,[0,1,83],"p","exact",13392,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[10,6],[11,6],[18,1],[19,1],[20,1],[21,1],[30,1],[31,1],[33,1],[34,1]]],[1,[0,1,87],"p","exact",8426,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[10,6],[11,6],[18,1],[19,1],[20,1],[21,1],[31,1],[33,1],[34,1]]],[1,[0,2,55],"p","exact",6492,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[20,1],[30,1],[32,1],[34,1]]],[1,[0,2,83],"p","exact",11460,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[10,6],[13,6],[18,1],[19,1],[20,1],[30,1],[31,1],[33,1],[34,1]]],[1,[0,2,87],"p","exact",7055,-4,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[20,1],[31,1],[33,1],[34,1]]],[1,[0,4,1],"p","exact",4796,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[30,1],[31,1],[33,1],[34,1]]],[1,[0,4,10],"p","exact",6555,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,13],"p","exact",5454,-5,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[30,1],[32,1],[33,1],[34,1]]],[1,[0,4,22],"p","exact",6003,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[30,1],[31,1],[32,1],[33,1]]],[1,[0,4,24],"p","exact",8104,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[18,1],[19,1],[23,6],[24,6],[30,1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,33],"p","exact",7728,-4,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[30,1],[32,1],[33,1],[34,1]]],[1,[0,4,39],"p","exact",7092,-5,[[0,-1],[1,-3],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[24,1],[27,-1],[28,-1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,40],"p","exact",7551,-5,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[30,1],[31,1],[32,1],[34,1]]],[1,[0,4,41],"p","exact",5028,-5,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[30,1],[31,1],[32,1],[34,1]]],[1,[0,4,52],"p","exact",6808,-5,[[0,-1],[1,-3],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[23,-1],[24,1],[30,1],[31,1],[32,1]]],[1,[0,4,53],"p","exact",6206,-5,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[30,1],[32,1],[33,1],[34,1]]],[1,[0,4,57],"p","exact",4680,-5,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[30,1],[32,1],[33,1],[34,1]]],[1,[0,4,67],"p","exact",6739,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,68],"p","exact",7313,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[30,1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,70],"p","exact",6555,-5,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,-2],[18,1],[19,1],[30,1],[31,1],[32,1],[34,1]]],[1,[0,4,75],"p","exact",8488,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[18,1],[19,1],[22,6],[23,6],[30,1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,76],"p","exact",10490,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[18,1],[19,1],[22,6],[25,6],[30,1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,78],"p","exact",7093,-6,[[0,-4],[2,-4],[4,-4],[6,-4],[8,-4],[18,1],[19,1],[23,2],[24,2],[30,1],[31,1],[33,1],[34,1]]],[1,[0,4,80],"p","exact",8716,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[18,1],[19,1],[23,6],[25,6],[30,1],[31,1],[32,1],[33,1],[34,1]]],[1,[0,4,81],"p","exact",7394,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,-4],[18,1],[19,1],[23,6],[27,6],[30,1],[31,1],[33,1],[34,1]]],[1,[0,4,85],"p","exact",7196,-4,[[0,-4],[1,-2],[2,-2],[4,-2],[6,-2],[8,-2],[18,1],[19,1],[31,1],[32,1],[33,1],[34,1]]],[2,[0,9,0],"p","exact",9625,-3,[[0,1],[2,-2],[3,-2],[4,-2],[5,-3],[6,1],[9,1],[10,1],[13,-2],[15,-2],[19,1],[20,1],[21,1],[23,-2],[24,1],[26,-2],[28,1],[29,1],[30,1],[32,1],[34,1]]],[2,[2,5,1],"p","exact",14366,-3,[[0,-2],[2,-2],[4,-2],[5,-2],[6,1],[8,1],[9,1],[10,1],[15,-2],[17,1],[19,1],[21,1],[24,-2],[26,-2],[28,1],[29,1],[32,1],[33,1],[34,1]]],[2,[3,4,1],"p","exact",18787,-3,[[2,-2],[4,-2],[5,-2],[6,1],[8,1],[9,1],[10,1],[11,-2],[15,-2],[17,1],[19,1],[21,1],[24,-2],[26,-2],[28,1],[29,1],[32,1],[33,1],[34,1]]],[2,[3,8,0],"p","exact",13558,-3,[[2,-2],[4,-2],[5,-2],[6,1],[8,1],[9,1],[10,1],[13,-2],[14,-2],[15,-2],[18,1],[19,1],[20,1],[21,1],[23,-3],[26,-2],[28,1],[29,1],[30,1],[32,1],[34,1]]],[3,[2,2,1],"q","exact",12170,-12,[[1,1],[3,1],[7,1],[8,1],[9,1],[13,-5],[14,-5],[15,-5],[16,-5],[17,-5],[18,-5],[19,-5],[20,-5],[21,1],[22,1],[25,1],[26,1],[29,6],[30,6],[31,1],[32,1],[33,1],[34,1]]],[3,[2,2,2],"q","exact",10380,-12,[[1,1],[3,1],[7,1],[8,1],[9,1],[13,-5],[14,-5],[15,-5],[16,-5],[17,-5],[18,-5],[19,-5],[20,-5],[21,1],[22,1],[24,1],[27,1],[28,6],[29,6],[31,1],[32,1],[34,1]]],[3,[9,0,1],"p","exact",12170,-12,[[2,1],[4,1],[8,1],[9,1],[10,1],[13,-5],[14,-5],[15,-5],[16,-5],[17,-5],[18,-5],[19,-5],[20,-5],[21,1],[22,1],[23,6],[24,6],[27,1],[28,1],[31,1],[32,1],[33,1],[34,1]]],[3,[9,0,2],"p","exact",10380,-12,[[2,1],[4,1],[8,1],[9,1],[10,1],[13,-5],[14,-5],[15,-5],[16,-5],[17,-5],[18,-5],[19,-5],[20,-5],[21,1],[22,1],[23,6],[25,1],[26,6],[30,1],[31,1],[32,1],[33,1]]],[4,[0,1,4],"p","exact",8566,-10,[[2,-4],[3,-4],[4,-4],[5,-4],[6,-4],[7,-4],[8,-4],[9,1],[10,-4],[11,6],[12,6],[19,1],[20,1],[21,1],[22,1],[31,1],[32,1]]],[4,[0,2,4],"p","exact",7246,-4,[[0,-2],[1,-4],[3,-2],[5,-2],[7,-2],[9,1],[10,-2],[19,1],[20,1],[21,1],[31,1],[32,1]]]]
REMAIN=[[3,[1,1,4]],[3,[3,1,1]],[3,[3,1,2]]]
if __name__=='__main__':check()
