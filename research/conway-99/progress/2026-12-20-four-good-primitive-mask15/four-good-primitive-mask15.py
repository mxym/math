"""Four-good contact mask: complete two-stage search over a half-open interval of canonical primitive bases. Python 3.10+, NumPy, no time or node limit."""
import numpy as np, itertools as it, math, sys
P=list(it.permutations(range(3)));I=P[0]
def inv(p):return tuple(p.index(j) for j in range(3))
def mul(a,b):return tuple(a[b[i]] for i in range(3))
ip=[P.index(inv(a)) for a in P];mm=np.array([[P.index(mul(a,b)) for b in P] for a in P])
def core(t):
 W=np.zeros((18,18),int);U=((0,0,0),(0,t[0],t[1]),(0,t[2],t[3]))
 def e(i,j):W[i,j]=W[j,i]=1
 for i in range(6):
  for a,b in it.combinations(range(3),2):e(3*i+a,3*i+b)
 for i in range(3):
  for j in range(3):
   for a in range(3):e(3*i+a,9+3*j+P[U[i][j]][a])
 K=12*np.eye(18,dtype=int)+2-W-W@W
 return W,K

MASK=int(sys.argv[1]);goods=[(i,j) for i,j in it.product(range(3),repeat=2) if MASK>>(3*i+j)&1]
gi={g:6+i for i,g in enumerate(goods)};sz=3*(6+len(goods))
ect=[(i,j) for i in range(len(goods)) for j in range(i) if goods[i][0]!=goods[j][0] and goods[i][1]!=goods[j][1]]
absE=[frozenset(set(range(3))-{i}) for i in range(3)]+[frozenset(set(range(3,6))-{3+i}) for i in range(3)]+[frozenset((i,3+j))for i,j in goods]
grids=[p for p in it.combinations(range(6,len(absE)),3) if len(set().union(*(absE[i] for i in p)))==6]
def outer(t):
 U=((0,0,0),(0,t[0],t[1]),(0,t[2],t[3]))
 outs=[]
 for trans in (False,True):
  V=tuple(tuple(ip[U[j][i]] for j in range(3)) for i in range(3)) if trans else U
  for r,c in it.product(P,repeat=2):
   ff={(c[j],r[i]) if trans else (r[i],c[j]) for i,j in goods}
   if ff!=set(goods):continue
   a=tuple(mm[mm[mm[ip[V[r[0]][c[j]]],V[r[i]][c[j]]],ip[V[r[i]][c[0]]]],V[r[0]][c[0]]] for i,j in ((1,1),(1,2),(2,1),(2,2)))
   outs.append(min(tuple(mm[mm[h,x],ip[h]] for x in a) for h in range(6)))
 return min(outs)
