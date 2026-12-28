import itertools
from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
from pathlib import Path
def solutions():
 # Six used ends; leave is the alternating 6-cycle with consecutive vertices in order.
 y=list(range(9));edges=list(combinations(y,2));iv={e:i for i,e in enumerate(edges)};leave={(0,1),(2,3),(4,5)};two={(1,2),(3,4),(0,5)};avail=sum(1<<i for i,e in enumerate(edges)if e not in leave|two)
 tri=[(t,sum(1<<iv[e]for e in combinations(t,2)))for t in combinations(y,3)]
 def rec(m,ts):
  if not m:yield tuple(sorted(ts));return
  low=m&-m
  for t,v in tri:
   if v&low and v&m==v:yield from rec(m^v,ts+[t])
 out=list(rec(avail,[]));assert len(set(out))==len(out)
 calls=[]
 for h in permutations(range(6)):
  if {tuple(sorted((h[i],h[j])))for i,j in leave}!=leave or {tuple(sorted((h[i],h[j])))for i,j in two}!=two:continue
  for a in permutations(range(6,9)):calls.append((*h,*a))
 def canon(ts):return min(tuple(sorted(tuple(sorted(h[i]for i in t))for t in ts))for h in calls)
 can=sorted({canon(t)for t in out});print('literal triangle decompositions / labeled symmetries / orbits',len(out),len(calls),len(can),flush=True)
 assert (len(out),len(calls),len(can))==(18,36,2)
 return [(list(sorted(two))+list(h))for h in can]
def inv(x):
 n=len(x);t=[list(row)+[int(i==j)for j in range(n)] for i,row in enumerate(x)]
 for j in range(n):
  k=next((k for k in range(j,n)if t[k][j]%7),-1)
  if k<0:return
  t[j],t[k]=t[k],t[j];v=pow(t[j][j]%7,-1,7);t[j]=[a*v%7 for a in t[j]]
  for i in range(n):
   if i!=j and t[i][j]%7:
    v=t[i][j];t[i]=[(a-v*b)%7 for a,b in zip(t[i],t[j])]
 return tuple(tuple(r[n:])for r in t)

from functools import lru_cache
X=(0,1,2);M=7
@lru_cache(None)
def menu(I,v,c):
 q=[]
 for z in itertools.product(*v):
  a=tuple(sum(w*b for w,b in zip(row,z))%7 for row in I);base=sum(w*b for w,b in zip(a,z))
  for h in ([0]if not c else range(7)):
   if(base+c*h*h)%7==2:q.append((z,a,h))
 return q
def solve(F,exc,stat,fixed=None):
 if fixed is None:fixed={}
 n=len(F);no={tuple(sorted(u))for u in exc}
 v0=lambda i,j:((2,)if tuple(sorted((i,j)))in no else(4,))if set(F[i])&set(F[j])else((5,)if tuple(sorted((i,j)))in no else X)
 v=lambda i,j:fixed.get(tuple(sorted((i,j))),v0(i,j))
 ids=range(n);cap=0
 for k in (6,5):
  for t in itertools.combinations(ids,k):
   pairs=list(itertools.combinations(range(k),2))
   if any(len(v(t[i],t[j]))>1 for i,j in pairs):continue
   h=[[2 if a==b else v(t[a],t[b])[0]for b in range(k)]for a in range(k)];I=inv(h)
   if I is None:continue
   cap=k;break
  if cap:break
 if not cap:
  stat['conditioned']+=1
  opts=[]
  for T in itertools.combinations(ids,5):
   unknown=[(i,j)for i,j in itertools.combinations(T,2)if len(v(i,j))>1]
   if not unknown:continue
   opts.append((len(unknown),unknown))
  if not opts:
   A=[[2 if i==j else v(i,j)[0]for j in ids]for i in ids];kk=0
   for j in ids:
    z=next((z for z in range(kk,n)if A[z][j]%7),-1)
    if z<0:continue
    A[z],A[kk]=A[kk],A[z];iv=pow(A[kk][j]%7,-1,7)
    for z in range(kk+1,n):
     x=A[z][j]*iv%7;A[z]=[(q-x*h)%7 for q,h in zip(A[z],A[kk])]
    kk+=1
   return int(kk<=6)
  size,unknown=min(opts);i,j=unknown[0]
  return int(any(solve(F,exc,stat,dict(fixed)|{(i,j):(a,)}) for a in v(i,j)))
 rest=[j for j in ids if j not in t]
 for c in ([0]if k==6 else(1,3)):
  Z=[menu(I,tuple(v(i,m)for m in t),c)for i in rest];stat['models']+=1
  def rec(q):
   if not q:return True
   j=min(q,key=lambda i:len(q[i]))
   for z,a,tau in q[j]:
    stat['nodes']+=1;rem={}
    for i,oi in q.items():
     if i==j:continue
     w=v(rest[i],rest[j]);li=[r for r in oi if (sum(b*x for b,x in zip(r[0],a))+c*tau*r[2])%7 in w]
     if not li:break
     rem[i]=li
    else:
     if rec(rem):return True
   return False
  if rec(dict(enumerate(Z))):return 1
 return 0
