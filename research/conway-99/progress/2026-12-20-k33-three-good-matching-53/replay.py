"""Exact outside-row replay for three matched good prisms. Python 3.10+ and NumPy.
Run: python3 replay.py 84 BASE CHART 0 9999 0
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
def autos(t):
 W=data(t)[0][0].copy();W[18:,18:]=0
 for tr,r,c in it.product((False,True),P,P):
  g=[(c[j],r[i])if tr else(r[i],c[j])for i,j in goods]
  if set(g)!=set(goods):continue
  fib=[3+r[i]if tr else r[i]for i in range(3)]+[c[i]if tr else 3+c[i]for i in range(3)]+[6+goods.index(z)for z in g]
  for h in P:
   perm=[-1]*27;perm[:3]=[3*fib[0]+z for z in h]
   for _ in range(9):
    for a in range(9):
     if perm[3*a]<0:continue
     for b in range(9):
      if b==a or perm[3*b]>=0 or not W[3*a,3*b:3*b+3].any():continue
      for u in range(3*a,3*a+3):
       v=3*b+int(np.flatnonzero(W[u,3*b:3*b+3])[0]);vs=np.flatnonzero(W[perm[u],3*fib[b]:3*fib[b]+3]);assert len(vs)==1;perm[v]=3*fib[b]+int(vs[0])
   assert sorted(perm)==list(range(27));
   if np.array_equal(W,W[np.ix_(perm,perm)]):yield perm
def tables(k):
 t=fixbase[k];W,K,ok,_,_=data(t);ids=np.flatnonzero(ok);aut=list(autos(t));ind={W[j].tobytes():int(j)for j in ids}
 orbit={}
 for p in ids:
  keys=[ind[W[p][np.ix_(q,q)].tobytes()]for q in aut];lo=min(keys)
  if lo==p:orbit[int(p)]=(sum(j==p for j in keys),[j for j in ids if j in keys])
 return W,K,aut,orbit

def makeperm(W,T,words,idx,kbase):
 P=[q for q in autos(fixbase[kbase]) if np.array_equal(W[np.ix_(q,q)],W)]
 d={frozenset(1<<v for v in ()):None};dd={}
 for h,b in enumerate(T):
  for j,ids in enumerate(b):dd[frozenset(sum(1<<x for x in words[i])for i in ids)]=(h,j)
 routes=[]
 for q in P:
  target=[];maps=[]
  for h,b in enumerate(T):
   vals=[dd[frozenset(sum(1<<q[x]for x in words[i])for i in ids)]for ids in b]
   target.append(vals[0][0]);assert all(y[0]==target[-1]for y in vals);maps.append(np.array([u[1]for u in vals]))
  routes.append((target,maps))
 def canon(a):
  nb=len(T[1]);nc=len(T[2]);S0=a;S1=np.arange(nb)[:,None];S2=np.arange(nc)[None,:];S=[a,S1,S2]
  code=(a*nb+S1)*nc+S2;keep=np.ones((nb,nc),bool);stab=np.zeros((nb,nc),np.int16)
  for target,maps in routes:
   out=[None]*3
   for h in range(3):out[target[h]]=maps[h][S[h]]
   q=(out[0]*nb+out[1])*nc+out[2];keep&=q>=code;stab+=(q==code)
  return keep,stab,len(P)
 return canon
def gates(W,K,kbase,lo,hi,ctlim=0):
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


 canon=makeperm(W,Tls,words,idx,kbase)
 # Preserving the marked chart rather than imposing an automorphism: use a canonical triple from each orbit.
 ord0=list(range(len(ls[0])));part=range(lo,min(hi,len(ls[0])))
 if lo<0:
  total=0;wt=0
  for k in ord0:
   keep,stab,ng=canon(k);total+=int(keep.sum());wt+=int(np.sum(ng//stab[keep]))
  assert wt==math.prod(map(len,ls));return ('orbits',len(ls[0]),total,wt)
 npossible=0;checked=0;ok=0;raw=0;fast=0;ap=0
 bidx={i:1<<i for i in range(len(words))}
 bC=[frozenset(q) for q in Tls[2]]
 for ka in part:
  keep,stab,ng=canon(ka);resid=0
  for kb in np.flatnonzero(keep.any(axis=1)):
   kk=[int(j)for j in np.flatnonzero(keep[kb])];kb=int(kb);keep0=len(kk)
   fixed=Tls[0][ka]+Tls[1][kb]
   # Cache the sum of the two fixed layer contributions only *once* per pair of banks, not once per third bank.
   joint={}
   def parts(i):
    if i not in joint:

     bgt=budget[i];a=menu(i,0,ka);b=menu(i,1,kb);J={};fi,fj=goods[idx[2]]
     pm=sum(15<<(4*z)for z in (*range(3*fi,3*fi+3),*range(9+3*fj,12+3*fj)))
     guard=sum(8<<(4*u)for u in range(18));ub=guard+bgt;by={}
     for w,yy in b:by.setdefault(w&pm,[]).append((w,yy))
     for v,xx in a:
      rem=bgt-v;ep=(bgt&pm)-(v&pm)
      for w,yy in by.get(ep,()):
       key=rem-w
       if (key+guard)&guard==guard:J.setdefault(key,[]).append(xx|yy)
     joint[i]=J
    return joint[i]
   def domain(i,kc):
    J=parts(i);t=menu(i,2,kc);return [aa|m for v,m in t for aa in J.get(v,())]

   # Necessary 48-site reciprocal row test: the third layer cannot touch the six sites P_k. Use all possible seven-neighbor rows in the first two levels, keeping their exact P_k coordinates and upper quotas everywhere else.
   fixedD={};badpair=False
   for i in fixed:
    qq=parts(i)
    if not qq:badpair=True;break
    fixedD[i]=[a for uu in qq.values()for a in uu]
   if not badpair:badpair=(pairpartial(words,fixed,fixedD) is False)
   if badpair:
    checked+=len(kk);raw+=sum(ng//int(stab[kb,kc])for kc in kk);fast+=len(kk);continue
   for kc in kk:
    checked+=1
    if ctlim and checked>ctlim:return ('capped',checked-1,ok,raw,fast,ap)
    raw+=ng//int(stab[kb,kc]);S=(*fixed,*Tls[2][kc]);D={};bits1=[1<<k for k in S]
    # Leading small domains are selected by a cheap estimate before materializing full complete rows.
    # Half of each layer is tried early so that failures confined to two different layers do not wait for an arbitrary layer order.
    order=sorted(S,key=lambda i:min(len(menu(i,0,ka)),len(menu(i,1,kb)),len(menu(i,2,kc))))
    reject=False;used=[];nextstage=5
    for v in order:
     dd=domain(v,kc)
     if not dd:reject=True;fast+=1;break
     D[v]=dd;used.append(v)
     if len(used)<nextstage:continue
     if len(used)==5:nextstage=11
     elif len(used)==11:nextstage=22
     elif len(used)==22:nextstage=44
     elif len(used)==44:nextstage=72
     res=partialprop(words,used,D)
     if res is False:reject=True;ap+=1;break
    if reject:continue
    q0=propagate([words[i]for i in S],[D[i]for i in S],S)
    if q0[0]=='stable':
     ok+=1
     if ok<=3:print('STABLE',ka,kb,kc,q0,flush=True)
   resid+=keep0
  print('SHA',ka,resid,checked,raw,ok,fast,ap,flush=True)
 return (len(part),checked,raw,ok,fast,ap)

def pairpartial(ws,used,D):
 # Relaxation only: the unknown third layer contributes nonnegative further common neighbors; thus use <= instead of equality here.
 for loop in range(3):
  dirty=False;order=sorted(used,key=lambda i:len(D[i]));must={};can={}
  for i in order:
   v=D[i];m=v[0];a=m
   for t in v[1:]:m&=t;a|=t
   must[i]=m;can[i]=a
  for i in order:
   bit=1<<i;q0=sum(1<<j for j in used if must[j]&bit);q1=sum(1<<j for j in used if not can[j]&bit)
   dd=[s for s in D[i]if not(s&q1 or q0&~s)]
   if not dd:return False
   for j in order:
    if i==j:continue
    y=D[j]
    if len(y)*len(dd)>80000:continue
    need=2-len(set(ws[i])&set(ws[j]));jbit=1<<j
    opt=[[],[]]
    for t in y:opt[bool(t&bit)].append(t)
    ee=[]
    for v in dd:
     w=bool(v&jbit);n=need-w
     if any((t&v).bit_count()<=n for t in opt[w]):ee.append(v)
    dd=ee
    if not dd:return False
   if len(dd)!=len(D[i]):dirty=True;D[i]=dd
  if not dirty:break
 return True
def partialprop(ws,used,D):
 # Weaker cheap pass, legal even when only a subset of the 72 external sites has been named. Pair-wise support on the full 11-neighbor rows.
 dirty=True;step=0
 while dirty and step<2:
  dirty=False;step+=1;order=sorted(used,key=lambda i:len(D[i]));must={};can={}
  for i in order:
   v=D[i];m=v[0];a=m
   for t in v[1:]:m&=t;a|=t
   must[i]=m;can[i]=a
  for i in order:
   b=1<<i;m=sum(1<<j for j in used if must[j]&b);no=sum(1<<j for j in used if not can[j]&b);dd=[s for s in D[i]if not(s&no or m&~s)]
   if not dd:return False
   for j in order:
    if i==j:continue
    y=D[j]
    if len(y)*len(dd)>90000:continue
    xbit=1<<j;targ=2-len(set(ws[i])&set(ws[j]));opt=[[],[]]
    for t in y:opt[bool(t&b)].append(t)
    nextv=[]
    for v in dd:
     flag=bool(v&xbit);need=targ-flag
     if any((v&t).bit_count()==need for t in opt[flag]):nextv.append(v)
    dd=nextv
    if not dd:return False
   if len(dd)!=len(D[i]):dirty=True;D[i]=dd
 return True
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

def main(k,p,lo,hi,ctlim=0):
 W,K,ok,*_=data(fixbase[k]);print('result',k,p,gates(W[p],K[p],k,lo,hi,ctlim),flush=True)
if __name__=='__main__':main(*map(int,sys.argv[2:]))

