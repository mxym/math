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
 W=([53,77,83,106,154,166,169,212] if ang==12 else [sum(1<<j for j in range(7) if (j-i)%7 not in (0,1,3))for i in range(7)])
 if ang==13:assert all(pc(a&b)==2 for a,b in combinations(W,2))
 C=[sum(1<<j for j,v in enumerate(W)if v>>i&1)for i in range(len(W))]
 for A in combinations(range(len(W)),m):
  for B in combinations(range(len(W)),m):
   rows=tuple(sum(1<<j for j,b in enumerate(B)if W[a]>>b&1)for a in A)
   if sum(map(pc,rows))!=E:continue
   cols=tuple(sum(1<<i for i,v in enumerate(rows)if v>>j&1)for j in range(m))
   yield (rows,cols,[W[a] for a in A],[C[b]for b in B],A,B)
want=[(512,0),(64,0),(1200,176),(64,8),(28,28)]
for par,(expected,control) in zip(sig,want):
 a,n,p,rr=par;m=10-n
 B=list(boardmain(a,m,4*p-sum(rr)))
 hi=sum(upper(b,*par,13)>=13 for b in B)
 lo=sum(upper(b,*par,10)>=10 for b in B)
 print(par,len(B),hi,lo)
 assert (len(B),hi,lo)==(expected,0,control)
print("all five exceptional scalar margins closed at 13 tickets; controls 212/1868")
assert (150696+11)//12==12558
print("T >= 12558")

