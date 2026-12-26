from itertools import permutations,product,combinations
from collections import defaultdict,Counter
from functools import lru_cache
def canon(n,E):
 d=[sum(i in e for e in E)for i in range(n)];D={}
 for i,x in enumerate(d):D.setdefault(x,[]).append(i)
 low=None
 for grp in product(*[permutations(D[k])for k in sorted(D)]):
  pi=sum(grp,());x=tuple(int(tuple(sorted((pi[i],pi[j])))in E)for i,j in combinations(range(n),2))
  if low is None or x<low:low=x
 return (n,tuple(e for e,v in zip(combinations(range(n),2),low)if v))
def graphs(e):
 G={1:[(2,((0,1),))]}
 for j in range(2,e+1):
  q=set()
  for n,ee in G[j-1]:
   E=set(ee)
   for p in combinations(range(n),2):
    if p not in E:q.add(canon(n,E|{p}))
   for i in range(n):q.add(canon(n+1,E|{(i,n)}))
  G[j]=sorted(q)
 allg=[(j,g)for j in G for g in G[j]]
 def rec(limit,start,grps):
  if not limit:
   n=0;E=[]
   for z in grps:
    v,e2=z;E += [(i+n,j+n)for i,j in e2];n+=v
   yield n,E;return
  for i,(j,z)in enumerate(allg[start:],start):
   if j>limit:break
   yield from rec(limit-j,i,grps+[z])
 return list(rec(e,0,[]))
import itertools as it
def ker(n,edges,odd):
 ed=set(edges);xs=[(a,b)for a,b in it.combinations(range(n),2)if (a,b)not in ed];I={};
 for k,(a,b) in enumerate(xs):I[a,b]=I[b,a]=1<<k
 rows={};nbs=[[j for j in range(n)if (min(i,j),max(i,j))in ed]for i in range(n)]
 for a,b in it.combinations(range(n),2):
  row=I.get((a,b),0)if ((odd>>a)^(odd>>b))&1 else 0
  for c in nbs[b]:row^=I.get((a,c),0)
  for c in nbs[a]:row^=I.get((c,b),0)
  while row:
   k=row.bit_length()-1
   if k not in rows:rows[k]=row;break
   row^=rows[k]
 free=[i for i in range(len(xs))if i not in rows]
 gens=[]
 for f in free:
  g=1<<f
  for k in sorted(rows):
   if (rows[k]&g).bit_count()%2:g|=1<<k
  gens.append(g)
 return xs,gens
def split(n,E):
 bs=[0]*n
 for i,j in E:bs[i]|=1<<j;bs[j]|=1<<i
 uu=(1<<n)-1;cs=[]
 while uu:
  s=uu&-uu;u=s
  while 1:
   for i in range(n):
    if (u>>i)&1:s|=bs[i]
   if s==u:break
   u=s
  pts=[i for i in range(n)if s>>i&1]
  cs.append((len(pts),tuple((pts.index(i),pts.index(j))for i,j in E if s>>i&1)))
  uu^=s
 return cs
@lru_cache(None)
def outcap(n,E):
 ed=set(E);B=[0]*n;xs=list(it.combinations(range(n),2))
 for i,j in E:B[i]|=1<<j;B[j]|=1<<i
 zs=[z for z in range(1,1<<n)if z.bit_count()<=14 and all(z>>i&1 or not((b&z).bit_count()%2)for i,b in enumerate(B))]
 if not zs:return 0,[]
 inc=[set(k for k,(i,j)in enumerate(xs)if (z>>i)&(z>>j)&1)for z in zs]
 best=999
 for d in (0,1):
  for rev in (False,True):
   w=[2]*len(xs)
   order=sorted(range(len(xs)),key=lambda k:((xs[k] in ed)^d,k if rev else -k))
   for i in order:
    w[i]=max([0]+[z.bit_count()-sum(w[j]for j in inc[k]if j!=i)for k,z in enumerate(zs)if i in inc[k]])
   assert all(sum(w[j]for j in I)>=z.bit_count()for z,I in zip(zs,inc))
   best=min(best,sum(v*(2-(ij in ed))for v,ij in zip(w,xs)))
 return best,[]
