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

def clique(rs,adj,limit=3):
 # The two true heavy edges are 01 and 23, all other pairings light.
 # Search every assignment of costs in 0..2; do not depend on symmetry in this order.
 heavy=lambda i,j:(i^1)==j and max(i,j)<4
 pools=[bitset(i for i,r in enumerate(rs) if r[-1]==c)for c in (0,1,2)]
 def search(todo):
  if not todo:return True
  if any(p==0 for j,p in todo):return False
  todo=sorted(todo,key=lambda v:v[1].bit_count())
  j,c=todo[0]
  for i in vertices(c):
   further=[(h,p&adj[int(heavy(j,h))][i])for h,p in todo[1:]]
   if search(further):return True
  return False
 for c in product(range(3),repeat=5):
  if sum(c)<=limit and search([(j,pools[k])for j,k in enumerate(c)]):return c
 return None
if __name__=='__main__':
 charts=list(roots());assert len(charts)==62 and sum(M[0]&M[1]==0 for M,Z in charts)==14
 total=0;mx=0
 for im,(M,Z)in enumerate(charts):
  rs=source_table(M,Z);adj=neighbors(M,Z,rs);got=clique(rs,adj)
  print(im,len(rs),got,flush=True);assert got is None
  total+=len(rs);mx=max(mx,len(rs))
 print('PASS:',total,'named rows, largest table',mx,'; all 62 exclude cost at most three.')
