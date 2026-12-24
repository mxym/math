from itertools import combinations as C,permutations as perm,product
from collections import Counter
from functools import cache
R=[(i,j)for i,j in C(range(14),2)if i//2!=j//2]
pair=lambda i,j:14+R.index(tuple(sorted((i,j))))
Q=(0,2,4,6);M=(1,3,5,7);T=(8,9,10,11,12,13);root=98
K=lambda x:tuple(pair(i,j)for i,j in C(x,2))
DP=set(Q+K(M));DN=set(M+K(Q))
def I(m):
 while m:
  v=m&-m;yield v.bit_length()-1;m-=v
def cmask(x):return sum(1<<k for k in x)
def rankrow(D):return tuple(sorted((len(p),tuple(p))for p in D))
mat=(53,77,83,106,154,166,169,212)
# Ancillary reference 016 pattern: original construction X[i,j] is bit j of masks at index i.
def options(A,B):
 # A(plus or minus) contains root; B is opposite and the four B adjacent to root are known.
 A=tuple(sorted(A));B=tuple(sorted(B));near=[z for z in B if z<14]
 first=[i for i in range(8)if (mat[0]>>i)&1];second=[i for i in range(8)if not (mat[0]>>i)&1]
 opts=set();av=tuple(sorted(A))
 for cols in perm(near):
  im=dict(zip(first,cols))
  # Signatures to the four near B points assign all seven A sites.
  sig=[tuple(sorted(im[j]for j in first if(mat[i]>>j)&1))for i in range(8)]
  labs={tuple(near) if a==98 else tuple(sorted(set(R[a-14])&set(near))):a for a in A}
  if len(labs)!=8 or any(z not in labs for z in sig):continue
  aa=tuple(labs[z]for z in sig)
  for tail in perm(sorted(set(B)-set(near))):
   mp={**im,**dict(zip(second,tail))}
   ed=tuple(sorted((min(a,mp[j]),max(a,mp[j]))for i,a in enumerate(aa)for j in range(8)if mat[i]>>j&1 and a>=14 and a!=98 and mp[j]>=14))
   opts.add(ed)
 return tuple(sorted(opts))
def transform(s,perm0):
 m=[0]*14
 for i,j in enumerate(perm0):
  m[2*i]=2*j;m[2*i+1]=2*j+1
 for i in range(8,14):m[i]=i
 def cv(x):
  if x==98:return x
  if x<14:return m[x]
  return pair(m[R[x-14][0]],m[R[x-14][1]])
 return tuple(tuple(sorted(cv(x)for x in s0))for s0 in s)

def dm(sh,mt):
 a,b=mt;I=set(K(sh));out=[]
 if a//2!=b//2:out.append((I|{pair(a,b)},1))
 for i,j in C(sh,2):
  for a,b in set((mt,mt[::-1])):
   out.append(((I-{pair(i,j)})|{pair(i,a),pair(j,b)},0))
 return out
@cache
def groups():
 rr={}
 for i in range(2,5):
  for cc in C([pair(a,b)for a,b in C(T,2)if a//2!=b//2],i):
   deg=tuple(sum(u in R[k-14] for k in cc)for u in T)
   rr.setdefault((i,deg),[]).append(set(cc))
 return rr
@cache
def tkey(subt):
 orbit=[]
 for pi in perm((8,10,12)):
  for bb in product(range(2),repeat=3):
   mp={i:i for i in range(8)}
   for i,v in enumerate(pi):mp[v]=8+2*i+bb[i];mp[v^1]=(8+2*i+bb[i])^1
   def conv(w):return pair(mp[R[w-14][0]],mp[R[w-14][1]])
   orbit.append(tuple(tuple(sorted(map(conv,s)))for s in subt))
 return min(orbit)
def normalize(fp,fn,gp,gn):
 # normalize S4 by the two missing near edges and the canceled MQ sites, prior to any T symmetry.
 sig=lambda a,b:(tuple(sorted(set(K(M))-a)),tuple(sorted(set(K(Q))-b)),tuple(sorted((a&b)-{98})))
 base=sig(fp,gn);best=None;maps=[]
 for pi in perm(range(4)):
  A,B,C,D=map(set,transform((fp,fn,gp,gn),pi));sg=sig(A,D)
  if best is None or sg<best:best=sg;maps=[]
  if sg==best:maps.append((A,B,C,D))
 words=[]
 for g in maps:
  near=tuple(tuple(sorted(t for t in z if t<14 or t==98))for z in g)
  ff=tkey(tuple(tuple(sorted(t for t in z if 14<=t<98))for z in g))
  words.append(tuple(tuple(sorted(a+b))for a,b in zip(near,ff)))
 return min(words)
def families():
 A=set();raw=0;matches=groups();fronts=Counter()
 allm=set(K(M));allq=set(K(Q))
 for i,j in C(M,2):
  for k,l in C(Q,2):
   M0=allm-{pair(i,j)};Q0=allq-{pair(k,l)}
   for mt in ((8,8),(8,9),(8,10)): # all 3 B3 orbits of the unordered inactive multiset
    vvs=dm(M,mt);wws=dm(Q,mt)
    for (v,iv),(w,iw) in product(vvs,wws):
     if iv+iw>1 or not M0<=v or not Q0<=w or v&w:continue
     for h in (0,1,2):
      for ix in C((i,j),h):
       for iy in perm((k,l),h):
        if any(a//2==b//2 for a,b in zip(ix,iy)):continue
        J0={pair(a,b)for a,b in zip(ix,iy)}
        mu=[a for a in (i,j) if a not in ix];qu=[a for a in(k,l)if a not in iy]
        for xx in product(*[[t for t in T if pair(a,t)in v] for a in mu]):
         for yy in product(*[[t for t in T if pair(a,t)in w] for a in qu]):
          af=M0|{pair(a,t)for a,t in zip(mu,xx)};dh=Q0|{pair(a,t)for a,t in zip(qu,yy)}
          cf=v-af;bh=w-dh
          if any(any(u in Q for u in R[z-14])for z in cf) or any(any(u in M for u in R[z-14])for z in bh):continue
          deg=tuple(1+xx.count(t)-sum(t in R[z-14] for z in bh) for t in T)
          dep=tuple(1+yy.count(t)-sum(t in R[z-14] for z in cf) for t in T)
          if deg!=dep:continue
          for jc in matches.get((4-h,deg),[]):
           if jc&(v|w):continue
           fp={98}|af|J0;fn=set(M)|bh|jc;gp=set(Q)|cf|jc;gn={98}|dh|J0
           assert all(len(z)==8 for z in (fp,fn,gp,gn))
           raw+=1;A.add(normalize(fp,fn,gp,gn));fronts[h]+=1
 print('fronts by shared MQ count',fronts,flush=True)
 return raw,sorted(A)
raw,shapes=families();print('anchored020 rule, raw active choices and covering S4 orbits',raw,len(shapes),flush=True)
def compact(V,fs):
 ix={v:i for i,v in enumerate(V)};return tuple(cmask(ix[k] for k in s)for s in fs)
def glues(fields):
 fp,fn,gp,gn=map(set,fields);DP=(fp-gn)|(gp-fn);DN=(fn-gp)|(gn-fp);f=frozenset(fp|fn);g=frozenset(gp|gn)
 V=tuple(range(14))+(98,)+tuple(sorted((f|g)-set(range(14))-{98}));n=len(V);ix={k:i for i,k in enumerate(V)}
 sh=compact(V,(fp,fn,gp,gn,DP,DN));pd,nd=sh[-2:]
 base=[]
 for v in V:
  if v==98:base.append(16383)
  elif v<14:base.append((1<<(v^1))|(1<<14)|cmask(ix[h]for h in V[15:]if v in R[h-14]))
  else:base.append(cmask(R[v-14]))
 common=(f&g)-{98};commonpairs=set(C(sorted(common),2));opts=[]
 for i,(F,G)in enumerate([(fp,fn),(gn,gp)]):
  out=[]
  for field in options(F,G):
   v=[0]*n;code=tuple(z for z in field if z in commonpairs)
   for a,b in field:
    j,k=ix[a],ix[b];v[j]|=1<<k;v[k]|=1<<j
   E=[a|b for a,b in zip(v,base)]
   if any((E[i]&E[j]).bit_count()>2-(E[i]>>j&1)for i,j in C(range(n),2)):continue
   out.append((code,v))
  opts.append(out)
 known=[]
 for i in range(15,n):
  if V[i]not in DP|DN:continue
  bpp=nd if pd>>i&1 else pd
  vs=tuple(j for j in range(i+1,n)if bpp>>j&1 and not (V[i]in f and V[j]in f or V[i]in g and V[j]in g))
  if vs:known.append((i,vs))
 cnt=0;paircnt=0;cases=[];stat=Counter()
 for (k,a),(l,b)in product(*opts):
  if k!=l:continue
  paircnt+=1
  E=[x|y|z for x,y,z in zip(a,b,base)]
  bad=[(V[i],V[j],(E[i]&E[j]).bit_count(),E[i]>>j&1)for i,j in C(range(n),2)if (E[i]&E[j]).bit_count()>2-(E[i]>>j&1)]
  if bad:stat['old codegree']+=1;continue
  rem=[4-(E[i]&(nd if pd>>i&1 else pd)).bit_count()if (pd|nd)>>i&1 else 0 for i in range(n)]
  if min(rem)<0:stat['old excess']+=1;continue
  stat['residual full']+=1
  mask0={i:k for i,k in known}
  def step(i):
   if i==n:
    if not any(rem):yield V,tuple(E),sh
    return
   cs=mask0.get(i,());nc=rem[i]
   if nc<0 or nc>len(cs):return
   av=[j for j in cs if rem[j]>0]
   for yes in C(av,nc):
    m=cmask(yes);E[i]|=m;rem[i]=0
    for j in yes:E[j]|=1<<i;rem[j]-=1
    if not any((E[h]&E[j]).bit_count()>2-(E[h]>>j&1)for h in (i,)+yes for j in range(n)if h!=j):
     yield from step(i+1)
    for j in yes:E[j]^=1<<i;rem[j]+=1
    E[i]^=m;rem[i]=nc
  for k0 in step(0):cases.append(k0)
 pass
 return [len(o)for o in opts],paircnt,cases
cases={};cc=Counter()
for i,st in enumerate(shapes):
 o,p,g=glues(st);cc['pairs']+=p;cc['raw']+=len(g)
 for w in g:cases[w]=1
 if i%50==0:print('anchored022',i,o,p,len(g),cc,flush=True)
print('all anchored022 rows',cc,len(cases),flush=True)

import collections
from functools import lru_cache
def inds(q):return I(q)
@cache
def allmaps():
 result=[]
 for pi in perm(range(4)):
  for tr in perm(range(3)):
   for sy in product(range(2),repeat=3):
    for sg in range(2):
     m=[0]*14
     for i,v in enumerate(pi):m[2*i]=2*v+sg;m[2*i+1]=2*v+(sg^1)
     for i,v in enumerate(tr):m[8+2*i]=8+2*v+sy[i];m[9+2*i]=(8+2*v+sy[i])^1
     result.append((tuple(m)+tuple(pair(m[i],m[j])for i,j in R)+(98,),sg))
 return tuple(result)
@cache
def transforms(V,ss):
 groups=[];min0=None;W=[tuple(V[i]for i in inds(z))for z in ss[:4]]
 for m,swap in allmaps():
  tmp=tuple(tuple(sorted(m[i]for i in w))for w in W)
  if swap:tmp=(tmp[3],tmp[2],tmp[1],tmp[0])
  if min0 is None or tmp<min0:min0=tmp;groups=[]
  if tmp==min0:groups.append(m)
 V2=tuple(range(14))+(98,)+tuple(sorted(set.union(*map(set,min0))-set(range(14))-{98}));ix={x:i for i,x in enumerate(V2)}
 a,b,c,d=map(set,min0);pot=tuple(cmask(ix[k]for k in w) for w in (*min0,(a-d)|(c-b),(b-c)|(d-a)))
 return V2,pot,tuple(tuple(ix[m[t]]for t in V)for m in groups)
def normalizeE(key):
 V,ad,ss=key;V2,s2,maps=transforms(V,ss);n=len(ad);out=[]
 for m in maps:
  E=[0]*n
  for i in range(n):E[m[i]]=cmask(m[j]for j in inds(ad[i]))
  out.append(tuple(E))
 return V2,min(out),s2
mcases=sorted(set(normalizeE(x)for x in cases))
print('anchored canonical',len(mcases),flush=True)

import numpy as np
import json,zlib,base64
# Exact-valued int64/uint64 fast column and marginal tests. Solver is solely a proposal for a signed integer row.
@lru_cache(maxsize=16)
def columns_base(V,ss):
 n=len(V);m=n-15;rem=V[15:];full=np.arange(1<<m,dtype=np.uint64)
 cs=[np.bitwise_count(full&np.uint64(x>>15)).astype(np.int16)for x in ss]
 keep=np.full(len(full),True)
 for j,x in enumerate(cs):keep&=x<=(2 if j<4 else 4)
 bs=full[keep];cs=[x[keep]for x in cs]
 neararray=[(1<<(v^1))|(1<<14)|sum(1<<j for j,u in enumerate(rem,15)if v in R[u-14])for v in range(14)]
 out=[];sid=[]
 for k,pr in enumerate(R):
  if k+14 in rem:continue
  h=sum(1<<i for i in pr);t0=[(x&h).bit_count() for x in ss]
  ok=np.full(len(bs),True)
  for j in range(0,6,2):
   ok&=(cs[j]+t0[j])==(cs[j+1]+t0[j+1]);ok&=(cs[j]+t0[j])<=(2 if j<4 else 4)
  d=(bs[ok]<<np.uint64(15))|np.uint64(h)
  for i,z in enumerate(neararray):d=d[np.bitwise_count(d&np.uint64(z))<=(2-(h>>i&1))]
  out.append(d);sid.extend([len(out)-1]*len(d))
 return np.concatenate(out),np.array(sid,np.int16),len(out)
@lru_cache(maxsize=1)
def pairindex(n): 
 pairs=tuple((i,j)for i in range(n)for j in range(i,n))
 rm=np.array([(1<<i)|(1<<j)for i,j in pairs],np.uint64)
 return pairs,rm
def win(columns,rows,prices,b,start,ng):
 # rows gives positive/negative weights on pair incidences.
 if not prices:return 0
 cost=np.zeros(len(columns),np.int32);tot=0
 assert sum(abs(v)for v in prices.values())<1000000
 for i,w in prices.items(): 
  r=rows[i];cost+=int(w)*((columns&r)==r).astype(np.int32);tot+=int(w)*b[i]
 return int(np.minimum.reduceat(cost,start).sum()-tot)

def fastprice(V,ad,ss,ret=False,trim=None,receipt=None):
 n=len(V);Z,g,ng=columns_base(V,ss);ps,rm=pairindex(n);b=[];ban=[0]*n
 for i,j in ps:
  v=14-ad[i].bit_count()if i==j else 2-(ad[i]>>j&1)-(ad[i]&ad[j]).bit_count()
  assert v>=0;b.append(v)
  if not v:ban[i]|=1<<j;ban[j]|=1<<i
 sel=np.ones(len(Z),bool)
 for i in range(n):
  Zi=(Z>>np.uint64(i))&np.uint64(1)
  if i>=15:sel&=np.bitwise_count(Z&np.uint64(ad[i]))+Zi<=2
  if ban[i]:sel&=(Zi==0)|((Z&np.uint64(ban[i]))==0)
 zz=Z[sel];gg=g[sel]
 if trim is not None:
  zz,gg=trim(zz,gg)
 sizes=np.bincount(gg,minlength=ng)
 if ret:return zz,gg,ng,sizes

 if isinstance(receipt,list):
  assert receipt[0]=='empty' and not sizes[receipt[1]]
  return 0
 assert sizes.all() and isinstance(receipt,dict)
 prices={int(k):v for k,v in receipt.items()};assert all(i in range(len(b))and type(v)is int for i,v in prices.items())
 st=np.r_[0,np.cumsum(sizes)[:-1]]
 gap=win(zz,rm,prices,b,st,ng);assert gap>0
 return gap
def highword(code,a,b):
 return (code&a,code&b)
def hdeck(V,ad,ss,Z,g):
 HOld=[];Ds=[];masks=[]
 n=len(V);H=[]
 for a,b in ((ss[0],ss[1]),(ss[2],ss[3])):
  N=set()
  for i,ai in enumerate(ad):
   if (a|b)>>i&1:continue
   if (ai&a).bit_count()==2:
    assert (ai&b).bit_count()==2
    N.add(i)
  H.append(N);oh=cmask(N)
  fixed=[highword(ad[i],a,b)for i in N];aa={i for i,j in fixed};bb={j for i,j in fixed}
  assert len(aa)==len(bb)==len(N)
  old=list(set((int(x)&a,int(x)&b) for x in Z if (int(x)&a).bit_count()==2))
  allow={(i,j)for i,j in old if i not in aa and j not in bb}
  def defec(s1,s2):
   return {((1<<i)|(1<<j)) for i,j in C(list(I(s1)),2)if (ad[i]&ad[j]&s2).bit_count()==1}
  V1=sorted(defec(a,b)-aa);V2=sorted(defec(b,a)-bb)
  assert len(V1)==len(V2)==8-len(N)
  candidates=[]
  for ord0 in perm(V2):
   edge=tuple(zip(V1,ord0))
   if all(v in allow for v in edge):candidates.append(edge)
  Ds.append(candidates)
  masks.append((a,b))
 return H,Ds,masks
def gettrim(V,ad,ss,p,q):
 mats=[]
 for tr,(a,b)in zip((p,q),[(ss[0],ss[1]),(ss[2],ss[3])]):
  allow={i|j for i,j in tr}
  old=cmask(i for i,x in enumerate(ad)if not((a|b)>>i&1)and(x&a).bit_count()==2)
  eh=sum((ad[i]&old).bit_count()for i in I(old))//2
  mats.append((a|b,a,allow,old,eh))
 def tt(Z,gg):
  ok=np.ones(len(Z),bool)
  for s,a,d,hh,e in mats:
   hh=np.uint64(hh);keep=(np.bitwise_count(Z&np.uint64(a))!=2)
   c=np.logical_or.reduce([Z&np.uint64(s)==np.uint64(t)for t in d]) if d else np.zeros(len(Z),bool)
   ok&=keep|(c&(np.bitwise_count(Z&hh)<=1-e))
  return Z[ok],gg[ok]
 return tt

from pathlib import Path
import sys
data=json.loads(zlib.decompress(base64.b85decode(Path(sys.argv[1]).read_text().strip())))
assert raw==9000 and len(shapes)==93 and cc=={'pairs':1568,'raw':224} and len(cases)==224 and len(mcases)==len(data)==116
stats=Counter();gs=[]
for i,((V,ad,ss),item) in enumerate(zip(mcases,data)):
 if isinstance(item,dict):
  gs.append(fastprice(V,ad,ss,receipt=item));stats['primary']+=1;continue
 tag,sd,arr=item;assert tag=='deck' and sd in(0,1)
 Z,g,ng,sz=fastprice(V,ad,ss,True)
 H,Ds,_=hdeck(V,ad,ss,Z,g)
 assert all(len(h)==2 for h in H)
 assert len(arr)==len(Ds[sd])
 menu=sorted(set(v for q in Ds[1-sd]for v in q))
 for sig,pr in zip(Ds[sd],arr):
  tr=gettrim(V,ad,ss,*( (sig,menu)if sd==0 else(menu,sig) ))
  gs.append(fastprice(V,ad,ss,trim=tr,receipt=pr));stats['deck']+=1
 stats['refined']+=1
assert stats=={'primary':98,'refined':18,'deck':486}
print('PASS all 116 anchored 022 physical boards; 98 direct + 18 with 486 exact deck prices; gaps',sorted(Counter(gs).items()))
