from itertools import combinations,combinations_with_replacement,permutations
from functools import lru_cache
def pc(x):return x.bit_count()
def inner(mask):return [i for i in range(mask.bit_length()) if mask>>i&1]
def upper(board,ang,n,p,rr,target,expo=False):
 rows,cols,RS,CS,RX,CX=board;m=len(rows)
 ks=tuple(sorted((4-r for r in rr if r!=4)))
 if not ks:return rr.count(4)*(n-4)
 base=rr.count(4)*(n-4)
 cof=[pc(x) for x in rows+cols]
 domains={}
 for k in set(ks):
  pool=[]
  for S in combinations(range(m),k):
   for T in combinations(range(m),k):
    if any(sum((rows[s]>>t)&1 for t in T)>1 for s in S) or any(sum((rows[s]>>t)&1 for s in S)>1 for t in T):continue
    if any(pc(RS[a]&RS[b])>=2 for a,b in combinations(S,2)) or any(pc(CS[a]&CS[b])>=2 for a,b in combinations(T,2)):continue # this positive p needs an extra witness
    bits=sum(1<<i for i in S)+sum(1<<(m+j) for j in T)
    if k==1:
     s=S[0];t=T[0]; z=int(bool(rows[s]&(1<<t)))
     w=max(0,min(3,m-1,pc(rows[s])-z,pc(cols[t])-z))
    elif k==2:
     s0,s1=S;t0,t1=T
     w=int(bool(cols[t0]&cols[t1]&~sum(1<<v for v in S)) and bool(rows[s0]&rows[s1]&~sum(1<<v for v in T)))
    else:w=0
    pool.append((w,bits))
  domains[k]=sorted(pool,reverse=True)
 # exact upper: a model at target must occur in one enumerated projection.
 def recur(j,left,chosen,val,start):
  if j==len(ks):return val if val>=target else -1
  k=ks[j]; dom=domains[k]
  if any(not domains[q]for q in ks):return -1
  for i in range(start,len(dom)):
   w,mask=dom[i]
   if val+w+sum((min(w,domains[q][0][0])if q==k else domains[q][0][0])for q in ks[j+1:])<target:break
   hits=inner(mask)
   if any(left[x]==0 for x in hits):continue
   if any(pc(old&mask)+max(0,(4-pc(old)//2)+(4-k)-n)>2 for old in chosen):continue
   ok=True
   for a,b in combinations(hits,2):
    cnt=sum((old>>a&1)*(old>>b&1)for old in chosen)
    if b<m:cnt+=pc(RS[a]&RS[b])
    elif a>=m:cnt+=pc(CS[a-m]&CS[b-m])
    else:cnt+=(rows[a]>>(b-m))&1 # adjacent -> only one outside witness
    if cnt>=2:ok=False;break
   if not ok:continue
   ll=left.copy()
   for x in hits:ll[x]-=1
   if any(q>len(ks)-j-1 for q in ll):continue
   ans=recur(j+1,ll,chosen+[mask],val+w,i if j+1<len(ks) and ks[j+1]==k else 0)
   if ans>=target:return ans
  return -1
 return recur(0,cof,[],base,0)
sig=[(12,5,7,(2,2,2,2,3,3,3)),(12,5,7,(2,2,2,3,3,3,3)),(12,6,6,(2,3,3,3,3,3)),(12,7,5,(2,4,4,4,4)),(13,6,7,(3,3,3,3,3,3,3))]
def boardmain(ang,m,E):
 W=(U if ang==12 else [sum(1<<j for j in range(7) if (j-i)%7 not in (0,1,3))for i in range(7)])
 if ang==13:assert all(pc(a&b)==2 for a,b in combinations(W,2))
 C=[sum(1<<j for j,v in enumerate(W)if v>>i&1)for i in range(len(W))]
 for A in combinations(range(len(W)),m):
  for B in combinations(range(len(W)),m):
   rows=tuple(sum(1<<j for j,b in enumerate(B)if W[a]>>b&1)for a in A)
   if sum(map(pc,rows))!=E:continue
   cols=tuple(sum(1<<i for i,v in enumerate(rows)if v>>j&1)for j in range(m))
   yield (rows,cols,[W[a] for a in A],[C[b]for b in B],A,B)

from itertools import combinations,permutations
def pc(x):return x.bit_count()
M=[a for a in range(256)if pc(a)==4]
s4=list(permutations(range(4)))
qq=[]
for p in s4:
 for t in s4:
  v=p+tuple(i+4 for i in t)
  qq.append({a:sum(1<<v[j]for j in range(8)if a>>j&1) for a in M})
uses=[(1<<a)|(1<<b)for a,b in combinations(range(8),2)]
mps={a:[k for k,q in enumerate(uses)if a&q==q]for a in M}
stage=[(15,)]
for k in range(7):
 seen=set()
 for w in stage:
  cs=[sum(x>>j&1 for x in w)for j in range(8)];cp=[sum(x&z==z for x in w)for z in uses]
  for a in M:
   if any(pc(a&x)>2 for x in w):continue
   if any(cs[j]+(a>>j&1)>4 or cs[j]+(a>>j&1)+6-k<4 for j in range(8))or any(cp[t]>=2 for t in mps[a]):continue
   q=tuple(sorted(w+(a,)))
   if q in seen:continue
   for p in qq:seen.add(tuple(sorted(p[x] for x in q)))
 reps=[]
 for q in sorted(seen):
  if q not in seen:continue
  reps.append(q)
  for p in qq:seen.discard(tuple(sorted(p[x] for x in q)))
 stage=reps
 print(k+2,len(stage),flush=True)

assert len(stage)==7
spec=[(416,96,768,96),(464,80,1040,80),(464,80,1040,80),(488,72,1176,72),(488,72,1176,72),(512,64,1088,64),(512,64,1200,64)]
for U,lengths in zip(stage,spec):
 found=[]
 for par in sig[:4]:
  a,n,p,rr=par;m=10-n
  B=list(boardmain(a,m,4*p-sum(rr)))
  hi=sum(upper(b,*par,13)>=13 for b in B)
  assert hi==0
  found.append(len(B))
 assert tuple(found)==lengths
 print(U,found,"none at thirteen")
print("PASS all 7 normalized abstract links, without any unique physical 016 premise")

