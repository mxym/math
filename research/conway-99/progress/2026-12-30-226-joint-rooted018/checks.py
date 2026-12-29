from pathlib import Path
import json,struct,base64,zlib
from itertools import combinations
from collections import Counter
from rowgen import ix
def load(p):return json.loads(Path(p).read_text())
def bits(u):return [i for i in range(99) if u>>i&1]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
adj=[0]*99
for i in range(14):adj[i+1]=1|(1<<(1+(i^1)));adj[0]|=1<<(i+1)
for (a,b),x in ix.items():
 for i in (a+1,b+1):adj[i]|=1<<x;adj[x]|=1<<i
data=[list(map(int,x.split()))for x in Path('fullcl.in').read_text().splitlines()[1:]]
kept={int(x.split()[0])for x in Path('fullcl.keep').read_text().splitlines()}
sg={int(j):r for j,r in load('threeprices.json').items()}
gg={int(j):r for a in (0,1)for j,r in load('fullprice%d.json'%a).items()}
tri={j for j,r in enumerate(data)if r[1]==3}
assert len(tri)==160 and len(tri-kept)==56 and len(sg)==88 and len(gg)==16 and not(sg.keys()&gg.keys()) and tri&kept==sg.keys()|gg.keys()
gaps=[];Ncols=0
for j in sorted(tri&kept):
 r=data[j];P=r[3]+(r[4]<<64);N=r[5]+(r[6]<<64)
 fs=[((1<<(1+r[k]))|(1<<(1+r[k+1])),r[k+2]+(r[k+3]<<64))for k in range(7,len(r),4)]
 def val(p,n,i):return (p>>i&1)-(n>>i&1)
 def nei(p,n,i):return (p&adj[i]).bit_count()-(n&adj[i]).bit_count()
 req={i:[4+4*val(p,n,i)+nei(p,n,i)for p,n in fs]for i in range(15,99)}
 def rhs(i):
  a=[12,*[2-(adj[i]>>k&1)-(adj[i]&adj[k]).bit_count()for k in range(1,15)],*req[i],-4*val(P,N,i)-nei(P,N,i)]
  if (P|N)>>i&1:a.extend((4*(N>>i&1)-(adj[i]&P).bit_count(),4*(P>>i&1)-(adj[i]&N).bit_count()))
  return a
 def vec(i):return [1,*[adj[i]>>k&1 for k in range(1,15)],*[n>>i&1 for _,n in fs],val(P,N,i),P>>i&1,N>>i&1]
 def allow(i,k):
  if (P>>i&P>>k|N>>i&N>>k)&1:return False
  return all(not(n>>i&n>>k&1)or(req[i][u]!=0 and req[k][u]!=0)for u,(_,n)in enumerate(fs))
 rs={i:rhs(i)for i in range(15,99)}; vs={i:vec(i)for i in rs}
 if j in sg:
  i,p,claimed=sg[j];assert len(p)==len(rs[i]);sc=dot(p,rs[i])-sum(max(0,dot(p,vs[k]))for k in rs if k!=i and allow(i,k))
 else:
  m,n,claimed,raw=gg[j];ds=struct.unpack('<%dh'%m,zlib.decompress(base64.b64decode(raw)));t=0;ys={}
  for i,rr in rs.items():ys[i]=ds[t:t+len(rr)];t+=len(rr)
  assert t==m;edges=[(i,k)for i,k in combinations(rs,2)if allow(i,k)];assert len(edges)==n;Ncols+=n
  sc=sum(dot(ys[i],rr)for i,rr in rs.items())-sum(max(0,dot(ys[i],vs[k])+dot(ys[k],vs[i]))for i,k in edges)
 assert sc==claimed and sc>0,(j,sc,claimed);gaps.append((j in sg,sc))
print('160 triples: 56 matched-link exclusions, 88 single rows, 16 full symmetric arrays; full columns',Ncols,'minimum integer margins by stage',min(h for b,h in gaps if b),min(h for b,h in gaps if not b),flush=True)
# All sources / max two, including the pure-tag2 views not in the matching pass.
from summarize18 import feature
from joint18 import both
ss0=load('k0-20.json');assert len(ss0)==1561 and all(((int(u[3]) & 32766).bit_count(),(int(u[4]) & 32766).bit_count())==(2,2) for u in ss0)
u2=load('k2-16.json');ci=load('can16-ids.json');sur=load('can16-surv.json')
assert len(u2)==3586 and len(ci)==3581 and len(sur)==1 and len(sur[0][1])==9
assert all(y[1]!=w[1] and y[2]!=w[2]for y,w in sur[0][1])
sources,keys=both();dk=Counter(tuple(sum(k[0]==d for k in v)for d in [0,2])for v in keys.values())
assert sorted(dk.items())==sorted({(0,1):1803,(1,0):864,(0,2):264,(2,0):54,(3,0):8,(4,0):6,(1,1):4,(1,2):2,(4,2):1,(6,0):1}.items())
rs=load('joint18-surv.json');gids={i for i,_,_ in rs};sel={};maps=load('fullcl.map')
for j in kept:
 if data[j][1]!=2:continue
 i,ip=maps[j];sel.setdefault(i,[]).append(ip)
histo={}
for i,(a,s)in enumerate(sources.items()):
 h,m,k,l,_=feature(a);ar=sorted(s);pool=[(int(v[0]==0),int(v[0]==2)) for v in ar]
 for ip in sel.get(i,[]):pool.append((sum(ar[t][0]==0 for t in ip),sum(ar[t][0]==2 for t in ip)))
 # every possible Q2 double has exactly the same U,z view as one of the
 # joint cliques (polarity is fixed), checked below; no extra pure-Q2 row.
 for x,y in pool:
  assert x+y<=2 and (not x or h==2) and y<=h-m
  assert x+y<= h-m+((1-k)+(1-l) if h==2 and m==2 else 0),(h,m,k,l,x,y)
  histo.setdefault((h,m,k,l),set()).add((x,y))
def sig(x):return tuple(sorted(x[:3])) # actual masks equal, not merely h,m or fingerprint
def link(uu):
 p,q,t,b,c,P,N=uu;return(2,p,q,t,b,c)
seen={frozenset(tuple(ar[t])for t in ip)for i,ar,g in rs for ip in sel.get(i,[]) if all(ar[t][0]==2 for t in ip)}
assert all(frozenset([link(y),link(w)]) in seen for y,w in sur[0][1])
cs=load('core18.json')
def getz(S):return sum(not(x&y)for x,y in combinations(S,2))
def transpose(S):return [sum((c>>i&1)<<j for j,c in enumerate(S))for i in range(9)]
ds=[(getz(S),getz(transpose(S)))for S in cs];assert len(cs)==26 and max(sum(v)for v in ds)==8
print('root flag table',sorted((k,sorted(v))for k,v in histo.items()),flush=True)
print('unoriented axis bounds: Q0,20<=36; Q2,16<=54; joint<=54+2(zA+zB)<=70. PASS',flush=True)