def autos(F):
 n=len(F);a=[sum(1<<j for j in range(n)if j!=i and set(t)&set(F[j]))for i,t in enumerate(F)]
 color=[w.bit_count()for w in a]
 for k in range(n):
  val=[(color[i],tuple(sorted(color[j]for j in range(n)if a[i]>>j&1)))for i in range(n)];x={z:k for k,z in enumerate(sorted(set(val)))};v=[x[z]for z in val]
  if color==v:break
  color=v
 out=[]
 def rec(src,dst):
  if len(src)==n:
   ans=dict(zip(src,dst));out.append(tuple(ans[i]for i in range(n)));return
  candidates=[]
  for i in range(n):
   if i in src:continue
   opts=[j for j in range(n)if j not in dst and color[i]==color[j]and all(((a[i]>>u)^(a[j]>>v))&1==0 for u,v in zip(src,dst))];candidates.append((len(opts),i,opts))
  _,i,vs=min(candidates)
  for j in vs:rec(src+[i],dst+[j])
 rec([],[]);return out
def run():
 from math import comb
 import hashlib
 import argparse
 ap=argparse.ArgumentParser(description='Check all 0, 1, and 2 exceptional pair sets, optionally up to 3 or more.');ap.add_argument('--budget',type=int,default=2);ap.add_argument('--literal',action='store_true');args=ap.parse_args()
 data=[]; pairs=list(combinations(range(13),2)); index={p:i for i,p in enumerate(pairs)}
 for m,F in enumerate(solutions()):
  cs=autos(F);assert len(cs)==[3,6][m]
  assert all(sorted(p)==list(range(13))and all(bool(set(F[i])&set(F[j]))==bool(set(F[p[i]])&set(F[p[j]]))for i,j in pairs)for p in cs)
  if args.literal:cs=[list(range(13))]
  group=[[index[tuple(sorted((p[i],p[j])))]for i,j in pairs]for p in cs]
  for t in range(args.budget+1):
   ct=Counter();stat=Counter();seen=set();n=0
   for x in combinations(range(78),t):
    if x in seen:continue
    orbit={tuple(sorted(p[i]for i in x))for p in group};assert not seen&orbit and x==min(orbit);seen.update(orbit)
    ex=[pairs[i]for i in x];ans=solve(F,ex,stat);n+=1
    key=''.join(sorted('r'if set(F[i])&set(F[j])else'n'for i,j in ex))
    ct[ans,key]+=len(orbit)
   assert len(seen)==comb(78,t) and all(a==0 for a,k in ct)
   print('shape',m,'cost',t,'literal',len(seen),'orbits tested',n,'accepted',0,flush=True)
   data.extend(str((m,t,a,k,v))for (a,k),v in sorted(ct.items()))
 print('coverage SHA256',hashlib.sha256(('\n'.join(data)+'\n').encode()).hexdigest(),flush=True)
 print('PASS',flush=True)
if __name__=='__main__':run()
