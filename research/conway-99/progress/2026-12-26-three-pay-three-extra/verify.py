from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
T=[sum(1<<v for v in a)for a in combinations(range(6),3)];P=[sum(1<<v for v in a)for a in combinations(range(6),2)];bs=int.bit_count
def roots():
 for j in range(2):
  r=7;s=56 if j==0 else 49 # 0,4,5
  G=[]
  for pm in permutations(range(6)):
   mp=lambda a:sum(1<<pm[i]for i in range(6)if a>>i&1)
   if {mp(r),mp(s)}=={r,s}:G.append([P.index(mp(a))for a in P])
  d=[6-((r>>i)&1)-((s>>i)&1)for i in range(6)]
  cap=[2-int(k&r==k)-int(k&s==k)for k in P]
  def step(v,dd):
   i=len(v)
   if i==15:
    if all(a==0 for a in dd)and all(tuple(v)<=tuple(v[k]for k in pm) for pm in G):yield v
    return
   key=P[i];a,b=[k for k in range(6)if key>>k&1]
   for z in range(min(cap[i],dd[a],dd[b])+1):
    new=dd.copy();new[a]-=z;new[b]-=z
    if any(new[k]>sum(cap[j]for j in range(i+1,15)if P[j]>>k&1)for k in range(6)):continue
    yield from step(v+[z],new)
  for v in step([],d):
   M=[r,s]+[p for a,p in zip(v,P)for _ in range(a)]
   Z=[p for a,p in zip(v,P)for _ in range(2-int(p&r==p)-int(p&s==p)-a)]
   yield M,Z

def bitset(items):
 return sum(1<<i for i in items)
def vertices(mask):
 while mask:
  b=mask&-mask;mask^=b;yield b.bit_length()-1
def source_table(M,Z):
 rows=set()
 for A in T+P:
  a=A.bit_count()
  known=bitset(i for i,r in enumerate(M)if (r&A).bit_count()>=2)
  common=bitset(i for i,r in enumerate(Z)if r&A==r)
  if known.bit_count()>7-a or common.bit_count()>a:continue
  inside=list(vertices(A));outside=list(vertices(63^A))
  for extra in combinations([i for i in range(17)if not((known>>i)&1)],7-a-known.bit_count()):
   B=known|bitset(extra)
   if B&3==3:continue
   for e in (0,1):
    if (a,e)==(3,0) and (not(B&3)or any((A&r).bit_count()<2 for i,r in enumerate(M[:2])if B>>i&1)):continue
    choices=[(common,0)]if e==0 else (
       [(common | (1<<i),0) for i,r in enumerate(Z)if (r&A).bit_count()==1]
       +[(common,1<<u)for u in outside])
    for Q,j1 in choices:
     spare=a-Q.bit_count()-int(bool(j1))
     if spare<0:continue
     N=[r for i,r in enumerate(M)if B>>i&1]+[r for i,r in enumerate(Z)if Q>>i&1]+([j1]if j1 else[])
     deg=[sum((r>>u)&1 for r in N)for u in range(6)]
     if max(deg[u]for u in inside)>4 or max(deg[u]for u in outside)>1 or sum(4-deg[u]for u in inside)>spare:continue
     bp=bitset(u for u in outside if deg[u]==0)
     if bp.bit_count()> (1 if a==3 else 0):continue
     off=bitset(i for i,r in enumerate(M) if not B>>i&1 and r&A==0)
     remain=e+1-int(B&3==0)
     if not(0<=remain<=off.bit_count())or off.bit_count()-remain!=bp.bit_count()+6*(3-a):continue
     for ind in combinations(vertices(off),remain):
      bm=off^bitset(ind)
      if bm&3==3 or (B&1 and bm&2) or (B&2 and bm&1):continue
      if any(M[i]&bp for i in vertices(bm)):continue
      rows.add((A,B,Q,bp,bm,3-a+e))
 return sorted(rows)

