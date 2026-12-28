import itertools,collections,runpy
from functools import lru_cache
from pathlib import Path
X=(0,1,2,5)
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

def check(F,rows):
 pairs=[p for p in itertools.combinations(range(len(F)),2)if not set(F[p[0]])&set(F[p[1]])];stat=collections.Counter()
 def try_except(k,menu,cond):
  if not menu:
   assert not solve(F,[],stat,cond),('unexpected',cond);return
  if k==len(pairs):
   assert len(menu)==1 and solve(F,[],stat,cond);return
  for w in X:try_except(k+1,[v for v in menu if v[k]==w],dict(cond)|{pairs[k]:(w,)})
 try_except(0,rows,{})
 return dict(stat)
