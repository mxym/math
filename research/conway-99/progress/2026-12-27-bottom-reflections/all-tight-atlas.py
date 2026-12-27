#!/usr/bin/env python3
"""Complete finite pivot-link relaxation on all 371 physical tight-board representatives."""
from collections import Counter
from itertools import combinations,product
import sys,json,hashlib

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
 L,R=gen(0),gen(1);dist=Counter()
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
  dist[h,len(B)]+=1

 return [index,*uv,a2,len(L),len(R),[[h,c,v] for (h,c),v in sorted(dist.items())]]

roots=[]
for ix,A in enumerate(AB):
 assert len(A)==25 and all((row>>j&1)==(A[j]>>i&1) and (i!=j or not(row>>j&1))for i,row in enumerate(A)for j in range(25))
 native=[(a,b)for a,b in combinations(range(7),2)if A[a]>>b&1]
 assert len(native)<=2
 for a,b in native:roots.append(capsets((ix,a,b)))
dead=sorted({r[0] for r in roots if not r[-1]})
assert len(roots)==661 and len(set(r[0]for r in roots))==353
assert dead==[8,9,13,14,15,16,17,18,19,20,31,32,41,46,49,54,56,59,61,62,67,68,71,72,73,74,120,121,194,203,204,205,206,207,208,213,266,267,268,269,290,291,292,293,328,329,330,331,332]
assert sum(len(list(r[-1]))==0 for r in roots)==52
assert sum(sum(c for _,_,c in r[-1])for r in roots)==307825
assert sum(sum((A[u]>>v)&1 for u,v in combinations(range(7),2))==1 for A in [AB[i]for i in dead])==10
print('661 rooted arrows; 353 source charts with a positive edge; exact excluded IDs',dead)
print('survivors by original positive-edge count: 18 zero-edge, 35 one-edge, 269 two-edge')
sha=hashlib.sha256(json.dumps(roots,separators=(',',':')).encode()).hexdigest()
assert sha=='48672a7e569b82c8d0e4ed5975a198241a32927edea69d90cfd6481adc7a25e0'
print('signed layout ledger SHA256',sha)
if '--json' in sys.argv:print(json.dumps(roots,separators=(',',':')))