def cover(n,E,odd):
 A=[(1<<i)if odd>>i&1 else 0 for i in range(n)]
 for i,j in E:A[i]|=1<<j;A[j]|=1<<i
 C=[[],[]];cols=[(i,j)for i in range(n)for j in range(i+1,n)]
 for z in range(1,1<<n):
  if z.bit_count()>14:continue
  y=sum(1<<i for i,a in enumerate(A)if (a&z).bit_count()%2)
  if y in (0,z):C[int(y==z)].append(z)
 return C
def auto(n,E):
 B=[0]*n
 for i,j in E:B[i]|=1<<j;B[j]|=1<<i
 key=[(b.bit_count(),sorted(B[j].bit_count()for j in range(n)if b>>j&1))for b in B]
 cand=[[j for j in range(n)if key[j]==key[i]]for i in range(n)]
 order=sorted(range(n),key=lambda i:len(cand[i]));pi=[-1]*n;us=0;out=[]
 def dfs(k,us):
  if k==n:out.append(tuple(pi));return
  i=order[k]
  for j in cand[i]:
   if us>>j&1 or any(((B[i]>>s)^(B[j]>>pi[s]))&1 for s in order[:k]):continue
   pi[i]=j;dfs(k+1,us|1<<j)
 dfs(0,0);return out
