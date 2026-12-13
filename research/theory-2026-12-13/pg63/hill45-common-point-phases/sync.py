"""Line-compatible phase tables on the two common-point profile lists."""
from check import *
from collections import defaultdict
from functools import lru_cache
from itertools import product
@lru_cache(None)
def slopes(form):
 h,r=form
 opts=[]
 for x,y in product(range(0,46-h,3),repeat=2):
  z=72-x-y
  if z<0 or z>45-h:continue
  if x%9!=y%9 or y%9!=z%9 or (24-x)//3%3!=r:continue
  opts.append(tuple((45-h-t)//3 for t in (x,y,z)))
 return opts
def cells(A):
 u,v,w,z=A
 return [(u[i],v[j],w[(i+j)%3],z[(i-j)%3])for i,j in product(range(3),repeat=2)]
def good(A):
 for x in cells(A):
  if sum(x)<3:return False
  if not min(x):
   if sum(x)not in(3,6,12):return False
   if sum(x)==3 and sorted(x)!=[0,1,1,1]:return False
 return True

W=(18,0);A=(15,1);N=(15,0);B=(15,2);D=(9,0);J=(9,1);Z=(9,2)
def en(z):
 q=sum(z)//3;v=sum((x-q)**2 for x in z)
 assert v%6==0
 return v//6
@lru_cache(None)
def tab(forms):
 options=[]
 for v in product(*map(slopes,forms)):
  if good(v):options.append(tuple(en(z)for z in v))
 h=Counter(options)
 print('TABLE',forms,sorted(h.items()))
 return tuple(sorted(h))
def check(L):
 pts,E,o,R=getrows(L)
 records=json.loads(Path(str(L)+'.json').read_text());b,h=profile(L)
 ix={p:i for i,p in enumerate(pts+[p for p in F if h[p]==18])}
 hts=[15]*66+[9]*11+[18]*44
 nets=[tuple(ix[p]for p in l)for l in lines()]
 stat=Counter();details=[];surv=[]
 def top(q):return tuple(sorted(types[u]for u in q))
 for idx,word,tag,FULL,Z0,fail,dpass in records:
  if tag=='reject':continue
  if tag=='no46':
   stat['no46']+=1;continue
  assert tag=='liveB' and FULL
  n=len(FULL);types=list(zip(hts,list(map(int,word))+[0]*44))
  hits=defaultdict(list)
  for j,q in enumerate(nets):
   if any(i in FULL for i in q):hits[top(q)].append(j)
  def acts(a,b,c,d):return hits[tuple(sorted((a,b,c,d)))]
  if n in (9,13):
   bad=acts(A,A,N,W)
   assert bad and not tab((A,A,N,W))
   details.append([idx,n,bad])
   stat['edge'+str(n)]+=1
  elif n==12:
   assert Counter(types)=={A:12,B:54,W:44,D:10,Z:1}
   X=acts(A,A,A,A);Y=acts(A,A,A,Z)
   assert len(X)==9 and len(Y)==4
   assert Counter(i for j in X for i in nets[j])==Counter({i:3 for i in FULL})
   assert Counter(i for j in Y for i in nets[j] if i in FULL)==Counter(FULL)
   assert all(a.count(4)in (1,4) for a in tab((A,A,A,A)))
   assert all(d!=1 or (a,b,c).count(4)>=1 for a,b,c,d in tab((A,A,A,Z)))
   details.append([idx,n,X,Y]);stat['energy12']+=1
  elif n==4:
   assert Counter(types)=={A:4,B:46,N:16,W:44,D:9,J:2}
   X=acts(A,A,A,A);Y=acts(A,J,N,N);T=acts(A,D,W,W)
   assert len(X)==1 and set(nets[X[0]])==set(FULL)
   assert all(a.count(4)in (1,4)for a in tab((A,A,A,A)))
   assert all(a[1]==4 for a in tab((A,J,N,N)))
   assert {i for j in Y for i in nets[j]if types[i]==J}=={i for i,t in enumerate(types)if t==J}
   assert all(a[1]in (0,9)for a in tab((A,D,W,W)))
   U=acts(A,D,B,W)
   left={i for i in range(77)if types[i]==D}-{i for j in T for i in nets[j]if types[i]==D}
   assert all(a[1]in (3,9)for a in tab((A,D,B,W)))
   for z in tab((A,A,A,A)):
    assignments=dict(zip(nets[X[0]],z))
    allowed={i:{0,3,9}for i,t in enumerate(types)if t==D}
    for j in T+U:
     x,=[i for i in nets[j]if types[i]==A]
     y,=[i for i in nets[j]if types[i]==D]
     choices=tab((A,D,W,W)if j in T else (A,D,B,W))
     allowed[y]&={v[1]for v in choices if v[0]==assignments[x]}
    assert all(46+8+sum(z)+sum(a)!=76 for a in product(*allowed.values()))
   details.append([idx,n,X,Y,T,U]);stat['energy4',len(left)]+=1
  else:
   assert n==1 and Counter(types)=={A:1,B:43,N:22,W:44,D:9,J:2}
   # Lines through the one full direction partition all other 120 directions.
   p=FULL[0];head=[]
   for q in nets:
    if p not in q:continue
    rem=tuple(sorted((u for u in q if u!=p),key=lambda u:types[u]))
    shape=(A,)+tuple(types[u]for u in rem)
    opts=tab(shape)
    head.append((rem,opts))
   assert len(head)==40 and sorted(u for r,o in head for u in r)==[u for u in range(121)if u!=p]
   solutions=[]
   for energy in (1,4):
    info=[(r,[q[1:]for q in o if q[0]==energy])for r,o in head]
    if any(not o for r,o in info):continue
    for choices in product(*(o for r,o in info)):
     if energy+sum(map(sum,choices))!=76:continue
     aa=[0]*121;aa[p]=energy
     for (r,o),values in zip(info,choices):
      for u,x in zip(r,values):aa[u]=x
     solutions.append(aa[:77])
   print('ONE',L,idx,p,len(solutions))
   surv.append([idx,p,solutions]);stat['one',len(solutions)]+=1
 print('SUMMARY',L,stat)
 print('REMAIN',len(surv),sum(len(t) for i,p,t in surv),Counter(t[p]for i,p,S in surv for t in S))
 return [details,surv]
def runproof():
 for L in orbits():
  v=check(L)
  raw=(json.dumps(v,separators=(',',':'))+'\n').encode()
  Path('sync-'+str(L)+'.json').write_bytes(raw)
  print('CERT',L,len(raw),sha256(raw).hexdigest())
 print('PASS')
if __name__=='__main__':runproof()
