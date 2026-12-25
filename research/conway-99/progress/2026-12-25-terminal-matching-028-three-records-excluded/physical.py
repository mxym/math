from fields import *
from edge import domains,ends
def compositions(n,K,cap):
 if n<0:return
 if K==0:
  if n==0:yield ()
  return
 for i in range(max(0,n-sum(cap[1:])),min(cap[0],n)+1):
  for r in compositions(n-i,K-1,cap[1:]):yield (i,)+r
def hpop(M,v):
 # cell column (c vector, e mask, sf=+1/-1/0, t=exterior height else -1, core k)
 F=Counter(v);N=tuple(sorted(F));NN=tuple(F[g]for g in N);zero=M[0]-20
 for n4 in range(2):
  for j4 in ([None] if not n4 else [j for j,(idx,ep)in enumerate(N)if idx==14]):
   z=[u-int(j4==j)for j,u in enumerate(NN)];n3=4-3*n4;sg=tuple([zero]+z)
   for h3 in compositions(n3,len(sg),sg):
    a=[sum(h for h,(idx,ep)in zip(h3[1:],N)if cells[idx][i]<0)for i in range(3)]
    need=[2-n4-n3+x for x in a]
    if min(need)<0:continue
    # find partitions of p2 count in six ext positive categories (7 is the shore).
    opt=[(i,M[i])for i in range(1,7)if M[i]]
    for pp in alls(tuple(opt),tuple(need),sum(need)):
     if [sum(t*cells[j][i]for(j,cap),t in zip(opt,pp))for i in range(3)]!=need:continue
     C={(cells[7],0,1,-1,0):4,(cells[7],0,-1,-1,0):4,(cells[0],0,1,-1,1):10,(cells[0],0,-1,-1,1):10}
     for (j,n),p in zip(opt,pp):
      C[cells[j],0,0,2,0]=p;C[cells[j],0,0,1,0]=n-p
     for k,((j,e),n,h)in enumerate(zip(N,NN,h3[1:])):
      C[cells[j],e,0,2,0]=n-h-int(j4==k);C[cells[j],e,0,3,0]=h;C[cells[j],e,0,4,0]=int(j4==k)
     n1=26-n4;v1=n1-sum(n-p for (_,n),p in zip(opt,pp))
     if v1<0 or v1+h3[0]>zero:continue
     C[cells[0],0,0,1,0]=v1;C[cells[0],0,0,2,0]=zero-v1-h3[0];C[cells[0],0,0,3,0]=h3[0]
     yield [(a,n)for a,n in C.items()if n]
def dom():
 for i,(R,M) in enumerate(domains()):
  if i not in (7,13,21,50):continue
  for n,v in enumerate(ends(M)):
   for z,q in enumerate(hpop(M,v)):yield i,n,z,q
def stuff(C):
 F=[a for a,n in C];cnt=[n for a,n in C];m=len(F)
 cs=[a[0]for a in F];ep=[a[1]for a in F];s=[a[2]for a in F];t=[a[3]for a in F];k=[a[4]for a in F]
 x=[tuple(c+t[i]-2 if not s[i]else 0 for c in v)for i,v in enumerate(cs)]
 b=[ [tuple(a-(s[i]==side) for a in v)for i,v in enumerate(x)]for side in(1,-1)]
 def allowed(i,j):
  return ok(cs[i],cs[j]) and not any(B[i][h]==B[j][h]==1 for B in b for h in range(3)) and not any(cs[i][h]==cs[j][h]==-1 and not(ep[i]&ep[j]&(1<<h))for h in range(3)) and not(s[i] and s[i]==s[j] and not(k[i]and k[j]))
 return F,cnt,m,cs,ep,s,t,k,x,b,allowed
@lru_cache(None)
def maxedge(n,m):
 def f(n,k):
  q,r=divmod(k,n);return n*comb(q,2)+r*q
 return max(k for k in range(n*m+1)if f(n,k)<=2*comb(m,2)and f(m,k)<=2*comb(n,2))
