from itertools import combinations,product,permutations,combinations_with_replacement
from collections import Counter
from functools import lru_cache
import numpy as np
def rr(n,r):
 for piv in combinations(range(n),r):
  free=[(i,j) for i,a in enumerate(piv) for j in range(a+1,n) if j not in piv]
  for u in range(1<<len(free)):
   rows=[1<<v for v in piv]
   for b,(i,j) in enumerate(free):
    if u>>b&1:rows[i]|=1<<j
   yield tuple(rows)
def crref(ww):
 ws=list(ww);k=0
 for i in range(8):
  h=next((h for h in range(k,len(ws)) if ws[h]>>i&1),None)
  if h is None:continue
  ws[k],ws[h]=ws[h],ws[k]
  for j in range(len(ws)):
   if j!=k and ws[j]>>i&1:ws[j]^=ws[k]
  k+=1
 return tuple(ws[:k])
def coord(f):
 x=[f>>(2*k)&3 for k in range(4)];x.append(x[0]^x[1]^x[2]^x[3]);return x
def fore(p):
 return [sum(coord(f)[p[k]]<<(2*k) for k in range(4)) for f in range(256)]
def ss(r):
 u=1<<r;return [(c%u,c//u,(c%u)^(c//u)) for c in range(u*u)]
def Nall(r):
 words=np.array(ss(r),dtype=np.int16);B=np.array([[(a&b).bit_count()%2 for b in range(1<<r)] for a in range(1<<r)],dtype=np.int8)
 D=B[words[:,None,:,None],words[None,:,None,:]]
 z=D.sum((2,3))==4;i=D.sum(3)==0;j=D.sum(2)==0
 D+=2*(z[:,:,None,None]&i[:,:,:,None]&j[:,:,None,:])
 return D
def allowed5(t,D,r):
 ids=[w[0]+(w[1]<<r) for w in t]
 fixed=D[:,ids].sum(axis=1)
 ww=np.array([[2 if i==j else 4 for j in range(3)] for i in range(3)])
 return list(np.where(((fixed<=ww)&(fixed%2==0)).all(axis=(1,2)))[0])
def initial(ts,D,r,verbose=False):
 R=1<<r;ws=ss(r);W=(lambda i,j:2 if i==j else 4)
 masks=[sum(1<<c for c in range(1,R) if not ((c&x).bit_count()%2 or (c&y).bit_count()%2)) for x,y,_ in ws]
 H=sum(16<<(5*i) for i in range(45)); bias=sum((15-W((i%9)//3,i%3))<<(5*i) for i in range(45))
 pp=Counter()
 for ti,(canon,t) in enumerate(ts):
  fixed=[w[0]+(w[1]<<r) for w in t]; tab=D[:,fixed,:,:];aw=sorted(map(int,allowed5(t,D,r)))
  costs={u:sum(int(v)<<(5*i) for i,v in enumerate(tab[u].reshape(-1))) for u in aw}
  bins=[[] for _ in range(R*R)]
  for i,y in enumerate(aw):
   for x in aw[:i+1]:
    kk=costs[x]+costs[y]
    if (kk+bias)&H:continue
    bins[x^y].append((y,x,kk,masks[x]&masks[y]))
  for ai,a in enumerate(aw):
   for bi in range(ai,len(aw)):
    b=aw[bi];ab=costs[a]+costs[b];tm=masks[a]&masks[b]
    if (ab+bias)&H:continue
    for c in aw[bi:]:
     score=ab+costs[c]+bias
     if score&H:continue
     mask=tm&masks[c]
     for y,x,kk,hyp in bins[a^b^c]:
      if y>a:break
      if mask&hyp or (score+kk)&H:continue
      yield ti,tuple(sorted((y,x,a,b,c))),tuple(fixed)
  if verbose and (ti+1)%250==0:print('targets',ti+1,flush=True)
from math import gcd
U=np.kron(np.eye(5,dtype=np.int64),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
def positive_definite(R):
 a=R.tolist();d=1
 while a:
  z=a[0][0]
  if z<=0:return False
  a=[[(z*a[i][j]-a[i][0]*a[0][j])//d for j in range(1,len(a))] for i in range(1,len(a))]
  d=z
 return True
def inertia(R):
 a=R.tolist();out=[0,0,0]
 while a:
  n=len(a)
  i=next((i for i in range(n) if a[i][i]),None)
  if i is None:
   pair=next(((i,j) for i in range(n) for j in range(i) if a[i][j]),None)
   if pair is None:out[1]+=n;break
   i,j=pair
   for k in range(n):a[i][k]+=a[j][k]
   for k in range(n):a[k][i]+=a[k][j]
  z=a[i][i];out[2 if z>0 else 0]+=1;ri=[k for k in range(n) if k!=i]
  a=[[abs(z)*a[k][l]-(1 if z>0 else -1)*a[k][i]*a[l][i] for l in ri] for k in ri]
  g=gcd(*(v for row in a for v in row))
  if g>1:a=[[v//g for v in row] for row in a]
 return tuple(out)
def dirleak(N):
 dirs=[set() for _ in range(5)]
 for a,b,t in product(range(5),range(5),range(3)):
  rows=tuple(s for s in range(3) if N[a,b,s,t]%2)
  if rows:dirs[a].add(rows)
 return sum(min(2,len(z)) for z in dirs)-min(2,len(set.union(*dirs)))
permwords=[sum(1<<(3*(3*h+p[h])) for h in range(3)) for p in permutations(range(3))]
permrows=[tuple(2 if j==p[i] else 0 for i,j in product(range(3),repeat=2)) for p in permutations(range(3))]
@lru_cache(None)
def permitted(cap):
 acc=0
 for j,x in enumerate(permwords):
  if all((m:=(cap>>(3*k))&7)>0 for k in range(9) if x>>(3*k)&1):acc|=1<<j
 return acc
@lru_cache(None)
def permopts(m):return tuple(j for j in range(6) if m>>j&1)
def gfills(u,v,D,callback,retall=False):
 W=[2 if a==b else 4 for a,b in product(range(3),repeat=2)]
 N=D[np.array(u)[:,None],np.array(v)[None,:],:,:]
 unknown=[(i,j) for i,j in product(range(5),repeat=2) if not N[i,j].any()]
 if unknown:
  w=np.array(W).reshape(3,3)
  R=(w-N.sum(axis=1))//2;C=(w-N.sum(axis=0))//2
  assert R.min()>=0 and C.min()>=0
  rr=[sum(int(t)<<(3*i) for i,t in enumerate(x.flatten())) for x in R]
  cc=[sum(int(t)<<(3*i) for i,t in enumerate(x.flatten())) for x in C]
 def rec(unk):
  if not unk:
   return callback(N)
  h=None;m=127
  for x in unk:
   i,j=x;vv=permitted(rr[i])&permitted(cc[j])
   if not vv:return False
   if vv.bit_count()<m.bit_count():h=x;m=vv
  i,j=h;ll=tuple(z for z in unk if z!=h)
  for p in permopts(m):
   N[i,j]=np.reshape(permrows[p],(3,3));rr[i]-=permwords[p];cc[j]-=permwords[p]
   got=rec(ll)
   rr[i]+=permwords[p];cc[j]+=permwords[p]
   if got and not retall:return True
  return False
 return rec(unknown)
def tdual(r):
 R=1<<r; pp=[]
 W=ss(r)
 for pi in permutations(range(3)):
  rw=[]
  for f in range(256):
   o=coord(f);q=[]
   for x in o:
    a=x&1;b=x>>1;v=[a,b,a^b];q.append(v[pi[0]]+2*v[pi[1]])
   rw.append(q)
  for p in permutations(range(5)):
   pp.append((pi,tuple(sum(rw[f][p[k]]<<(2*k) for k in range(4)) for f in range(256))))
 universe=set(rr(8,r));res=[]
 while universe:
  g=universe.pop();orb={crref([s[x] for x in g]) for pi,s in pp};canon=min(orb)
  universe.difference_update(orb)
  pos={0:0}
  for h,y in enumerate(canon):
   pos.update({z^y:n^(1<<h) for z,n in list(pos.items())})
  words=[];o=[coord(y) for y in canon]
  for k in range(5):
   a=sum(((o[h][k]&1)>0)<<h for h in range(r));b=sum(((o[h][k]&2)>0)<<h for h in range(r));words.append((a,b,a^b))
  maps=set()
  for pi,s in pp:
   if not all(s[y] in pos for y in canon):continue
   cc=[pos[s[y]] for y in canon];inv=[0]
   for T in cc:inv.extend([x^T for x in inv])
   trans=tuple(inv[w[pi[0]]]+R*inv[w[pi[1]]] for w in W)
   if trans!=tuple(range(R*R)):maps.add(trans)
  res.append((canon,tuple(words),list(maps),len(orb)))
 return sorted(res,key=lambda v:v[0])
Rcontrast=np.kron(np.vstack([np.eye(4,dtype=np.int64),-np.ones((1,4),dtype=np.int64)]),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
Mt=Rcontrast.T@Rcontrast
def allcols(n):
 col=[]
 for b,t in product(range(5),range(3)):
  hits=[]
  for a in range(5):
   xs=[h for h in range(3) if n[3*a+h,3*b+t]%2]
   if xs:hits.append((a,*xs))
  if not hits:continue
  ss=[]
  for tt in product([1,-1],repeat=len(hits)-1):
   v=np.zeros(15,dtype=np.int64)
   for (a,x,y),s in zip(hits,(1,*tt)):v[3*a+x]=s;v[3*a+y]=-s
   if not np.any(v.reshape(5,3).sum(0)):ss.append(Rcontrast.T@v)
  if not ss:return None
  col.append(np.array(ss,dtype=np.int64))
 return col
def envelope(n,itertrack=False):
 A=allcols(n);B=allcols(n.T)
 if A is None or B is None:return False,'column',None
 ex=lambda A:sum((v.T@v for v in A),np.zeros((8,8),dtype=np.int64))
 av=ex(A);bv=ex(B)
 xs=(n.T@Rcontrast).T@(n.T@Rcontrast)
 ys=(n@Rcontrast).T@(n@Rcontrast)
 k=2*Rcontrast.T@n@Rcontrast
 for lo,hi,sgn in [(1,3,1),(-2,-1,1),(-4,3,-1)]:
  off=-(lo+hi)*k
  Q=sgn*np.block([[xs+4*lo*hi*Mt,off],[off.T,ys+4*lo*hi*Mt]])
  en=np.zeros_like(Q)
  if sgn==1:
   en[:8,:8]=av;en[8:,8:]=bv
  else:
   # Sum of a single forced column on the lower side, ignoring other terms.
   en[:8,:8]=-sum((v.T@v for v in A if len(v)==1),np.zeros((8,8),dtype=np.int64))
   en[8:,8:]=-sum((v.T@v for v in B if len(v)==1),np.zeros((8,8),dtype=np.int64))
  h=Q+en
  if inertia(h)[0]:return False,(lo,hi),None
 return True,'no violation',None

def signCov(n):
 def exactsets(M):
  A=allcols(M);Delta=[];cnt=1
  for cols in A:
   vv=[v.reshape(-1,1)@v.reshape(1,-1) for v in cols];Delta.append(vv);cnt*=len(vv)
  return [sum(c,np.zeros((8,8),dtype=np.int64)) for c in product(*Delta)]
 A=exactsets(n);B=exactsets(n.T)
 xs=(n.T@Rcontrast).T@(n.T@Rcontrast);ys=(n@Rcontrast).T@(n@Rcontrast)
 k=2*Rcontrast.T@n@Rcontrast
 gaps=[(1,3,1),(-2,-1,1),(-4,3,-1)]
 res=[];stat=Counter()
 for i,a in enumerate(A):
  for j,b in enumerate(B):
   for l,h,s in gaps:
    Q=s*np.block([[xs+a+4*l*h*Mt,-(l+h)*k],[-(l+h)*k.T,ys+b+4*l*h*Mt]])
    if inertia(Q)[0]:break
   else:res.append((i,j));continue
   stat[(l,h)]+=1
 print('sign choices',len(A),len(B),stat,'kept',len(res),res[:10],flush=True)
 return res

def checkthree(r=3):
 cs=tdual(r);ts=[(m[0],m[1]) for m in cs];D=Nall(r);count=Counter()
 print('unsigned charts', len(cs),'RREF coverage',sum(c[3] for c in cs),flush=True)
 for k,u,v in initial(ts,D,r):
  if any(tuple(sorted(p[t] for t in u))<u for p in cs[k][2]):continue
  count['input']+=1
  def cb(N):
   count['fill']+=1;n=N.transpose(0,2,1,3).reshape(15,15).astype(np.int64)
   g=(n.T@U).T@(n.T@U);Q=36*U.T@U-g
   if positive_definite(Q):g3=0
   else:
    neg,g3,_=inertia(Q)
    if neg:return False
   count['upper']+=1
   ok,reason,_=envelope(n)
   if not ok:return False
   count['envelope']+=1
   print('hard',k,u,v,'blocks',n.tolist(),flush=True)
   rem=signCov(n)
   count['remaining']+=len(rem)
   return False
  gfills(u,v,D,cb,True)
 print('rank',r,count,flush=True)
 return count
if __name__=='__main__':checkthree()