def neighbors(M,Z,rs):
 bad=lambda r:[bitset(i for i,h in enumerate(r)if A&~h)for A in range(64)]
 BM,BZ=bad(M),bad(Z);n=len(rs);adj=[[0]*n for _ in (0,1)];bit=[1<<i for i in range(n)]
 for i,(a,b,q,p,m,cost) in enumerate(rs):
  for j in range(i):
   A,B,Q,P,J,cost2=rs[j];aa=a&A;bb=b&B;qq=q&Q
   if BM[aa]&bb or BZ[aa]&qq:continue
   t=aa.bit_count();u=bb.bit_count()+qq.bit_count()
   if max(t,u)>2:continue
   blind=max((p&A).bit_count(),(P&a).bit_count(),(m&B).bit_count(),(J&b).bit_count())
   bw=(p&P).bit_count()+(m&J).bit_count()
   if blind>1 or bw>2:continue
   if t<=1 and u<=1 and bb.bit_count()==1:
    adj[0][i]|=bit[j];adj[0][j]|=bit[i]
   if not(blind or bw):
    adj[1][i]|=bit[j];adj[1][j]|=bit[i]
 return adj


def chart_orbits(M,Z,rs,ts):
 # Automorphisms of the 23-site named core, allowing permutations of indistinguishable negative/zero twins.
 blocks=[]
 for p in permutations(range(6)):
  pm=[bitset(p[i]for i in vertices(a)) for a in range(64)]
  if sorted(pm[k]for k in M)!=sorted(M) or sorted(pm[k]for k in Z)!=sorted(Z):continue
  blocks.append(pm)
 def key(t):
  best=None
  for pm in blocks:
   rr=sorted([rs[i]for i in t],key=lambda r:(pm[r[0]],pm[r[3]],r[5]))
   heads=tuple((pm[a],pm[p],c) for a,b,q,p,m,c in rr)
   ms=tuple(sorted((pm[h],sum((1 if b>>j&1 else 2 if m>>j&1 else 0)<<(2*i) for i,(a,b,q,p,m,c) in enumerate(rr)))for j,h in enumerate(M)))
   zs=tuple(sorted((pm[h],sum(((q>>j)&1)<<i for i,(a,b,q,p,m,c) in enumerate(rr)))for j,h in enumerate(Z)))
   k=(heads,ms,zs)
   if best is None or k<best:best=k
  return best
 out={}
 for t in ts:
  ky=key(t)
  if ky not in out:out[ky]=(t,0)
  r,n=out[ky];out[ky]=(r,n+1)
 return list(out.values())

from pathlib import Path
import json,sys,subprocess
def check():
 js=Path(__file__).with_name('check.js')
 lo,hi=map(int,sys.argv[1:])if len(sys.argv)==3 else (0,62)
 assert 0<=lo<hi<=62
 def node(mode,ix,M,Z,rs,ts=()):
  return json.loads(subprocess.check_output(['node',str(js)],input=json.dumps([mode,ix,M,Z,rs,ts]).encode()))
 n=raw=kept=n4=orbs=0
 for ix,(M,Z)in enumerate(roots()):
  if ix>=hi:break
  if ix<lo:continue
  rs=source_table(M,Z);raw+=len(rs);n+=1
  ids=node('keep',ix,M,Z,rs);assert sorted(set(ids))==ids and all(0<=i<len(rs)for i in ids)
  rs=[rs[i]for i in ids];kept+=len(rs)
  light,heavy=neighbors(M,Z,rs);adj=[a|b for a,b in zip(light,heavy)]
  ex=[]
  def cl(P,sel):
   for i in vertices(P):
    P^=1<<i;t=sel+[i]
    if len(t)==3:
     if sum(rs[h][-1]for h in t)<=2:ex.append(t)
    else:cl(P&adj[i],t)
  cl((1<<len(rs))-1,[])
  cases=chart_orbits(M,Z,rs,ex) if ex else []
  assert len(ex)==sum(w for t,w in cases)
  if cases:
   got=node('join',ix,M,Z,rs,[t for t,w in cases])
   assert got==len(cases)
  n4+=len(ex);orbs+=len(cases);print(ix,len(rs),len(ex),len(cases),flush=True)
 if lo==0 and hi==62:assert (n,raw,kept,n4,orbs)==(62,49121,18918,12778,1558)
 print('PASS',lo,hi,':',n,'charts,',raw,'named sources,',kept,'surviving,',n4,'low-cost triples,',orbs,'representatives; none survives')
if __name__=='__main__':check()
