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



import sys,json,itertools
from functools import lru_cache
from itertools import permutations
def parity(x):return x.bit_count()&1
G=[]
for a,b,c in permutations(range(1,8),3):
 if a^b==c: continue
 pp=[0]+[(a if x&1 else 0)^(b if x&2 else 0)^(c if x&4 else 0) for x in range(1,8)]
 mm=[0]+[next(i for i in range(1,8) if all(parity(i&pp[x])==parity(y&x)for x in (1,2,4))) for y in range(1,8)];G.append((pp,mm))
assert len(G)==168
@lru_cache(None)
def canon(s):
 p,m=map(int,s.split(','))
 return min((sum(1<<(pp[x+1]-1)for x in vertices(p)),sum(1<<(mm[x+1]-1)for x in vertices(m))) for pp,mm in G)
from pathlib import Path
import subprocess
# Coefficients of the named external integer functional, not used in filtering.
cost={463:14363726088,471:18818700708,911:25082088504,919:29001197880,926:21555101496,1485:25976254236,1494:26450817384}
def check():
 cum=set();src=kept=tot=nr=0
 for ix,(M,Z) in enumerate(roots()):
  if M[0]&M[1]: continue # J=0 iff the unique negative edge has no positive cap.
  rs=source_table(M,Z);src+=len(rs);nr+=1
  colors=json.loads(subprocess.check_output(['node',str(Path(__file__).with_name('check.js'))],input=json.dumps([M,Z,rs]).encode()))
  assert len(rs)==len(colors)
  rc=[(r,tuple(sorted(set(128*p+m for p,m in map(canon,cs))))) for r,cs in zip(rs,colors) if cs]
  rs=[q[0]for q in rc];colors=[q[1]for q in rc];kept+=len(rs)
  L,H=neighbors(M,Z,rs);adj=[u|v for u,v in zip(L,H)];cc=set();n=0
  for i,ai in enumerate(adj):
   for j in vertices(ai&((1<<i)-1)):
    for k in vertices(ai&adj[j]&((1<<j)-1)):
     n+=1;cc.add(tuple(sorted((colors[i],colors[j],colors[k]))))
  triples={tuple(sorted(v))for t in cc for v in itertools.product(*t)}
  cum|=triples;tot+=n
  print(ix,len(rs),n,len(triples),flush=True)
 assert nr==14 and len(cum)==30 and set(v for t in cum for v in t)==set(cost)
 prices=sorted((sum(cost[k]for k in t),t)for t in cum)
 assert prices[0]==(57473929080,(463,926,926))
 assert all(t.count(463)==0 or sum(k//128==3 for k in t)==1 for t in cum)
 assert {t for t in cum if sum(k//128==3 for k in t)>=2}=={(471,471,1485),(471,471,1494)}
 print('signatures:',sorted(cum))
 print('PASS:',nr,src,kept,tot,len(cum),'minimum',prices[0])
if __name__=='__main__':check()
