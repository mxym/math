from itertools import product,combinations
from collections import Counter
from math import comb
def bm(n,m):
 q,r=divmod(m, n);return (n-r)*comb(q,2)+r*comb(q+1,2)
def cheap(m,N=43):return 6*comb(m,2)-bm(N,17*m)
G3=((0,0,0),); I3=[[2*(1+(i==j))for j in range(3)] for i in range(3)]
def inn(t,w):return sum(t[i]*w[j]*I3[i][j] for i in range(3)for j in range(3))%7
def exclude(m,D):
 stop=True
 k=m-3
 assert D<bm(2,m) # absence of a zero triangle is impossible
 assert D<3*(m-4) or (D==3*(m-4) and m-4>=5) # a zero quartet is impossible
 # Each H11 nonedge debt is >=1. A true ten/nine pack has clique number 3.
 T=lambda k:bm(3,k)
 slist=[]
 for a in product(range(7),repeat=3):
  S=sum(a)
  if not 1<=S<=D-(k-1)-T(k):continue
  t=tuple(6-x for x in a); n=(3-inn(t,t))%7
  for z in product(range(7),repeat=2):
   if (z[0]*z[0]+z[1]*z[1])%7==n:slist.append((a,z))
 slist.sort(key=lambda x:(sum(x[0]),x))
 S=[sum(s[0])for s in slist];n=len(S)
 def dot(i,j):
  a,z=slist[i];b,w=slist[j];return (inn(tuple(6-x for x in a),tuple(6-x for x in b))+z[0]*w[0]+z[1]*w[1])%7
 # only small prefixes have a chance; cache a row lazily
 from functools import lru_cache
 @lru_cache(None)
 def cost(i,j):
  return 6-dot(i,j)
 def h(u,v):
  if u<0 and v<0:return 0
  if v<0:u,v=v,u
  if u<0:return slist[v][0][u+3]
  return cost(u,v)
 base=(-3,-2,-1);stats=Counter();out=[]
 def rec(sel,eligible,spent,need):
  stats[len(sel)]+=1
  if need==0:
   out.append(tuple(sel));return bool(stop)
  # eligible repeats allowed. cost to prefix exact, remaining independent cost >=T(need).
  if not eligible:return
  if spent+need*min(v for i,v in eligible)+T(need)>D:return
  # lex order after the first canonical point. The branch below uses a remaining bag that can contain the point itself.
  for j,(i,increment) in enumerate(eligible):
   old=base+sel
   zero=[x for x in old if h(x,i)==0]
   if any(h(x,y)==h(x,z)==h(y,z)==0 for x,y,z in combinations(zero,3)):continue
   ss=spent+increment
   if ss+T(need-1)+(need-1)>D:continue
   if need==1:
    if rec(sel+(i,),[],ss,0):return True
    continue
   rest=[]
   for b,q in eligible[j:]:
    q+=cost(i,b)
    if ss+q+(need-2)+T(need-1)<=D:rest.append((b,q))
   if rec(sel+(i,),rest,ss,need-1):return True
 for i,(a,z) in enumerate(slist):
  s=sum(a)
  if s*k+T(k)>D:break
  if tuple(sorted(a))!=a:continue
  if any(slist[j][0]==a for j in range(i)):continue
  elig=[(j,S[j]+cost(i,j)) for j in range(n) if S[j]>=s and s+S[j]+cost(i,j)+(k-2)*s+T(k-1)<=D]
  if rec((i,),elig,s,k-1) and stop:break
 assert not out;print('PASS projected lower deficit',m,D+1,'fully scanned',sum(stats.values()),'prefixes')
for m,D in [(5,1),(6,4),(7,7),(8,11),(9,15),(10,18)]:exclude(m,D)


from itertools import combinations
from collections import Counter
from math import comb
V=[sum(1<<i for i in X)for X in combinations(range(8),4)]
A=[[j for j in range(i+1,len(V))if (V[i]&V[j]).bit_count()<=2]for i in range(len(V))]
N=[sum(1<<j for j in a)for a in A]
W=Counter();D=Counter();reps={};keys=set()
def cap(n):
 for k,d in [(8,12),(7,8),(6,5),(5,2),(4,0),(3,0),(2,0),(1,0)]:
  q,r=divmod(17*k,n);m=(n-r)*comb(q,2)+r*comb(q+1,2)
  if d<=6*comb(k,2)-m:return k
 return 0
