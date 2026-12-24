"""Exact K2,6 obstruction for native high roots at a rank-42 Hoffman host. Python 3 standard library only."""
from itertools import product,combinations
from functools import cache
V=list(product(range(3),repeat=2));dirs=((1,0),(0,1),(1,1),(1,2));sq=lambda a,b:sum(x*y for x,y in zip(a,b))%3
def bal(t):return (int(t)+1)%3-1
def gen():
 for t in product((-1,0,1),repeat=4):
  m=[]
  for v in V:
   c=sum((10 if d==0 else 7)if sq(u,v)==0 else((12 if d==0 else 15)+bal(sq(u,v))*3*d)//2 for u,d in zip(dirs,t))-22
   if c%3 or c<0:break
   m.append(c//3)
  else:yield t,tuple(m)

def permGL():
 pp=[]
 for a,b,c,d in product(range(3),repeat=4):
  if (a*d-b*c)%3:
   for x,y in V:pp.append(tuple(V.index(((a*u+b*v+x)%3,(c*u+d*v+y)%3))for u,v in V))
 return pp
def rev(mask,P):return sum(1<<i for i,j in enumerate(P)if mask>>j&1)


from collections import Counter,defaultdict
from operator import add
from itertools import chain
@cache
def mvlookup():
 D=defaultdict(list)
 for ct,mv in gen():D[tuple(x%3 for x in mv)].append((ct,mv))
 return D
def full(h):
 M=Counter();missing=sum(1<<i for i in h);I=[i for i in range(9)if i not in h];pp=[p for p in permGL()if rev(missing,p)==missing]
 raw=[(22-x-y,x,y)for x in range(23)for y in range(23-x)if(x-y)%3==0]
 col=lambda j,s:tuple(s[(t+sq(V[j],v))%3]for v in V for t in range(3))
 raws=[[col(j,x)for x in raw]for j in h];sub=tuple((a,b,c)for a,b,c in ((i,i+1,i+2)for i in range(0,27,3)))
 res=lambda w:tuple(chain.from_iterable(((w[a]%3,(w[b]-w[a])%9,(w[c]-w[a])%9)for a,b,c in sub)))
 L=defaultdict(list)
 for u in raws[-2]:
  for v in raws[-1]:
   w=tuple(map(add,u,v));L[res(w)].append(w)
 for m in range(512):
  if m&missing or min(rev(m,p)for p in pp)!=m:continue
  base=tuple(map(sum,zip(*(col(j,(6,8,8)if m>>j&1 else(12,5,5))for j in I))))
  for u in raws[0]:
   z=tuple(map(add,u,base))
   for v in L.get(res(tuple(-c for c in z)),()):
    w=tuple(map(add,v,z))
    for ct,mv in mvlookup().get(tuple((22-w[a]//3)%3 for a,b,c in sub),()):
     weights=tuple((w[j]-3*(22-mv[j//3]))//9 for j in range(27))
     if min(weights)<0:continue
     points=[(v,t)for j,v in enumerate(V)for t in range(3)for _ in range(weights[3*j+t])]
     rows=tuple(tuple(bal(sq(u,v)+t)for v,t in points)for u in V)
     assert len(points)==22
     if any(sum(a*b for a,b in zip(rows[i],rows[j]))not in (-8,-5,-2,1,4)for i,j in combinations(I,2)):continue
     M[m.bit_count()]+=1;yield m,missing,ct,rows
 assert sum(M.values())=={(0,1,2):2713,(0,1,3):3808}[h]
 print("affine tables",h,sum(M.values()),flush=True)
def joins(rows,missing):
 dom=[]
 for i,r in enumerate(rows):
  if missing>>i&1:continue
  a,b=[sum(1<<j for j,d in enumerate(r)if d==s)for s in(1,-1)]
  n0=a.bit_count();assert n0 in (5,8) and b.bit_count()==n0;zz=[k for k in range(22)if not((a|b)>>k&1)]
  D=[(a|v,b|v)for T in combinations(zz,8-n0)for v in [sum(1<<t for t in T)]]
  dom.append(D)
 dom.sort(key=len)
 def admit(u,v):
  a,b=u;x,y=v
  return (a&x).bit_count()in (0,3)and(b&y).bit_count()in(0,3)and(a&y).bit_count()in(1,4)and(b&x).bit_count()in(1,4)
 def dfs(D):
  if not D:return True
  if not D[0]:return False
  for u in D[0]:
   E=[tuple(v for v in q if admit(u,v))for q in D[1:]]
   if all(E)and dfs(sorted(E,key=len)):return True
  return False
 return dfs(dom)
def exactsols(R,miss,limit=10**7):
 idx=[i for i in range(9)if not miss>>i&1];R=[R[i]for i in idx];mm=len(R)
 bins=defaultdict(list)
 for j in range(22):bins[tuple(int(x)for x in [r[j]for r in R])].append(j)
 C=tuple(tuple(v)for v in bins.values())
 ori=[(sum(1<<j for j,v in enumerate(r)if v==1),sum(1<<j for j,v in enumerate(r)if v==-1))for r in R]
 def fixture(U,i,C):
  if i==mm:yield tuple(U);return
  a,b=ori[i];wt=8-a.bit_count()
  ps=[q for q in C if not((a|b)>>q[0]&1)]
  def rec(q,rem,lst):
   if q==len(ps):
    if not rem:yield lst
    return
   for k in range(max(0,rem-sum(len(p)for p in ps[q+1:])),min(rem,len(ps[q]))+1):yield from rec(q+1,rem-k,lst+(k,))
  for sh in rec(0,wt,()):
   v=sum(1<<y for q,k in zip(ps,sh)for y in q[:k]);u=a|v;w=b|v
   if any((x&u).bit_count()not in(0,3) or(y&w).bit_count()not in(0,3)or(x&w).bit_count()not in(1,4)or(y&u).bit_count()not in(1,4)for x,y in U):continue
   P=tuple(z for q,k in zip(ps,sh)for z in (q[:k],q[k:])if z)+tuple(q for q in C if (a|b)>>q[0]&1)
   yield from fixture(U+[(u,w)],i+1,P)
 yield from fixture([],0,C)

# Each tuple (R+, R-) denotes coefficients +1 and -1. The one gap-30 price has two 3s instead.
Q=list(combinations(range(22),2));qi={a:j for j,a in enumerate(Q)}
Q4=[(sum(1<<j for j in v),tuple(qi[p]for p in combinations(v,2)),v)for v in combinations(range(22),4)]
P24=[
([459,475],[455,539,548,549,555,561,568,572,590]),
([437,497],[435,546,550,556,559,561,575,577,584]),
([322,372],[370,543,548,558,560,570,573,580,583]),
([322,372],[373,538,543,559,560,567,570,575,587]),
([322,394],[325,538,544,558,575,576,577,579,587]),
([278,350],[537,539,541,544,564,565,568,573,583]),
([278,394],[273,537,539,553,568,576,577,580,583]),
([278,372],[275,539,545,546,560,567,571,575,583]),
([437,475],[428,537,539,548,558,561,568,571,586]),
([415,475],[420,538,546,549,558,561,576,579,589]),
([459,475],[452,538,539,549,556,561,578,579,585]),
([415,519],[518,537,555,560,563,568,569,570,588])]
prices=[{170:3,181:3,232:-1,243:1,244:-1,249:1,250:-1}]+[{**dict.fromkeys([60,61,78]+pos,1),**dict.fromkeys(neg,-1)}for pos,neg in P24]
def atlas(sets):
 n=len(sets);u=tuple(s[k]for k in range(2)for s in sets);K=len(u);pe=list(combinations(range(K),2))
 g=[(8 if t>=3 else 1)-t for i,j in pe for t in [(u[i]&u[j]).bit_count()]]
 rhs=[2]*len(Q)+[0,42]+[0]*22+[14]*K+[4*(not(z>>x&1))for z in u for x in range(22)]+g
 scores=[sum(v*rhs[j]for j,v in pr.items())for pr in prices];C=Counter();lo=Counter();hi=Counter();accepted=set(range(len(prices)));nc=0
 for P,Q2,ps in Q4:
  nu=[(z&P).bit_count()for z in u];du=[nu[i]-nu[n+i]for i in range(n)]
  opt=[tuple((a,b)for a in (range(1)if nu[i]else range(2))for b in(range(1)if nu[n+i]else range(2)))for i in range(n)]
  for e in set(du[0]+3*(a-b)for a,b in opt[0]):
   op=[tuple((a,b)for a,b in o if d+3*(a-b)==e)for o,d in zip(opt,du)]
   if not all(op):continue
   for v0 in product(*op):
    v=tuple(z[k]for k in range(2)for z in v0)
    ii=tuple(h for h,(i,j)in enumerate(pe)if v[i]and v[j])
    if any(not g[h]for h in ii):continue
    R={x:1 for x in Q2};r=len(Q);R[r]=e;R[r+1]=e*e;r+=2
    for x in ps:R[r+x]=e
    r+=22
    for i,b in enumerate(v):
     if b:R[r+i]=1
    r+=K
    for i,b in enumerate(v):
     if b:
      for x in ps:R[r+22*i+x]=1
    r+=22*K
    for h in ii:R[r+h]=1;C[h]+=1
    nc+=1
    for j,w in R.items():
     if w>0:hi[j]+=w
     else:lo[j]+=w
    for j in tuple(accepted):
     if sum(w*R.get(i,0)for i,w in prices[j].items())<0:accepted.remove(j)
 if any(lo[j]>w or hi[j]<w for j,w in enumerate(rhs)):return 'row'
 for j in sorted(accepted,key=lambda j:scores[j]):
  if scores[j]<0: return -scores[j]
 raise ValueError(("unclosed",nc,len(C)))
def check():
 for h in ((0,1,2),(0,1,3)):
  n=0;classes=Counter()
  for m,miss,ct,R in full(h):
   if not joins(R,miss):continue
   assert m==0 and not any(ct);n+=1
   for W in exactsols(R,miss):classes[atlas(W)]+=1
  assert n=={(0,1,2):12,(0,1,3):3}[h]
  assert classes==({30:9,24:11,16:1,'row':72}if h==(0,1,2)else{'row':18}),classes
  print("physical cuts",h,n,classes,flush=True)
if __name__=='__main__':check()