def mixing(C):
 F,cnt,m,cs,ep,s,t,k,x,b,al=stuff(C);eq=[];le=[];terms=[];ubs=[]
 def row(i,r,v,l=False):
  a=le if l else eq
  a.append((i,list(r),v))
 for i in range(m):
  n=cnt[i];row(i,[1]*m,14*n)
  for a in range(3):
   p=cs[i][a];f=[c[a]for c in cs];row(i,f,(2-4*p)*n)
   if p==-1:row(i,[z<0 for z in f],n*bool(ep[i]&(1<<a)))
   if p==1:row(i,[z<0 for z in f],2*n)
   if p==0:row(i,[(z<0)+2*bool(e&(1<<a))for z,e in zip(f,ep)],3*n,True)
   for bb in b:
    row(i,[c[a]for c in bb],(-6-4*bb[i][a])*n)
    if bb[i][a]==0:row(i,[c[a]>0 for c in bb],n,True)
  row(i,[q==1 for q in s],n*(t[i]if not s[i]else k[i]+4*(s[i]<0)))
  row(i,[q==-1 for q in s],n*(t[i]if not s[i]else k[i]+4*(s[i]>0)))
 for i in range(m):
  for j in range(i,m):
   if not al(i,j):continue
   n,a=cnt[i],cnt[j];u=comb(n,2)if i==j else maxedge(n,a)
   if s[i]and s[i]==s[j]:u=min(u,n//2 if i==j else min(n,a))
   if u:terms.append((i,j));ubs.append(u)
 rows=eq+le;B=[r[2]for r in rows]+ubs
 return rows,len(eq),terms,B
def starinput(C):
 F,cnt,m,cs,ep,s,t,k,x,b,al=stuff(C);tau=[x[j][0]-cs[j][0]for j in range(m)];out=[m]
 for i in range(m):
  rows=[]
  def E(row,u,l=None):rows.append((int(u if l is None else l),int(u),list(row)))
  E([1]*m,14)
  for a in range(3):
   f=[q[a]for q in cs];E(f,2-4*f[i])
   if f[i]<0:E([v<0 for v in f],bool(ep[i]&(1<<a)))
   if f[i]>0:E([v<0 for v in f],2)
   if f[i]==0:E([(v<0)+2*bool(e&(1<<a))for v,e in zip(f,ep)],3,0)
   if any(bb[i][a]>=0 for bb in b):E([v[a]>0 for v in x],0 if x[i][a]>0 else 1,0)
  E([q==1 for q in s],t[i]if not s[i]else k[i]+4*(s[i]<0))
  E([q==-1 for q in s],t[i]if not s[i]else k[i]+4*(s[i]>0))
  E(tau,-3*(t[i]if not s[i]else k[i]))
  terms=[]
  for j in range(m):
   if not al(i,j):continue
   u=min(14,cnt[j]-(i==j))
   if s[i]and s[i]==s[j]:u=min(u,1)
   if u:terms.append((u,j))
  terms.sort();out.extend((len(terms),len(rows)))
  for l,u,r in rows:out.extend((l,u))
  for u,j in terms:out.extend([j,u]+[int(row[j])for l,h,row in rows])
 return ' '.join(map(str,out))+'\n'
def starrows(C):
 F,cnt,m,*_=stuff(C);R=[]
 for i in range(m):R.append((0,i,i,cnt[i]))
 for i,j in combinations(range(m),2):R.append((1,i,j,0))
 skip=max(range(m),key=lambda j:cnt[j])
 for i,j in combinations_with_replacement([q for q in range(m)if q!=skip],2):R.append((2,i,j,2*cnt[i]*cnt[j]+12*(i==j)*cnt[i]))
 for h in range(3):
  for i,j in combinations_with_replacement([q for q in range(m)if F[q][0][h]==-1],2):
   n=cnt[i]*cnt[j]if i!=j else comb(cnt[i],2)
   if n:R.append((3+h,i,j,n*(1+(bool(F[i][1]&(1<<h))!=bool(F[j][1]&(1<<h))))))
 return R