ROWS={1:[(74,862),(74,870),(75,872),(75,880)],2:[(74,864),(74,872),(75,874),(75,882)],3:[(74,874),(75,876)],4:[(75,878)],5:[(75,880)],6:[(75,882)]}
def maxedges(m):
 def feasible(d):
  a,b=divmod(2*d,m);return m*a*(a-1)+2*a*b<=2*(m*(m-1)-2*d)
 return max(e for e in range(m*(27+m)//18+1)if feasible(e) and 4*e<=m*m)
@lru_cache(None)
def feasible(up,odd,V,tot,nout,hmax):
 # up is tuple of (maximum, parity) already sorted; handle remaining unprescribed outside exactly by discrete convex bound
 tab={0:0}
 for a,p in up:
  nxt={}
  for j in range(p,a+1,2):
   v=(j-6)**2
   for k,w in tab.items():
    k2=k+j;w2=w+v
    if w2>V or k2>hmax:continue
    if w2<nxt.get(k2,9999):nxt[k2]=w2
  tab=nxt
 for k,w in tab.items():
  if 0<=tot-k<=14*nout:
   a,b=divmod(tot-k,nout)
   if w+(nout-b)*(a-6)**2+b*(a-5)**2<=V:return True
 return False
def getup(n,E,odd):
 ret=cover(n,E,odd);ed=set(E);caps=[[(0 if i==j else 2-int(tuple(sorted((i,j)))in ed))for j in range(n)]for i in range(n)]
 ac=[]
 for i in range(n):
  Z=sorted(set(z^(1<<i)for row in ret for z in row if z>>i&1))
  Z=[z for z in Z if not any(u!=z and z&u==u for u in Z)]
  # minimum weight pair cover of U_i
  @lru_cache(None)
  def hit(U):
   if not U:return 0
   u=U[0];return min(caps[i][j]+hit(tuple(w for w in U if not(w>>j&1))) for j in range(n)if u>>j&1)
  assert 0 not in Z
  ac.append(min(14,hit(tuple(Z))))
 return ac
def inc_masks(n,E,odd):
 B=[0]*n
 for i,j in E:B[i]|=1<<j;B[j]|=1<<i
 return [v.bit_count()for v in B]
def mother(r):
 out=[]
 for n,E in graphs(r):
  if n==2:aut=((0,1),(1,0))
  else:aut=auto(n,E)
  done=set();hmax0=maxedges(n)*2+sum(outcap(*c)[0]for c in split(n,E));deg=inc_masks(n,E,0)
  for c in range(n+1):
   for z in it.combinations(range(n),c):
    odd=sum(1<<i for i in z)
    if odd in done:continue
    done.update(sum(1<<pi[i]for i in z)for pi in aut)
    up=getup(n,E,odd)
    caps=tuple(sorted((min(14,n-1-deg[i]+up[i]),odd>>i&1)for i in range(n)))
    lim=min(hmax0,maxedges(n)*2+sum(up))
    rows=[(e,M)for e,M in ROWS[r]if feasible(caps,0,M-24*e+936,2*e,26-n,lim)]
    if rows:yield n,E,odd,up,rows,lim
def check(r):
 stat=Counter();tot=0;by=Counter()
 for n,E,odd,ups,rows,lim in mother(r):
  xs,gg=ker(n,E,odd);tot+=1<<len(gg);stat[n,len(gg)]+=1
 print('mother',r,sum(stat.values()),tot,sorted(stat.items()),flush=True)
def enumerateH(n,E,odd,ups,rows,lim):
 ed=set(E);xs,gg=ker(n,E,odd);m=(1<<n)-1;S=[0]*n;rs=range(n)
 for i,j in E:S[i]|=1<<j;S[j]|=1<<i
 def expand(g):
  val=0
  for i,(x,y)in enumerate(xs):
   if g>>i&1:val|=1<<(n*x+y)|1<<(n*y+x)
  return val
 gg=list(map(expand,gg));hi=2*maxedges(n);M=0
 ret=cover(n,E,odd);nv=26-n
 # complete H degree sum lower: all remaining points spent their individual optimal deviation.
 from math import isqrt
 lo=min(6*n-isqrt(n*(m0-24*e+936))-sum(ups)for e,m0 in rows)
 for mask in range(1<<len(gg)):
  if mask:M^=gg[(mask&-mask).bit_length()-1]
  pc=M.bit_count()
  if not lo<=pc<=hi:continue
  a=[(M>>(n*i))&m for i in rs];d=[v.bit_count()for v in a]
  up=tuple(sorted((min(14,i+j),odd>>k&1)for k,(i,j)in enumerate(zip(d,ups))))
  r0=[(e,m0)for e,m0 in rows if feasible(up,0,m0-24*e+936,2*e,nv,lim)]
  if not r0:continue
  cap=[[0]*n for i in rs]
  ok=1
  for i,j in it.combinations(rs,2):
   v=(0 if a[i]>>j&1 else 2-(S[i]>>j&1))-(a[i]&a[j]).bit_count()
   if v<0:ok=0;break
   cap[i][j]=cap[j][i]=v
  if not ok:continue
  near=[[z for z in a0 if all(cap[i][j] for i,j in it.combinations([i for i in rs if z>>i&1],2))]for a0 in ret]
  # nonedges in S with required remaining count one must have at least one eligible mask
  if any(cap[i][j] and not any((z>>i)&(z>>j)&1 for u in near for z in u)for i,j in ed):continue
  U=[]
  for i in rs:
   Z=sorted(set(z^(1<<i)for u in near for z in u if z>>i&1))
   Z=[z for z in Z if not any(w!=z and z&w==w for w in Z)]
   @lru_cache(None)
   def hit(T):
    if not T:return 0
    return min(cap[i][j]+hit(tuple(w for w in T if not(w>>j&1)))for j in rs if T[0]>>j&1)
   U.append(min(ups[i],hit(tuple(Z))))
  up=tuple(sorted((min(14,i+j),odd>>k&1)for k,(i,j)in enumerate(zip(d,U))))
  r0=[(e,m0)for e,m0 in r0 if feasible(up,0,m0-24*e+936,2*e,nv,min(lim,pc+sum(U)))]
  if r0:yield a,near,r0

def replay():
 res=[];r0=[(73,858),(73,866),(74,860),(74,868),(75,870),(75,878)]
 assert all(m%8!=4*e%8 for e,m in r0)
 for r in range(1,7):
  count=rows=full=match=left=0
  for n,E,odd,up,params,lim in mother(r):
   count+=1;rows+=len(params)
   if n==2*r:
    match+=1
    assert r==6 and params==[(75,882)]
    continue
   full+=1<<len(ker(n,E,odd)[1])
   for _ in enumerateH(n,E,odd,up,params,lim):left+=1
  res.append((len(graphs(r)),count,rows,match,full,left))
  assert left==0
  print(r,res[-1],flush=True)
 assert [z[1]for z in res]==[0,0,1,1,31,363]
 assert [z[3]for z in res]==[0,0,0,0,0,4]
 print('PASS nonmatching active blocks completely exhausted; six isolated pairs proved impossible in text')
if __name__=='__main__':replay()
