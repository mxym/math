from itertools import combinations,product
from functools import cache
from collections import Counter
P=(0,1,2,3,4,13);O=range(9,13);H=tuple(range(9))+(13,14,15);S=tuple(range(1,9));fN=(9,10,11,12)
def ktemplates():
 B=range(4);pairs=list(combinations(B,2));to=(2,3,3,2);vp=(1,1,0,0)
 base=[0]*16
 def baseedge(i,j):base[i]|=1<<j;base[j]|=1<<i
 for i in B:
  ff=9+i;a=1+i;b=5+i;baseedge(ff,0);baseedge(ff,a);baseedge(ff,b);baseedge(b,0 if vp[i]else a);baseedge(b,1+to[i])
 baseedge(5,8);baseedge(6,7);baseedge(14,15)
 ps=list(combinations(P,2))
 for lp in combinations(P,3):
  for lq in combinations(P,3):
   if len(set(lp)&set(lq))!=1:continue
   ca=tuple(2-(base[i]&base[j]).bit_count()-int(i in lp and j in lp)-int(i in lq and j in lq)for i,j in ps)
   if min(ca)<0:continue
   target=tuple(6-sum((base[j]>>ff)&1 for ff in O)-int(j in lp)-int(j in lq)for j in P)
   @cache
   def neg(jj,deg):
    if jj==len(ps):return not any(deg)
    i,j=map(P.index,ps[jj]);res=False
    for tt in range(min(ca[jj],deg[i],deg[j])+1):
     d=list(deg);d[i]-=tt;d[j]-=tt
     if neg(jj+1,tuple(d)):res=True;break
    return res
   if not neg(0,target):continue
   Y=base.copy();W=[0]*16
   def ed(i,j,t):
    if i==j:return
    v=Y if t else W;v[i]|=1<<j;v[j]|=1<<i
   for i,j in combinations(range(14),2):ed(i,j,(base[i]>>j)&1)
   for i in P:ed(14,i,int(i in lp));ed(15,i,int(i in lq))
   for i in O:ed(14,i,0);ed(15,i,0)
   for t in range(3):
    for i,j in combinations(range(16),2):
     cn=(Y[i]&Y[j]).bit_count();a=Y[i]>>j&1
     if cn>2-a:break
     if cn==2:ed(i,j,0)
     if cn==2-a:
      for n in range(16):
       if n in(i,j):continue
       if Y[i]>>n&1 and not Y[j]>>n&1:ed(j,n,0)
       if Y[j]>>n&1 and not Y[i]>>n&1:ed(i,n,0)
    else:continue
    break
   if any(x&y for x,y in zip(Y,W)):continue
   yield (lp,lq),Y,W

