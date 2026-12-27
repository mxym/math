#!/usr/bin/env python3
"""Complete finite pivot-link relaxation on all 371 physical tight-board representatives."""
from collections import Counter
from itertools import combinations,product
import sys,json,hashlib
from itertools import permutations
from functools import lru_cache

def pop(s):
 while s:
  b=s&-s;s-=b;yield b.bit_length()-1

def allm(A):
 conflict=[0]*25
 for i,j in combinations(range(25),2):
  if (A[i]&A[j]).bit_count()==2-(A[i]>>j&1):
   conflict[i]|=1<<j;conflict[j]|=1<<i
 def visit(m,o,k):
  if k==0:
   if all((r&m).bit_count()+(m>>j&1)<=2 for j,r in enumerate(A)):yield m
   return
  while o:
   b=o&-o;o-=b
   yield from visit(m|b,o&~conflict[b.bit_length()-1],k-1)
 out=[]
 for p in range(128):
  if p.bit_count()>3:continue
  ban=0
  for s in pop(p):ban|=conflict[s]
  if ban&p:continue
  out.extend(visit(p,((1<<25)-128)&~ban,p.bit_count()+2))
 return sorted(out)



AB=json.loads([s for s in sys.stdin if s.startswith('[[')][-1])
assert len(AB)==371

@lru_cache(None)
def normtables(e,f,other):
 maps=[]
 for aa,bb,oo in product(permutations(e),permutations(f),permutations(other)):
  po=aa+bb+oo
  maps.append(tuple(sum((s>>k&1)<<j for j,k in enumerate(po))for s in range(128)))
 return maps
def canon(bags,maps):
 return min(bytes(sorted(m[s]for s in bags))for m in maps)
