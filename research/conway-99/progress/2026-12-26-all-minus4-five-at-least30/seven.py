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
 zs=[z for z in range(1,1<<n)if z.bit_count()<=7 and all(z>>i&1 or not((b&z).bit_count()%2)for i,b in enumerate(B))]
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
  if z.bit_count()>7:continue
  y=sum(1<<i for i,a in enumerate(A)if (a&z).bit_count()%2)
  if y in (0,z):C[int(y==z)].append(z)
 return C
@lru_cache(None)
def masks(n,Et,odd):
 E=list(Et);ret=cover(n,E,odd);g=odd.bit_count()
 caps=[2*(int(i!=j))-int((min(i,j),max(i,j))in E)for i in range(n)for j in range(n)]
 # maximum external occupancy per point ignoring intercomponent resources: pay witness j from bound codegrees,
 # use intersection or small covers, each distinct outside mask counts once; unknown internal B can only reduce this.
 ups=[]
 for i in range(n):
  pp=[]
  for ep,row in enumerate(ret):
   az=[z^(1<<i) for z in row if ((z>>i)&1)and z.bit_count()<=6+ep]
   if not az:pp.append(0);continue
   mask=(1<<n)-1 ^(1<<i)
   for z in az:mask&=z
   cost=99
   if mask:cost=min(caps[i*n+j]for j in range(n)if mask>>j&1)
   else:
    for j,k in it.combinations([j for j in range(n)if j!=i],2):
     w=(1<<j)|(1<<k)
     if caps[i*n+j]+caps[i*n+k]<cost and all(z&w for z in az):cost=caps[i*n+j]+caps[i*n+k]
   pp.append(min(cost,(4-g if ep else 25-n+g)))
  ups.append(min(6+(odd>>i&1),sum(pp)))
 return tuple(ups)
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
def mothers():
 for n,E in graphs(7):
  f=sum(outcap(*c)[0]for c in split(n,E));nmax=n*(27+n)//18
  if f+2*nmax<6*n:continue
  autos=auto(n,E);done=set()
  for c in range(5):
   for z in it.combinations(range(n),c):
    odd=sum(1<<i for i in z)
    if odd in done:continue
    done.update(sum(1<<pi[i]for i in z)for pi in autos)
    ups=masks(n,tuple(E),odd)
    if sum(ups)+2*nmax<6*n+c or any(ups[i]+n-1-sum(i in e for e in E)<6+(odd>>i&1) for i in range(n)):continue
    yield n,E,odd,ups
def first(n,E,odd,ups):
 ed=set(E);xs,gg=ker(n,E,odd);need=[6+(odd>>i&1)-ups[i] for i in range(n)]
 # block rows of the symmetric binary c-neighbor matrix, in n little-endian n-bit fields
 m=(1<<n)-1
 def expand(g):
  val=0
  for i,(x,y)in enumerate(xs):
   if g>>i&1:val|=1<<(n*x+y)|1<<(n*y+x)
  return val
 gg=list(map(expand,gg));lo=sum(need);hi=2*(n*(27+n)//18);M=0;raw=0;near=0;rs=range(n)
 for mask in range(1<<len(gg)):
  if mask:M ^= gg[(mask&-mask).bit_length()-1]
  pop=M.bit_count()
  if not lo<=pop<=hi:continue
  a=[(M>>(n*i))&m for i in rs]
  d=[v.bit_count()for v in a]
  if any(not (need[i]<=d[i]<=6+(odd>>i&1))for i in rs):continue
  raw+=1
  cc={};ok=True
  for i,j in it.combinations(rs,2):
   c=(a[i]&a[j]).bit_count();cmax=0 if (a[i]>>j)&1 else 2-((i,j)in ed)
   if c>cmax:ok=False;break
   cc[i,j]=cmax-c
  if not ok:continue
  near+=1
  yield a,cc
if __name__=='__main__':
 G=graphs(7);print('mother',len(G),Counter(n for n,E in G),flush=True)
 cases=raw=inner=0;by=Counter()
 for n,E,odd,ups in mothers():
  cases+=1;by[n]+=1;num=1<<len(ker(n,E,odd)[1]);raw+=num
  for a,caps in first(n,E,odd,ups):
   inner+=1;print('unexpected inner',n,E,odd,a,flush=True)
 print(cases,by,raw,inner,flush=True)
 assert cases==66 and raw==2209466 and inner==0
