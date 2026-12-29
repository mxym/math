"""4-column orthogonal binary tables and SRG necessary conditions; pure Python."""
from itertools import product, permutations, combinations
from functools import lru_cache
from math import comb
from collections import Counter
@lru_cache(None)
def syms(n):
 return [tuple(sum(((i>>j)&1)<<p[j] for j in range(n))^mask for i in range(1<<n)) for p in permutations(range(n)) for mask in range(1<<n)]
def canon(a,n):return min(tuple(a[i]for i in t)for t in syms(n))
def extend(a,n):
 # choose the positive counts for one additional balanced, orthogonal column. Existing pair conditions persist.
 s=sum(a);l=len(a);v=[0]*l;target=[s//2]+[s//4]*n
 subs=[[0]+[j+1 for j in range(n)if i>>j&1]for i in range(l)];bounds=[[0]*(n+1)for _ in range(l+1)]
 for i in reversed(range(l)):
  bounds[i]=bounds[i+1].copy()
  for j in subs[i]:bounds[i][j]+=a[i]
 def rec(i):
  if any(x<0 or x>u for x,u in zip(target,bounds[i])):return
  if i==l:yield tuple(x-y for x,y in zip(a,v))+tuple(v);return
  for y in range(a[i]+1):
   v[i]=y
   for j in subs[i]:target[j]-=y
   yield from rec(i+1)
   for j in subs[i]:target[j]+=y
 yield from rec(0)
def arrays(s,m):
 S={(s//2,s//2)}
 for n in range(1,m):
  A=[b for a in sorted(S)for b in extend(a,n)]
  if n+1==m:return A
  S={canon(b,n+1)for b in A}
@lru_cache(None)
def required(r,b,allow):
 # r same-sign copies at one label. b is an upper bound on the opposite Hamming-ball size. d need help from the opposite double, so their mutual codegree allowance is reduced.
 if r==0:return 0
 for d in range((r if allow else 0)+1):
  if b<(2 if d==r else 4):continue
  x,y=divmod(4*r-2*d,b)
  if (b-y)*comb(x,2)+y*comb(x+1,2)<=2*comb(r,2)-comb(d,2):return d
 return 999
@lru_cache(None)
def stars(side,n,k):
 ret=[]
 for S in combinations(range(len(side)),k):
  if all(2*sum(side[i]>>j&1 for i in S)==k for j in range(n)):ret.append(sum(1<<i for i in S))
 return ret
def bip(P,N,n,b):
 # two opposite doubles, joined iff b. Only a relaxation of real adjacency on the singles.
 m=(1<<n)-1;pc=Counter(P);nc=Counter(N);dp_all=stars(tuple(P),n,8-2*b);dn_all=stars(tuple(N),n,8-2*b)
 for dp in dp_all:
  for dn in dn_all:
   lo=[4-2*(dn>>j&1)for j in range(len(N))];hi=[v+nc[N[j]^m]for j,v in enumerate(lo)]
   rows=[]
   for i,x in enumerate(P):
    l=4-2*(dp>>i&1);u=l+pc[x^m];can=[j for j,y in enumerate(N)if (x^y).bit_count()<=1];rr=[]
    for k in range(l,min(u,len(can))+1):
     for I in combinations(can,k):
      S=sum(1<<j for j in I)
      if (S&dn).bit_count()<=2-b*(dp>>i&1):rr.append(S)
    if not rr:break
    rows.append(rr)
   if len(rows)!=len(P):continue
   ids=sorted(range(len(P)),key=lambda i:len(rows[i]));track=[];cnt=[0]*len(N);paid=[0]*len(N)
   def go(k):
    if k==len(P):return True
    i=ids[k];pa=dp>>i&1;rem=len(P)-k-1
    for S in rows[i]:
     if any((R&S).bit_count()>2-pa*pb for R,pb in track):continue
     a=[S>>j&1 for j in range(len(N))];z=[v+w for v,w in zip(cnt,a)];w=[v+pa*x for v,x in zip(paid,a)]
     if any(zj>u or zj+rem<l or wj>2-b*(dn>>j&1) for j,(zj,wj,u,l)in enumerate(zip(z,w,hi,lo))):continue
     track.append((S,pa));cnt[:]=z;paid[:]=w
     if go(k+1):return True
     track.pop();cnt[:]=[v-x for v,x in zip(cnt,a)];paid[:]=[v-pa*x for v,x in zip(paid,a)]
    return False
   if go(0):return True
 return False
def test(a,t,b,n):
 lim=1<<n;A={i:v for i,v in enumerate(a)if v};rad={i:tuple(j for j in A if (i^j).bit_count()<=1)for i in A};sz={i:sum(A[j]for j in rad[i])for i in A};keys=sorted(A,key=lambda i:(sz[i],-A[i]));q={};num=bad=0
 goals={0:14,1:11,2:10};goal=goals[t];pt=(8-2*b if t==2 else 0);nt=(8-2*b if t else 0)
 def rec(ii,have,rest):
  nonlocal num,bad
  if have>goal or have+rest<goal:return
  pmin=nmin=0
  for i,p in q.items():
   pmax=sum(q.get(j,A[j]) for j in rad[i]);nmax=sum(A[j]-q.get(j,0)for j in rad[i]);pmin+=required(p,nmax,t==2);nmin+=required(A[i]-p,pmax,t>0)
  if pmin>pt or nmin>nt:return
  if ii==len(keys):
   num+=1
   if t!=2:bad+=1;return
   P=[i for i in sorted(A)for _ in range(q[i])];N=[i for i in sorted(A)for _ in range(A[i]-q[i])];bad+=int(bip(P,N,n,b));return
  i=keys[ii]
  for u in range(A[i]+1):q[i]=u;rec(ii+1,have+u,rest-A[i])
  del q[i]
 rec(0,0,sum(a));return num,bad

def check():
 for t,b in ((0,0),(1,0),(2,1),(2,0)):
  s=28-4*t;A=arrays(s,4);v=[test(a,t,b,4)for a in A];tot=(len(A),sum(w[0]for w in v),sum(w[1]for w in v));target={(0,0):(168,0,0),(1,0):(146,0,0),(2,1):(48,48,0),(2,0):(48,1488,0)}[t,b];print('s,t,b; arrays, colorings, unresolved:',s,t,b,tot,flush=True);assert tot==target
if __name__=='__main__':check()