def capsets(tt):
 index,*uv=tt;A=AB[index];e=sum(1<<a for a in uv);YY=sum(1<<i for i in range(7))
 Z=[3*(e>>u&1)-(e&A[u]).bit_count()-(1 if u<7 else -1)for u in range(25)]
 pp=list(i for i in range(25)if Z[i]==1);N=[i for i,v in enumerate(Z)if v==-1]
 pm=sum(1<<u for u in pp);ix={x:i for i,x in enumerate(pp)};pivs=[ix[u]for u in uv]
 pack=lambda m:sum((m>>u&1)<<i for u,i in ix.items())
 Q={tuple(sorted((i,j))):2-(A[a]>>b&1)-(A[a]&A[b]).bit_count()for (i,a),(j,b)in combinations(enumerate(pp),2)}
 kn=[pack(A[u]&pm)for u in N]
 a2=sum(A[x]>>z&1 for x,z in combinations(pp,2))
 oldr=sum((r&pm).bit_count()*((r&pm).bit_count()-1)//2 for z,r in zip(Z,A)if z==0)
 initialh=sum((A[v]&pm).bit_count()==4 for v in N)
 aa=sum(A[u]>>w&1 for u,w in combinations(range(7),2))
 choices=[(m,pack(m&pm)) for m in allm(A)if (m&e).bit_count()==1 and (m&127).bit_count()<=(2 if aa==2 else 3) and 2<=(m&pm).bit_count()<=4 and (m&sum(1<<u for u in N)).bit_count()<=(m&pm).bit_count()-2]
 def gen(uu):
  v=uv[uu];C=sorted((m,mask)for m,mask in choices if m>>v&1)
  req=[2-(A[v]>>w&1)-(A[v]&A[w]).bit_count()if w!=v else 6 for w in range(25)]
  bits=[sum(1<<i for i,(m,mask)in enumerate(C)if m>>w&1)for w in range(25)]
  cap=[(m&A[v]).bit_count()for m,_ in C];assert max(cap,default=0)<=1
  compat=[sum(1<<i for i,(a,x)in enumerate(C)if (a&m).bit_count()<=2)for m,_ in C]
  d=list(req);o=(1<<len(C))-1;bag=[];out=set();nc=0
  def pp(z):
   while z:b=z&-z;yield b.bit_length()-1;z-=b
  def perfect(S):
   if not S:return True
   k=S[0]
   return any((C[k][0]&C[g][0]).bit_count()==1 and perfect([j for j in S if j not in (k,g)])for g in S[1:])
  def pick(av):
   nonlocal nc
   if len(bag)==6:
    if any(d)or not perfect([p for p in bag if not cap[p]]):return
    nc+=1;out.add(tuple(sorted(C[k][1]for k in bag)));return
   if not av:return
   sel=-1;nt=10**9
   for w in range(25):
    if w==v:continue
    cw=d[w]
    if cw:
     n=(av&bits[w]).bit_count()
     if cw>n:return
     score=n if cw==1 else n*(n-1)//2
     if score<nt:sel=w;nt=score
   if sel<0:return
   need=d[sel];opts=list(pp(av&bits[sel]));pv=av&~bits[sel]
   for ss in combinations(opts,need):
    if need==2 and not(compat[ss[0]]>>ss[1]&1):continue
    good=True;ds=[];av2=pv
    for k in ss:
     av2&=compat[k]
     for q in pp(C[k][0]):
      ds.append(q);d[q]-=1
      if d[q]<0:good=False
      if not d[q]:av2&=~bits[q]
    if good:
     bag.extend(ss);pick(av2);del bag[-need:]
    for q in ds:d[q]+=1
  pick(o)
  return out
 if a2!=2:return None
 edges=[(i,j) for i,j in combinations(range(7),2) if A[pp[i]]>>pp[j]&1]
 e,f=tuple(pivs),next(x for x in edges if x!=tuple(pivs));oc=tuple(x for x in range(7)if x not in e+f)
 maps=normtables(e,f,oc);srev=normtables(f,e,oc)
 L,R=gen(0),gen(1);dist=set()
 rm0={s:1-bool(A[pp[s[0]]]>>pp[s[1]]&1) for s in Q}
 for a,b in product(L,R):
  bags=a+b
  rr=dict(Q);u=0
  for c in bags:
   for t in combinations(pop(c),2):rr[t]-=1
  if min(rr.values())<0:continue
  h=initialh+sum(c.bit_count()==4 for c in bags)
  if h not in (0,1,2)or sum(rr.values())+h+oldr!=12-5*a2:continue
  B=[]
  for i,j in combinations(range(7),2):
   sig=[w for w in list(kn)+list(bags)if w>>i&w>>j&1]
   if len(sig)==2 and min(w.bit_count()for w in sig)==2:B.append((i,j))
  if len(B)<2+2*h+(h if a2==1 else 0):continue
  masks=kn+list(bags);dist.add((canon(masks,maps).hex(),canon(masks,srev).hex(),h,len(B)))

 return sorted(dist)


from pathlib import Path
raw=next(k.strip() for k in reversed(Path(sys.argv[1]).read_text().splitlines()) if k.startswith('[['))
assert hashlib.sha256(raw.encode()).hexdigest()=='48672a7e569b82c8d0e4ed5975a198241a32927edea69d90cfd6481adc7a25e0'
atlas=json.loads(raw);dead={r[0]for r in atlas if not r[-1]}; assert len(dead)==49
rootdata={tuple(r[:3]):(r[3],r[-1])for r in atlas if r[0]not in dead}
xr={}
for root,(at,out) in rootdata.items():
 if at!=2:continue
 x=capsets(root); assert x and {(h,c)for a,b,h,c in x}=={(h,c)for h,c,n in out}
 xr[root]=x
assert len(xr)==129
print('Ordinary tight incoming types with two-edge target',len(xr))
from collections import defaultdict
rs=defaultdict(set)
for r,vs in xr.items():
 for f,b,h,c in vs:rs[f,h,c].add(r)
degree={r:sum(1 for f,b,h,c in vs if rs[b,h,c])for r,vs in xr.items()}
priv=[r for r,k in degree.items()if k==0];print('All-private root types',len(priv),priv)
assert len(priv)==32
for r in ((211,2,4),(211,3,5)):
 assert len(xr[r])==18 and degree[r]==0
for r in ((101,1,3),(101,2,5),(160,1,2),(160,3,5)):
 assert len(set().union(*(rs[b,h,c]for f,b,h,c in xr[r])))==79
print('PASS: both 211 roots are private against every actual tight donor; first spectrum screen leaves 79 formal rooted choices for each 101/160 root.')