def rec(l,mask):
 k=len(l)
 if k<5:
  while mask:
   b=mask&-mask;mask-=b;v=b.bit_length()-1;rec(l+[v],mask&N[v])
  return
 rows=[V[i]for i in l];C=[sum(1<<i for i,r in enumerate(rows)if r>>j&1) for j in range(8)];h=[u.bit_count()for u in C]
 if min(h)<2 or max(h)>4:return
 if any((a&b).bit_count()>2 for a,b in combinations(C,2)):return
 u=h.count(2)
 if u not in(4,5):return
 cost=tuple(sorted(u-sum((h[j]-2)for j in range(8)if row>>j&1)for row in rows))
 keys.add(tuple(sorted(C)));W[u,cost]+=1
 total=sum(cap(43-i)for i in cost)
 tup=u,total
 D[tup]+=1;reps[tup]=(rows,C,cost)
# Fix first block (row) using S8, remaining rows unordered. Overcoverage allowed; all physical patterns have an image containing this block.
rec([0],N[0])
from itertools import permutations
def pp(n):
 return [[sum(1<<p[i] for i in range(n)if a>>i&1)for a in range(1<<n)]for p in permutations(range(n))]
pm=pp(5); reps=[]
while keys:
 k=next(iter(keys));a={tuple(sorted(f[x]for x in k))for f in pm}; keys-=a;reps.append(min(a))
print('rooted 5x8 signatures',len(reps),flush=True)
costbounds={1:0,2:0,3:0,4:0,5:2,6:5,7:8,8:12}
def ccap(w,n):
 if w<13 or n<4:return 0
 def e(x,m):
  q,r=divmod(x,m);return (m-r)*comb(q,2)+r*comb(q+1,2)
 return max(m for m,D in costbounds.items()if e(13*m,w)+e(4*m,n)+D<=6*comb(m,2))
from functools import cache
@cache
def byc(C):
 R=[sum(1<<j for j,x in enumerate(C)if x>>i&1)for i in range(5)]
 P=list(combinations(range(6),2));pb=[2 if y==5 else 2-(R[x]&R[y]).bit_count() for x,y in P]
 high=[(q,[j for j,(a,b) in enumerate(P)if q>>a&1 and q>>b&1])for q in range(64)if q.bit_count()>=3]
 high=[(q,ids)for q,ids in high if all(pb[j]for j in ids)]
 out=set()
 def rec(k,rem,H):
  # pair-only and single cells now forced at terminal; stopping early includes the possibility of no more triples.
  S=[10-sum(rem[j]for j,e in enumerate(P)if i in e)-sum((q>>i)&1 for q in H)for i in range(6)]
  W=81-sum(S)-sum(rem)-len(H)
  if min(S)>=0 and W>=0:out.add((W,tuple(S[:5])))
  for i in range(k,len(high)):
   q,ij=high[i]
   if all(rem[j]for j in ij):
    nr=rem[:]
    for j in ij:nr[j]-=1
    rec(i+1,nr,H+[q])
 rec(0,pb,[])
 return sorted({(sum(ccap(w,v)for v in s),tuple(sorted(ccap(w,v)for v in s)),w)for w,s in out}),len(out)
from functools import cache
assert len(reps)==11
maxima=[];profiles=[]
for C in sorted(reps):
 out,n=byc(C);maxima.append(out[-1][0]);profiles.append(n)
 assert max(max(a[1])for a in out)<=8
 print('PASS 5x8 trace',C,n,'full outside occupancy profiles; total at most',out[-1][0])
assert sorted(maxima)==[29]+[30]*10
assert sorted(profiles)==[4,4,8,8,8,11,14,15,15,16,16]
print('PASS actual joint maximum bound 30 per rooted 018; oriented graph-wide 270*N018')