def Kcone(kk,Y,W,mode=0):
 import numpy as np
 from scipy.sparse import csr_matrix,coo_matrix,vstack
 mask=lambda a:sum(1<<i for i in a);mp,mh,mf,ms=map(mask,(P,H,O,S));rr=range(16);vp=(1,1,0,0)
 def masks(who,x):
  force=Y[who]if who>=0 else 0;om=W[who]|1<<who if who>=0 else mf if x else 0
  caps=[Y[i]|1<<i for i in rr if i!=who]
  conf=[0]*16
  for i,j in combinations(rr,2):
   nc=(Y[i]&Y[j]).bit_count()-int(who>=0 and (force>>i)&(force>>j)&1)
   if nc==2-((Y[i]>>j)&1):conf[i]|=1<<j;conf[j]|=1<<i
  if any((force&q).bit_count()>2 for q in caps) or any(force>>i&1 and force&conf[i]for i in rr):return
  ban=om|force
  for i in rr:
   if force>>i&1:ban|=conf[i]
  def dfs(m,avail):
   if not avail:yield m;return
   a=avail&-avail;i=a.bit_length()-1;rem=avail^a;yield from dfs(m,rem)
   nex=m|a
   if all((nex&q).bit_count()<=2 for q in caps if q&a):yield from dfs(nex,rem&~conf[i])
  yield from dfs(force,65535&~ban)
 rows=[]
 for wi,g in [(j,int(j in O))for j in rr]+[(-1,0),(-1,1)]:
  x=1-g;F=wi in O;z=wi==0;p=wi==14;q=wi==15
  for ma in masks(wi,x):
   adj=lambda j:(ma>>j)&1
   ap=adj(14);aq=adj(15);az=adj(0);c=g*ap;f=(ma&mf).bit_count();np0=(ma&mp).bit_count();vs=(ma&ms).bit_count();kg=(ma&mh).bit_count()
   if x and f!=(4 if z else(int(wi in S))):continue
   if c and F:continue
   ss=[1 if wi in P else -1 if p or q or F else 0]if wi>=0 or g else[-1,0]
   for s in ss:
    N=np0+4*s+2
    if s==-1 and np0!=(3 if p or q else 2)or s==0 and np0>2 or s==1 and np0:continue
    if s==-1 and not(p or q) and (ap or aq):continue
    if N<ap+aq+f:continue
    if min(N,np0)<0:continue
    for yy in ([0]if g or p or q or z or wi in kk[0] and wi in kk[1] else(0,1)):
     for dc in ([4]if p else[yy]if x else[0]if c else range(min(2,f+2)+1)):
      u=10 if p else 2-ap-dc
      if u<0 or N-f<ap:continue
      if x and ap and yy and s<0:continue
      if F and dc>2:continue
      if F and dc+sum(int(Y[14]>>i&1)for i in(0,1+wi-9,5+wi-9))>2:continue
      for k in ([4]if p else[0]if yy else[2]if c else range(2)if F else range(9)):
       # common-neighbor budget to 4 C sites through X, all other intermediates contribute nonnegatively
       if 4*ap+k>8-dc+12*c or 4*az+vs>8-f+12*F:continue
       ub=min(14-dc-f,11 if x and ap and not yy else 10 if x and not p else 14)
       lb=max(kg,kg-ap-aq+N-f, k,u)
       if wi==14:lb=ub=10
       if g and (c or F):lb=max(lb,3);ub=min(ub,3)
       if lb>ub:continue
       # For unmarked ordinary points h=1,3 forbidden and h=2 misses z.
       if g and not(c or F)and not any(j not in(1,3)and not(j==2 and az)for j in range(lb,ub+1)):continue
       dv=lambda j:3*int(wi==j)-adj(j)
       gg=[dv(0)+dv(1+i)+dv(5+i)-s for i in range(4)]
       if g and any(t not in(-2,-1,0)for t in gg):continue
       if x and (any(t< -3 or t>2 for t in gg)or sum(t==-3 for t in gg)>1):continue
       if x and -3 in gg and sum(max(0,t)for t in gg)>2+z:continue
       rows.append((wi,g,ma,s,N,np0,yy,k,dc,f,u,vs,lb,ub,*gg))
 if not rows:return
 v=np.asarray(rows,np.int32);ii=v[:,0];G=v[:,1];M=v[:,2];ap=(M>>14)&1;az=M&1;k=v[:,7];dc=v[:,8];f=v[:,9];vs=v[:,11]
 # Enforce ordinary f symmetry of marked sets and weighted paired footprints, and the four scalar counts.
 left=[];right=[];keys=set()
 for i in range(len(v)):
  if not G[i]:left.append(None);right.append(None);continue
  a=(int(ap[i]),int(dc[i]),int(4*ap[i]+k[i]));b=(int(ii[i]in O),int(f[i]),int(4*az[i]+vs[i]));left.append(a);right.append(b);keys.add((a,b))
 take=[i for i,(a,b)in enumerate(zip(left,right))if a is None or (b,a)in keys]
 ij=[];ci=[];nv=[];ds={}
 for j,i in enumerate(take):
  a=left[i];b=right[i]
  if a is None or a==b:continue
  ky=(min(a,b),max(a,b));ij.append(ds.setdefault(ky,len(ds)));ci.append(j);nv.append(1 if a<b else -1)
 v=v[take];I=v[:,0];G=v[:,1];X=1-G;M=v[:,2];A=lambda j:(M>>j)&1;iid=lambda j:(I==j).astype(np.int32);s,N,B,yy,k,dc,f,u,vs,lb,ub=v[:,3:14].T
 n=len(v);aa=[];bb=[]
 def eq(row,b):aa.append(csr_matrix(np.asarray(row,np.int32)[None,:]));bb.append(b)
 eq(np.ones(n,np.int32),99);eq(X,36)
 for j in rr:eq(iid(j),1)
 C=G*A(14);F=np.isin(I,O).astype(np.int32);ap=A(14);az=A(0);Yp=yy*ap
 eq(Yp,4);eq(X*dc,12);eq((s==-1)*N,2)
 eq(X*((4*ap+k)**2-(4*az+vs)**2),0)
 for t in v[:,14:18].T:eq(t, -22);eq(t*t,50)
 bas=[((s==1).astype(np.int32),B,6),((s==-1).astype(np.int32),N,17),(yy,k,8),(C,dc,4),(F,f,4),(ap-C,u,10)]
 for j in rr:
  eq(A(j),14)
  for j0 in range(j):eq(iid(j)*A(j0)-iid(j0)*A(j),0);eq(A(j)*A(j0)+iid(j)*A(j0),2)
  for v2,dg,m in bas:eq(iid(j)*dg-v2*A(j),0);eq(A(j)*dg+iid(j)*dg-12*iid(j)*v2,2*m)
 for i,(v1,d1,m1) in enumerate(bas):
  eq(v1,m1);eq(d1,14*m1)
  for v2,d2,m2 in bas[:i+1]:eq(v1*d2-v2*d1,0);eq(d1*d2+v1*d2-12*v1*v2,2*m1*m2)
 if ds:aa.append(coo_matrix((np.asarray(nv,np.int32),(ij,ci)),shape=(len(ds),n)));bb.extend([0]*len(ds))
 return vstack(aa,format='csr'),np.array(bb,np.int32)

if __name__=='__main__':
 import ast,base64,zlib,json,numpy as np
 from pathlib import Path
 prices=json.loads(Path(__file__).with_name('prices.json').read_text())
 ts=list(ktemplates());assert len(ts)==36 and set(prices)==set(map(str,range(36)))
 total=0;floor=None
 for i,t in enumerate(ts):
  a,b=Kcone(*t);code=ast.literal_eval(zlib.decompress(base64.b64decode(prices[str(i)])).decode())
  y=np.zeros(len(b),dtype=np.int64)
  assert len(set(p[0]for p in code))==len(code)
  for j,v in code:assert isinstance(j,int)and isinstance(v,int)and 0<=j<len(b);y[j]=v
  assert int(np.abs(y).sum())*max(int(abs(a.data).max()),int(abs(b).max()))<2**62
  assert (a.T@y).min()>=0 and y@b<0
  total+=a.shape[1];m=-int(y@b);floor=m if floor is None else min(floor,m)
 assert(total,floor)==(313332,77);print('PASS: 36 ordered roots; strict prices on',total,'columns; min RHS',floor)