fixbase=sorted({outer(t) for t in it.product(range(6),repeat=4) if core(t)[1].min()>=0})
def data(t):
 M=np.array(((0,0,0),(0,t[0],t[1]),(0,t[2],t[3])))
 base=np.zeros((sz,sz),dtype=np.uint8)
 def e(a,b):base[a,b]=base[b,a]=1
 for i in range(sz//3):
  for a,b in it.combinations(range(3),2):e(3*i+a,3*i+b)
 for i,j in it.product(range(3),repeat=2):
  for k,z in enumerate(P[M[i,j]]):
   e(3*i+k,9+3*j+z)
   if (i,j) in gi:
    g=3*gi[i,j]+k;e(3*i+k,g);e(9+3*j+z,g)
 Q=np.array(list(it.product(range(6),repeat=len(ect))))
 W=np.broadcast_to(base,(len(Q),sz,sz)).copy()
 for j,(i,k) in enumerate(ect):
  v=np.asarray(P)[Q[:,j]]
  for a in range(3):
   # unknown edge i to k
   x=18+3*i+a;y=18+3*k+v[:,a]
   W[np.arange(len(Q)),x,y]=1;W[np.arange(len(Q)),y,x]=1
 K=12*np.eye(sz,dtype=np.int8)+2-W.astype(np.int8)-(W@W).astype(np.int8)
 good=(K>=0).all(axis=(1,2))
 for fiber in grids:
  ix=[3*i+j for i in fiber for j in range(3)]
  V=W[:,ix][:,:,ix];good&=np.all((V@V+V)==(2+2*np.eye(9,dtype=np.uint8))[None,:,:],axis=(1,2))
 labels0=[p for p in it.combinations(range(18),2) if K[0,p[0],p[1]]>0]
 def groups(p):
  F={v//3 for v in p}
  return [gi[i,j] for i,j in goods if i not in F and j+3 not in F]
 groups0=[list(it.product(*(range(3*z,3*z+3) for z in groups(p)))) for p in labels0]
 return W,K,good,labels0,groups0

def columns(t):
 W,K,ok,lp,gr=data(t)
 words=[p+s for p,g in zip(lp,gr) for s in g]
 words=[w for w in words if all(sum(x//3 in l for x in w)==1 for l in grids)]
 C=np.zeros((len(words),sz),np.uint8)
 for i,w in enumerate(words):C[i,list(w)]=1
 pairs=[(i,i) for i in range(sz)]+list(it.combinations(range(sz),2))
 pid={p:i for i,p in enumerate(pairs)}
 target=K[:,[i for i,j in pairs],[j for i,j in pairs]]
 can=np.broadcast_to(ok[:,None],(len(W),len(words))).copy()
 for j,w in enumerate(words):
  idx=[pid[p] for p in it.combinations(w,2)]
  can[:,j]&=(target[:,idx]>0).all(axis=1)
 ids=np.where(ok)[0]
 for ix in range(0,len(ids),32):
  js=ids[ix:ix+32];can[js]&=(W[js]@C.T+C.T[None,:,:]<=2).all(axis=1)
 return K,ids,words,pairs,target,can
def prepcols(ws,pairs):
 pid={p:i for i,p in enumerate(pairs)};L=[0]*len(pairs);dind=[];orig=[]
 for j,w in enumerate(ws):
  ss=[(i,i)for i in w]+list(it.combinations(w,2))
  rr=[pid[p] for p in ss]
  for _ in range(2 if len(w)==2 else 1):
   k=len(dind);dind.append(rr);orig.append(j)
   for i in rr:L[i]|=1<<k
 return L,dind,orig
def getbits(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a^=b

def exact(L,di,og,allowed,r,cap,clash,star=None,targetb=None):
 alive=sum(1<<k for k,j in enumerate(og) if allowed[j]
           and (k==0 or og[k-1]!=j or cap[j]>=2))
 nodes=0
 picked=[]
 def rec(free,need,used=0):
  nonlocal nodes
  nodes+=1
  while True:
   force=ban=0;best=None;domain=None
   for i,h in enumerate(need):
    pool=free&L[i];z=pool.bit_count()
    if z<h or h<0:return False
    if h==0:ban|=pool
    elif z==h:force|=pool
    elif best is None or math.comb(z,h)<best:
     best=math.comb(z,h);domain=(pool,h)
   if force&ban:return False
   if force or ban:
    for j in getbits(force):
     if clash[j]&force:return False
     ban|=clash[j]
    used|=force
    free&=~(force|ban)
    for j in getbits(force):
     for i in di[j]:need[i]-=1
    continue
   if domain is None:
    if star is not None and not checkstar(used,star,targetb):return False
    picked[:]=[og[j] for j in getbits(used)];return True
   pool,h=domain
   for selected in it.combinations(getbits(pool),h):
    nxt=need.copy()
    for j in selected:
     for i in di[j]:nxt[i]-=1
    taken=sum(1<<j for j in selected);banned=pool
    if any(clash[j]&taken for j in selected):continue
    for j in selected:banned|=clash[j]
    if rec(free&~banned,nxt,used|taken):return True
   return False
 return rec(alive,list(map(int,r))),nodes,picked

def bitids(f):return int.from_bytes(np.packbits(f,bitorder="little").tobytes(),"little")
def rowcover(allowed, constraints):
 def rec(free,req):
  must=forbid=0;best=None
  for t,(need,g) in enumerate(req):
   w=free&g;m=w.bit_count()
   if need<0 or need>m:return False
   if need==0:forbid|=w
   elif need==m:must|=w
   elif best is None or math.comb(m,need)<best[0]:best=(math.comb(m,need),w,need)
  if must&forbid:return False
  if must or forbid:return rec(free&~(must|forbid),[(v-(g&must).bit_count(),g) for v,g in req])
  if best is None:return True
  _,bits,k=best
  for ii in it.combinations(getbits(bits),k):
   m=sum(1<<j for j in ii)
   if rec(free&~bits,[(v-(g&m).bit_count(),g) for v,g in req]):return True
  return False
 return rec(allowed,constraints)
def checkstar(used,star,b):
 todo=[]
 for i in getbits(used):
  cand=star[i]&used
  if cand.bit_count()<b[i][0] or any(h and (cand&q).bit_count()<h for h,q in b[i][1]):return False
  todo.append(((cand.bit_count()-b[i][0]),i,cand))
 for _,i,cand in sorted(todo):
  if not rowcover(cand,b[i][1]+[(b[i][0],cand)]):return False
 return symmetric(used,star,b)
def symmetric(used,star,b):
 xs=list(getbits(used));M=len(xs); edge=[]
 for i,x in enumerate(xs):
  for j,y in enumerate(xs[:i]):
   if (star[x]>>y)&1:edge.append((i,j))
 grp=[[]for x in xs];eg=[0]*len(xs)
 for p,(i,j) in enumerate(edge):
  grp[i].append((p,xs[j]));grp[j].append((p,xs[i]));eg[i]|=1<<p;eg[j]|=1<<p
 req=[]
 for i,x in enumerate(xs):
  req.append((b[x][0],eg[i]))
  for h,mask in b[x][1]:
   pool=sum(1<<p for p,y in grp[i] if mask>>y&1)
   req.append((h,pool))
 # Fast exact necessary parity span before binary rowcover.
 basis={}
 for h,mask in req:
  bit=h&1
  while mask:
   p=mask.bit_length()
   if p not in basis:basis[p]=(mask,bit);break
   m,v=basis[p];mask^=m;bit^=v
  if not mask and bit:return False
 return rowcover((1<<len(edge))-1,req)
def mkstar(W,C,og):
 W1=W.astype(int)+np.eye(len(W),dtype=int)
 CC=C[og];cap=2-W1@CC.T;n=len(CC)
 subc=CC@CC.T;ban=(cap.T==0).astype(np.uint8)@CC.T
 poss=(subc<=1)&(ban==0)&(ban.T==0)&(~np.eye(n,dtype=bool))
 pp=[bitids(row) for row in poss];cs=[bitids(col) for col in CC.T]
 b=[(14-int(CC[i].sum()),[(int(h),cs[j]) for j,h in enumerate(cap[:,i]) if h>0]) for i in range(n)]
 return pp,b
def sample(k,t):
 K,ids,words,pairs,tar,can=columns(t);W=data(t)[0];L,di,og=prepcols(words,pairs)
 C=np.zeros((len(words),sz),dtype=np.uint8)
 for i,w in enumerate(words):C[i,list(w)]=1
 CC=C[og];clash=[bitids(q) for q in CC@CC.T>=3]
 # The point may clash with itself; in a simple-instance search only OTHER copies conflict.
 clash=[x&~(1<<j) for j,x in enumerate(clash)]
 ct=[0,0,0];nn=0
 for p in ids:
  cap=[int(K[p,w[0],w[1]]) if len(w)==2 else 1 for w in words]
  a,n,v=exact(L,di,og,can[p],tar[p],cap,clash);ct[0]+=1
  if a:
   ct[1]+=1;ss,b=mkstar(W[p],C,og);ok,ll,pts=exact(L,di,og,can[p],tar[p],cap,clash,ss,b);nn+=ll
   if ok:
    print('survivor',k,p,len(pts),flush=True);ct[2]+=1
 print('counts',k,ct,nn,flush=True)
 return ct


if __name__=='__main__':
 lo,hi=map(int,sys.argv[2:4]);assert 0<=lo<hi<=len(fixbase)
 total=np.zeros(3,dtype=np.int64)
 for k in range(lo,hi):total+=sample(k,fixbase[k])
 print("TOTAL",total,flush=True)
 if MASK==15 and lo==0 and hi==39:assert list(total)==[1014,6,0]
