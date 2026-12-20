"""Exact three-good matching chart replay. Python 3.10+ and NumPy.
Usage: python3 row-replay.py 84 BASE CHART [BASE CHART ...]
"""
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

from functools import lru_cache
from collections import Counter
# A layer is fixed by the color-fiber i of the unique cap contact: the other two sites belong to rows j,k of the three disjoint good grids.
def groups(t):
 return sorted(goods)
def layer(W,K,h,limit=1):
 i,j=goods[h];X=[x for x in range(3)if x!=i];Y=[y for y in range(3)if y!=j]
 pair=[(r,c)for r,c in goods if r!=i];assert len(pair)==2
 (a,b),(d,e)=pair
 U=list(range(3*a,3*a+3))+list(range(3*(3+b),3*(3+b)+3));V=list(range(3*d,3*d+3))+list(range(3*(3+e),3*(3+e)+3));H=list(range(3*(6+h),3*(7+h)))
 lu=len(U);cols=[tuple(int(K[x,z])for z in H)for x in U];rhs=tuple(int(K[y,z])for y in V for z in H)
 from itertools import product
 # Enumerate each row's color-edge choices, with prescribed counts against V and cap H independently.
 opts=[];wmat=[]
 for ix,x in enumerate(U):
  ds=[int(K[x,y])for y in V];vv=[];wopts=[]
  for y,n in zip(V,ds):
   cs=[k for k,z in enumerate(H) if K[x,z] and K[y,z] and max((int(W[r,x])+int(W[r,y])+int(W[r,z])+int(r in (x,y,z)))for r in range(len(W)))<=2]
   wopts.append(list(it.combinations(cs,n)))
  for cc in product(*wopts):
   if tuple(sum(h in z for z in cc)for h in range(3))!=cols[ix]:continue
   dd=tuple(3*j+h for j,z in enumerate(cc)for h in z);vv.append(dd)
  if not vv:return []
  opts.append(vv)
 ix=sorted(range(6),key=lambda r:len(opts[r]));opts=[opts[r]for r in ix]

 layers=[]
 @lru_cache(None)
 def possible(row,rem):
  if row==len(opts):return not any(rem)
  for o in opts[row]:
   if any(rem[j]<=0 for j in o):continue
   nxt=list(rem)
   for j in o:nxt[j]-=1
   if possible(row+1,tuple(nxt)):return True
  return False
 def rec(row,rem,words):
  if row==len(opts):
   if not any(rem):layers.append(tuple(sorted(words)))
   return
  u=U[ix[row]]
  for o in opts[row]:
   if any(rem[j]<=0 for j in o):continue
   nxt=list(rem)
   for j in o:nxt[j]-=1
   if possible(row+1,tuple(nxt)):
    w=[(u,V[t//3],H[t%3]) for t in o];rec(row+1,tuple(nxt),[*words,*w])
 if possible(0,rhs):rec(0,rhs,[])
 return layers

def wordmask(w):return sum(1<<v for v in w)
def pack0(bs):return sum(int(b)<<(4*i)for i,b in enumerate(bs))
def gates(W,K,report=True,ctlim=0):
 ls=[layer(W,K,h) for h in range(3)]
 if not all(ls):return (0,0,0)
 lb=list(map(len,ls));idx=sorted(range(3),key=lambda i:lb[i])
 ls=[ls[i]for i in idx];hs=[(18+3*i,19+3*i,20+3*i)for i in idx]
 words=sorted(set(w for L in ls for T in L for w in T))
 db={w:k for k,w in enumerate(words)};bits=[wordmask(w)for w in words]
 pair=[sum(1<<(4*x) for x in w[:2])for w in words]
 # Each exterior row x has 11 external neighbors, each of whose three old contacts pays the appropriate residue.
 cap=2-(W.astype(int)+np.eye(27,dtype=int))@np.array([[int(z in w)for w in words]for z in range(27)])
 assert cap.min()>=0
 ck=cap.T
 budget=[pack0(z[:18]) for z in ck];allow=np.zeros((len(words),len(words)),bool);conf=[]
 for i,w in enumerate(words):
  t=ck[i];c=[]
  for j,v in enumerate(words):
   overlap=(bits[i]&bits[j]).bit_count();allow[i,j]=overlap<=1 and all(t[a]for a in v)
   if overlap>=2:c.append(j)
  conf.append(sum(1<<j for j in c))
 allow &= allow.T.copy()
 Tls=[[tuple(db[w]for w in T)for T in xs]for xs in ls]
 @lru_cache(None)
 def menu(i,h,k):
  T=Tls[h][k];b=ck[i];active=[v for v in T if allow[i,v]];pools=[]
  for c in hs[h]:
   g=[v for v in active if words[v][2]==c];n=int(b[c])
   if len(g)<n:return frozenset()
   op=[]
   for choice in it.combinations(g,n):
    if len(choice)>1 and (conf[choice[0]]>>choice[1])&1:continue
    sel=sum(1<<q for q in choice);bad=0
    for q in choice:bad|=conf[q]
    old=sum(pair[q]for q in choice);op.append((sel,bad,old))
   if not op:return frozenset()
   pools.append(op)
  # Nibble-packed upper bound: place values 8+budget (all <=10), then subtract the candidate counts (all ≤4); high bits must stay set.
  guard=sum(8<<(4*a)for a in range(18));ub=guard+budget[i];out=[]
  for s0,f0,d0 in pools[0]:
   for s1,f1,d1 in pools[1]:
    if f0&s1:continue
    ff=f0|f1;p0=d0+d1
    for s2,f2,d2 in pools[2]:
     if ff&s2:continue
     p=p0+d2
     if (ub-p)&guard==guard:out.append((p,s0|s1|s2))
  return tuple(out)

 @lru_cache(None)
 def rows(i,ka,kb,kc):
  mx=[menu(i,0,ka),menu(i,1,kb),menu(i,2,kc)]
  if not all(mx):return []
  a,b,c=sorted(mx,key=len);tar=budget[i];d={}
  for val,v in c:d.setdefault(val,[]).append(v)
  return [u|v|w for va,u in a for vb,v in b for w in d.get(tar-va-vb,())]
 # Predelete a layer table if a word it must contain has no possible row in any table of another layer or in its own table.
 valid=[list(range(len(q)))for q in ls]
 stage=[]
 while True:
  new=[]
  for h in range(3):
   use=[]
   for k in valid[h]:
    if all(menu(i,h,k) and all(any(menu(i,g,l)for l in valid[g])for g in range(3)if g!=h)for i in Tls[h][k]):use.append(k)
   new.append(use)
  if valid==new:break
  valid=new
 stage=list(map(len,valid));ct=ok=0
 # Process needed root word with smallest first menu first. Cache feasible row by (i, three chosen table IDs).
 for ka,kb,kc in it.product(*valid):
  ct+=1
  if ctlim and ct>ctlim:break
  ks=(ka,kb,kc)
  who=[i for h in range(3)for i in Tls[h][ks[h]]]

  wh=sorted(who);d=[rows(i,ka,kb,kc)for i in wh];n0=[len(v)for v in d]
  pass
  if not all(d):continue
  q0=propagate([words[i]for i in wh],d,wh)
  if q0[0]=='stable':
   ok+=1
   if ok<=2:print('STABLE',ka,kb,kc,q0,flush=True)
 return (math.prod(lb),ct,ok,lb,stage)

def propagate(words,allowed,wh):
 n=len(words);cnt=0;bit=[1<<p for p in wh];msk=sum(bit)
 # For each pair i,j condition on whether ij is present. Their exact number of exterior common sites is 2 - old intersection - ij.
 # Row-domain arc consistency on (edge symmetry, common-neighbor count), not solver acceptance.
 ov=[[len(set(a)&set(b)) for b in words]for a in words]
 while True:
  changed=False;cnt+=1
  force=[(msk if vv else 0)for vv in allowed];can=[0]*n
  for i,vs in enumerate(allowed):
   for v in vs:force[i]&=v;can[i]|=v
  for i in range(n):
   must=sum(bit[j]for j in range(n)if force[j]&bit[i]);may=sum(bit[j]for j in range(n)if can[j]&bit[i])
   ids=[v for v in allowed[i]if not (must&~v or v&~may)]
   if not ids:return ('empty',cnt,i)
   if len(ids)!=len(allowed[i]):changed=True;allowed[i]=ids
  # Exact pair support. Smallest-domain partners first.
  order=sorted(range(n),key=lambda j:len(allowed[j]))
  for i in range(n):
   vv=allowed[i]
   for j in order:
    if i==j:continue
    if len(vv)*len(allowed[j])>250000:continue
    opt=[[],[]]
    for q in allowed[j]:opt[bool(q&bit[i])].append(q)
    new=[a for a in vv if any((a&b).bit_count()==2-ov[i][j]-int(bool(a&bit[j]))for b in opt[bool(a&bit[j])])]
    if not new:return ('empty',cnt,i,j)
    if len(new)<len(vv):changed=True;vv=new
   allowed[i]=vv
  if not changed:return ('stable',cnt,min(map(len,allowed)),max(map(len,allowed)),sum(map(len,allowed)))
def main(k,p,ctlim=0):
 W,K,ok,*_=data(fixbase[k]);print('result',k,p,gates(W[p],K[p],ctlim=ctlim),flush=True)
if __name__=='__main__':
 av=list(map(int,sys.argv[2:]))
 for j in range(0,len(av),2):main(av[j],av[j+1])

