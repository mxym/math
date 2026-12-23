import itertools as I
from functools import lru_cache
from collections import Counter
import json
def model(j,eo=None):
 F=[]
 def poss(d,sg):return [2] if sg else ([abs(d)] if d else [0,2])
 for x,y,z in I.product((-1,0,1),repeat=3):
  for s,t in I.product((-1,0,1),repeat=2):
   if s*t or (s and not x==y==-s) or (t and not x==z==-t): continue
   l=-x-y-4*s;m=-x-z-4*t
   for a,b in I.product(poss(l,s),poss(m,t)):
    F.append((x,y,z,s,t,l,m,a,b))
 R=[]
 for typ,i,k in I.product(range(2),(-1,1),(-1,1)):
  # type0 Y_i; type1 R_{pi i}; s-dark at Y i, t-dark at R k
  l=(k-i)//2 if typ==0 else (i-k)//2
  for a in ([1,3] if l else [0,2]):R.append((typ,i,k,l,a))
 # Retain numbered coordinates for reproducibility; unused structural-shell rows are zero.
 n=len(F)+len(R);eq=[([0]*n,0) for _ in range(49)];le=[([0]*n,0) for _ in range(2)]
 for ind,(ax,ss,tt) in enumerate(I.product(range(2),(-1,1),(-1,1)),10):
  row=[0]*len(F)+[int((h,i,k)==(ax,ss,tt)) for h,i,k,L,a in R]
  eq[ind]=(row,j if ss!=tt else 6-j)
 return F,R,eq,le
@lru_cache(None)
def choose(sgn,n):return list(I.combinations(tuple(sgn),n))
def degrees(s,l,a):return [((a+l)//2,(a-l)//2)]
@lru_cache(None)
def masks(l,a,d):
 return [tuple(p+n) for p in choose(tuple(range(d,d+3)),(a+l)//2) for n in choose(tuple(range(d+3,d+6)),(a-l)//2)]

def exact(E,j,t,dual):
 F,R,eq,le=model(j,t)
 small=[[0]*12 for _ in range(12)]
 def link(i,k):small[i][k]=small[k][i]=1
 for off in (0,6):
  for i,k in I.product(range(3),repeat=2):
   if i!=k:link(off+i,off+3+k)
 assert all(sum(a)==2 for a in small) and sum(u*v for u,v in zip(small[0],small[1]))==1
 for i,k in E:link(i,6+k)
 assert all(small[i][k]==small[k][i] for i,k in I.product(range(12),repeat=2))
 cp={(i,k):2-small[i][k]-sum(a*b for a,b in zip(small[i],small[k])) for i,k in I.combinations(range(12),2)}
 if min(cp.values())<0:return 'core'
 fixed=[0]*(len(F)+len(R));a3=[]
 for h in range(12):
  sgn=1 if h%6<3 else -1;ct=6 if h<6 else 0;k=sum(small[h][ct:ct+3]);n=sum(small[h][ct+3:ct+6]);l=k-n
  v=(-sgn,-sgn,sgn-l,sgn,0,-2*sgn,l,2,k+n) if h<6 else (-sgn,sgn-l,-sgn,0,sgn,l,-2*sgn,k+n,2)
  assert v in F
  fixed[F.index(v)]+=1;a3.append(v[:3])
 args=[]
 def place(typ,u,v,cell):
  union=u+v
  if any(cp[tuple(sorted((h,k)))]==0 for h,k in I.combinations(union,2)):return
  if any(sum(small[i][k] for k in union)>1 for i in union):return # no two edges on same neighbor in row
  for sites,op in ((u,v),(v,u)):
   if not ('f'==typ and len(sites)==2 and (sites[0]%6<3)==(sites[1]%6<3)):continue
   sid=sites[0]%6<3
   if any(any(small[k][i] for i in range(sites[0]//6*6+(0 if sid else 3),sites[0]//6*6+(3 if sid else 6))) for k in op):return
  args.append((typ,cell,u,v))
 for i in range(6):
  for k in range(6):
   if (i<3)==(k<3):place('x',(i,),(k+6,),-1)
 for cell,(typ,i,k,l,a) in enumerate(R):
  active=i if typ==0 else k
  for dark in range((0 if active==1 else 3),(3 if active==1 else 6)):
   for pas in masks(l,a,6 if typ==0 else 0):
    place('y' if typ==0 else 'z',(dark,) if typ==0 else pas,pas if typ==0 else (dark+6,),len(F)+cell)
 for cell,(x,y,r,c,d,l,m,a,b) in enumerate(F):
  if c or d:continue
  for u in masks(l,a,0):
   for v in masks(m,b,6):place('f',u,v,cell)

 n=len(args);M=[];H=[];b=[];w=[]
 for rs,dst,rhs in [(eq,M,b),(le,H,w)]:
  for a,tgt in rs:
   dst.append([int(a[cell]) if cell>=0 else 0 for typ,cell,u,v in args]);rhs.append(int(tgt-sum(v*z for v,z in zip(a,fixed))))
 for h in range(12):
  for tt in 'xyz':
   M.append([int(ty==tt and h in u+v) for ty,cell,u,v in args]);b.append(2)
 for (h,k),need in cp.items():
  p=[int(h in u+v and k in u+v) for ty,cell,u,v in args];M.append(p);b.append(need)
  if need>=2:
   for tt in 'yz':
    v=[int(p[col] and arg[0]==tt) for col,arg in enumerate(args)]
    if any(v):H.append(v);w.append(1)
 for h in range(12):
  x,y,r=a3[h]
  for ax,tgt in enumerate((2*(y+r),2*x,2*x)):
   a=[0]*n
   for col,(tt,ce,u,v) in enumerate(args):
    if h not in u+v:continue
    if tt=='f':a[col]=2*F[ce][ax]
    if (tt,ax)==('z',1):a[col]=-R[ce-len(F)][1]
    if (tt,ax)==('y',2):a[col]=-R[ce-len(F)][2]
   M.append(a);b.append(tgt-2*sum(a3[k][ax]*small[h][k] for k in range(12)))
 for i,arg in enumerate(args):
  if arg[0]=='x':
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 return F,R,args,M,b,H,w
def profile(E,dual,newprices):
 F,R,args,M,b,H,w=exact(E,4,0,None)
 ids=list(range(10,18))+list(range(49,len(M)));aa=[M[k]for k in ids];bb=[b[k]for k in ids]
 assert all((k<18)==(v[0]=='x')for k,v in enumerate(args))
 assert H[-18:]==[[int(i==k) for i in range(len(args))]for k in range(18)]
 extra=[];homo=[]
 for ty,wing in enumerate(('z','y')):
  for cls in range(4):
   row=[]
   for g,ce,u,v in args:
    flag=0
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     flag=(i==k and a==2 and cls==(0 if i>0 else 1))or(i!=k and a==3 and cls==(2 if l>0 else 3))
    row.append(int(flag))
   extra.append(row)
  for s in [-1,1]:
   homo.append([int(g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2 and F[ce][(2,1)[ty]]==s) for g,ce,u,v in args])
 gateprice=[]
 for ty,wing in enumerate(('z','y')):
  for s in (-1,1):
   row=[]
   for g,ce,u,v in args:
    z=0
    if g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2:z=1+s*F[ce][(2,1)[ty]]
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     if i==k==-s and a==0:z=-2
    row.append(z)
   gateprice.append(row)
 eql=aa+extra;lim=len(eql)+len(H)-2-18+4;rows=eql+H[2:-18]+homo+gateprice+H[-18:];nr=len(eql)

 rhs=bb+[0,0,1,1]*2+w[2:-18]+[1]*4+[0]*4+w[-18:]
 bad=[]
 for g,ce,u,v in args:
  flag=False
  if g in 'yz':
   q,c=(u,v) if g=='z' else(v,u)
   if len(q)==3:
    s=1 if sum(i%6<3 for i in q)==2 else -1
    t=4 if s==1 else 0
    flag=t not in [i%6 for i in q] or c[0]%6==t
  bad.append(int(flag))
 price=[[0,1],[1,-1],[2,-1],[3,1],[8,2],[9,-1],[13,2],[16,2],[19,2],[20,2],[21,-1],[25,2],[28,-1],[29,-2],[30,2],[32,-2],[33,2],[35,-2],[36,2],[40,-1],[41,-2],[42,2],[49,-2],[60,2],[61,2],[62,-2],[64,-2],[69,2],[70,2],[71,-2],[73,-2],[77,-2],[78,-2],[79,2],[81,2],[87,-2],[90,-2],[91,-2],[92,2],[94,2],[113,1],[115,1],[116,1],[118,1],[119,-1],[121,-1],[125,-1],[127,-1],[128,-1],[129,-1],[140,1],[141,1]]
 assert all(i<nr or v>=0 for i,v in price)
 assert sum(v*rhs[i]for i,v in price)==0
 assert all(sum(v*rows[i][k]for i,v in price)>=4*z for k,z in enumerate(bad))
 return F,R,args,rows,nr,rhs,[sum(v*rows[i][k]for i,v in price)for k in range(len(args))]

from itertools import product,permutations,combinations
from collections import Counter,defaultdict
import math,sys
def sg(t):return 1 if t%4<2 else -1
def ds(i):return 1 if i%6<3 else -1
def zzz(i):return (i%6+3)%6
def bit(n):return tuple(i for i in range(n.bit_length())if n>>i&1)
def mm(h):return sum(1<<i for i in h)
def Ks(t):
 res=[]
 for q,r in product(permutations(range(2)),repeat=2):
  for z in permutations(range(4)):
   if sum(sg(z[i])!=sg(i)for i in range(2))!=t:continue
   S=[0]*12
   def link(i,k):S[i]|=1<<k;S[k]|=1<<i
   for i in range(2):link(i,2+i);link(4+i,6+q[i]);link(8+i,10+r[i])
   for i in range(4):link(i,4+i);link(i,8+i);link(i+4,z[i]+8)
   reached={0};prev=set()
   while reached!=prev:prev=set(reached);reached|={h for i in prev for h in bit(S[i])}
   if len(reached)!=12:continue
   pair={(i,k):2-(S[i]>>k&1)-(S[i]&S[k]).bit_count()-(i//4==k//4)for i,k in combinations(range(12),2)}
   if min(pair.values())<0:continue
   res.append((S,pair,z))
 return res
def assign(S,pair,z,j,mode):
 # mode=0 C has passive Z, mode=1 D passive Y.
 activeW=1+mode;passiveW=2-mode
 acts=list(range(4))+list(range(4*activeW,4*activeW+4))
 possibles=[]
 zy=list(z) if mode else [z.index(i)for i in range(4)]
 mism=[i for i in range(4)if sg(i)!=sg(zy[i])]
 for high in ((mism if j==1 else [None])):
  pas=[]
  for i in range(4):
   base=(0 if sg(i)==-1 else 3)
   if i not in mism:pas.append([()]);continue
   if i!=high:pas.append([(base+x,)for x in range(3)]);continue
   odd=0 if sg(i)==1 else 4
   ma=zzz(odd);pas.append([(odd,ma,h)for h in range(base,base+3)if h!=ma])
  for ps in product(*pas):
   b=[2]*6;init=[0]*12
   for i,pp in enumerate(ps):
    init[4*passiveW+i]=mm(pp)
    for h in pp:b[h]-=1
   if min(b)<0:continue
   opts=[]
   for sign in (1,-1):
    R=[i for i in acts if (sg(i)if i>=4 else -sg(i))==sign];hs=range(0 if sign==1 else 3,3 if sign==1 else 6)
    opts.append([(R,h)for h in product(hs,repeat=4)if all(h.count(o)==b[o]for o in hs)])
   for l,r in product(*opts):
    masks=init.copy()
    for rr,hh in (l,r):
     for i,h in zip(rr,hh):masks[i]=1<<h
    words=tuple(mm([u for u,m in enumerate(masks)if m>>h&1]) for h in range(6));assert all(v.bit_count()==2 for v in words)
    if any(sum(w==v for w in words)>pair[bit(v)]for v in set(words)):continue
    edges=tuple(mm([i for i in range(6)if ds(i)!=ds(h)and i%3!=h%3])for h in range(6))
    if any((words[h]&words[k]).bit_count()+(edges[h]&edges[k]).bit_count()+(edges[h]>>k&1)>2 for h,k in combinations(range(6),2)):continue
    if any((S[i]&w).bit_count()+(masks[i]&edges[h]).bit_count()+int(w>>i&1)>2 for i in range(12)for h,w in enumerate(words)):continue
    # For passive exception, active parents at X and opposite wing are the omitted majority label and the odd dark's antipode, each once.
    if high!=None:
     p=4*passiveW+high;s=sg(high);odd=0 if s==1 else 4
     c=masks[p].bit_count()
     near=bit(S[p]);act=[j for j in near if j//4!=passiveW];assert len(act)==2
     req=(7 if s==-1 else 56)&~masks[p];req|=1<<zzz(odd)
     if (masks[act[0]]|masks[act[1]])!=req:continue
    possibles.append((tuple(masks),words))
 return possibles


sym=[]
for flip,swap in product(range(2),repeat=2):
 for orig in permutations(range(2)):
  pp=tuple( ((q//2)^flip)*2+orig[q%2] for q in range(4))
  ns=tuple(4*(k if not swap or not k else 3-k)+pp[t]for k in range(3)for t in range(4))
  ds0=tuple((6*((d//6)^swap)+3*(((d%6)//3)^flip)+(d%3 if not flip or d%3==2 else 1-d%3)) for d in range(12))
  sym.append((ns,ds0))
def cs(s,ns):
 v=[0]*12
 for i in range(12):v[ns[i]]=mm(ns[k] for k in bit(s[i]))
 return tuple(v)
def ch(w,ns,dd):
 v=[0]*12
 for i,row in enumerate(w):
  v[dd[i]]=mm(ns[k]for k in bit(row))
 return tuple(v)
def repk(s):return min(cs(s,ns)for ns,dd in sym)
def repw(s,w):
 rs=min(cs(s,ns)for ns,dd in sym)
 return min(ch(w[0]+w[1],ns,dd)for ns,dd in sym if cs(s,ns)==rs)


# Exact Case-31 independent column reconstruction. All real multiplicities are nonnegative integers.
from functools import cache
from collections import defaultdict
import json,zlib,base64
DARK=[mm(j for j in range(12)if (i//6==j//6 and ds(i)!=ds(j)and i%3!=j%3)or (i%6 in (0,4)and abs(i-j)==6))for i in range(12)]
pairs=list(combinations(range(12),2))
@cache
def common0():
 F,R,G,O,nr,rhs,z=profile(((0,0),(4,4)),[],[])
 X=[];Z={};near={};other=[]
 for k,(g,c,u,v)in enumerate(G):
  val=mm(u+v)
  if g=='f':
   X.append((k,val,F[c][:3],mm(h for h in range(12)if (val&DARK[h]).bit_count()+(val>>h&1)>=2)))
  else:
   key=(g,-99,-99,val)if g=='x' else (g,R[c-len(F)][1],R[c-len(F)][2],val)
   assert key not in Z;Z[key]=k;near[k]=(g,-1 if g=='x'else R[c-len(F)][4])
 return F,R,G,O,nr,rhs,z,X,Z,near

import json,subprocess,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix,vstack,hstack
PCT=np.array([i.bit_count()for i in range(4096)],np.uint8)

from functools import lru_cache
@lru_cache(None)
def xm0():
 F,R,G,O,nr,rhs,face,far,Z,near=common0()
 atoms=[];SG=[1]*3+[-1]*3
 for k,(ty,c,u,v) in enumerate(G):
  if face[k] or ty=='x' or (ty!='f' and R[c-len(F)][4]==2):continue
  if ty=='f':
   ix=F[c][:3];atoms.append((k,0,ix,(0,)*3,mm(u+v),0,0))
  else:
   _,i,j,l,a=R[c-len(F)];w=1 if ty=='y'else 2;raw=[i,-i,j]if w==1 else[j,i,-j]
   atoms.append((k,w,(0,)*3,(raw[0],-raw[1],-raw[2]),mm(u+v),i,j))
 return F,R,G,O,nr,np.array(rhs),face,far,Z,atoms
def xmodel(v,anchors=()):
 F,R,G,O,nr,rhs,face,far,Z,atoms=xm0()
 nm=27;K=np.zeros((nm,nm),np.int16);K[:3,:3]=1-np.eye(3,dtype=int);sg=np.r_[np.full(6,-1),np.full(6,1)]
 for i,n in enumerate(v):
  K[3+i,0]=K[0,3+i]=1;K[3+i,3+(i+6)%12]=1;K[3+i,15+n%6]=K[15+n%6,3+i]=1;K[3+i,21+n//6]=K[21+n//6,3+i]=1
 K[15:,15:]=((np.array(DARK)[:,None]>>np.arange(12))&1)
 ms=K[3:15,15:]@(1<<np.arange(12));p=2-K-K@K;np.fill_diagonal(p,14-K.sum(axis=1));assert p.min()>=0
 fix=[Z[('x',-99,-99,int(u))]for u in ms];old=np.array(O,dtype=np.int16);b0=rhs-old[:,fix].sum(axis=1)
 # 48 far X pair labels, or 12x2 near X single parent labels
 lab=[]
 for a,b in combinations(range(12),2):
  d=tuple(sorted([a,b]));cap=2-int(K[3+a,3+b])-int(K[3+a]@K[3+b])
  if cap:lab.append((0,1<<a|1<<b,(sg[a]+sg[b])//2))
 for y in [1,2]:
  for a in range(12):lab.append((y,1<<a,sg[a]))
 assert len(lab)==72
 # Generate cols with old type, projected adjacency 27, and complete target inventory on X
 zero=np.argwhere(np.triu(p==0,1));j=[];m=[];pairids=[]
 for zi,(y,mx,sg0)in enumerate(lab):
  for ai,(kid,ty,fx,pr,dm,i,k)in enumerate(atoms):
   if ty!=y:continue
   if (not ty and fx[0]!=sg0)or(ty and(i if ty==1 else k)!=sg0):continue
   a=np.r_[[0,int(y==1),int(y==2)],mx>>np.arange(12)&1,dm>>np.arange(12)&1]
   if max(a+K@a)>2 or np.any(a[zero[:,0]]*a[zero[:,1]]):continue
   j.append(ai);m.append(a);pairids.append(zi)
 m=np.array(m,dtype=np.int16);kid=np.array([atoms[i][0]for i in j]);pairids=np.array(pairids)
 oldkeep=list(range(nr));E=[old[:nr,kid]];target=[b0[:nr]];E.append(np.eye(72,dtype=np.int16)[:,pairids]);target.append(np.ones(72,int))
 ix=np.array([(i,k) for i in range(3,15) for k in range(15,27)])
 E.append((m[:,ix[:,0]]*m[:,ix[:,1]]).T);target.append(p[ix[:,0],ix[:,1]])
 marked=np.array([(-ds(h),-ds(h),ds(h)*(h%6 not in(0,4)))if h<6 else(-ds(h),ds(h)*(h%6 not in(0,4)),-ds(h))for h in range(12)])
 pr=np.array([atoms[i][3]if atoms[i][1] else tuple(2*s for s in atoms[i][2])for i in j])
 fixes=np.vstack([-sg,-sg,-sg]).T   # Cv_g at X adjusted =(-i,-i,-i)
 for a in range(12):
  E.append((pr*m[:,3+a,None]).T)
  target.append(np.array([12*sg[a],0,0])-fixes[a]-fixes[(a+6)%12]-2*K[a+3,15:]@marked)
 Q=sum(r.shape[0]for r in E);E.append(old[nr:,kid]);target.append(b0[nr:]);E=csc_matrix(np.vstack(E));bb=np.concatenate(target)
 return E,Q,bb,lab,pairids,m,kid,K,atoms,j

def xcat():
 Fs=(4,3,5,1,0,2);maps=list(permutations(range(6)))
 o=[tuple(i+6*j for i,j in product(range(3),repeat=2)if j!=perm[i])for perm in permutations(range(3))]
 R=[]
 for a,b in product(o,repeat=2):
  for p in maps:
   v=a+tuple(21+b[i]for i in p);key=tuple(sorted((v[i],v[i+6])for i in range(6)))
   c=[]
   for sw,fl in ((0,1),(1,0),(1,1)):
    def trans(h):
     x,y=h%6,h//6
     if sw:x,y=y,x
     if fl:x,y=Fs[x],Fs[y]
     return x+6*y
    c.append(tuple(sorted((trans(v[i+6*fl]),trans(v[i+6*(not fl)]))for i in range(6))))
   if min([key]+c)==key:R.append(v)
 assert len(R)==6756;return R
def xc_K(v):
 v=np.array(v);K=np.zeros((27,27),np.int16);K[:3,:3]=1-np.eye(3,dtype=np.int16)
 K[0,3:15]=K[3:15,0]=1
 ix=np.arange(12)
 K[3+ix,3+(ix+6)%12]=1;K[3+ix,15+v%6]=1;K[15+v%6,3+ix]=1;K[3+ix,21+v//6]=1;K[21+v//6,3+ix]=1
 K[15:,15:]=(np.array(DARK)[:,None]>>np.arange(12))&1;return K
def xfullG(K):
 sx=np.r_[np.full(6,-1),np.full(6,1)];wnear=np.zeros((27,3),np.int16);wnear[3:15,0]=sx
 marked=np.array([(-ds(h),-ds(h),ds(h)*(h%6 not in(0,4)))if h<6 else(-ds(h),ds(h)*(h%6 not in(0,4)),-ds(h))for h in range(12)])
 gam=np.vstack([np.zeros((3,3),np.int16),np.tile(-sx[:,None],(1,3)),2*marked])
 VV=12*np.eye(3,dtype=np.int16);VA=np.array([[-12,-12,-12],[-12,-12,-4],[-12,-4,-12]],np.int16)
 return np.block([[27*np.eye(27,dtype=np.int16)-9*K+1,27*wnear-9*gam],[(27*wnear-9*gam).T,27*VV-9*VA]])

def xbase():
 F,R,G,O,nr,rhs,face,far,Z,atoms=xm0()
 sx=np.r_[np.full(6,-1),np.full(6,1)];lab=[]
 for i,j in combinations(range(12),2):
  if j-i!=6:lab.append((0,1<<i|1<<j,(sx[i]+sx[j])//2))
 for y in (1,2):
  for i in range(12):lab.append((y,1<<i,sx[i]))
 assert len(lab)==84
 ar=[];j=[];mmr=[]
 for zi,(ty,px,sg0)in enumerate(lab):
  for z,(k,g,fx,pr,dm,i,l)in enumerate(atoms):
   if g!=ty or (fx[0]if not ty else i if ty==1 else l)!=sg0:continue
   ar.append(zi);j.append(z);mmr.append((2 if ty==1 else 4 if ty==2 else 0)|(px<<3)|(dm<<15))
 ar=np.array(ar);j=np.array(j);kid=np.array([atoms[t][0]for t in j]);cm=np.array(mmr,np.int32);nb=len(cm)
 W=(cm[:,None]>>np.arange(27)&1).astype(np.int16)
 pr=np.array([atoms[i][3]if atoms[i][1]else tuple(2*s for s in atoms[i][2])for i in j])
 ix=np.array([(i,k)for i in range(3,15)for k in range(15,27)])
 E=[np.array(O[:nr],dtype=np.int16)[:,kid],np.eye(84,dtype=np.int16)[:,ar],(W[:,ix[:,0]]*W[:,ix[:,1]]).T]
 for i in range(12):E.append((pr*W[:,3+i,None]).T)
 Q=sum(len(a)for a in E);E.append(np.array(O[nr:],dtype=np.int16)[:,kid]);bo=len(O)-nr
 triples=[(i,h,k)for i in range(1,15)for h,k in combinations(range(15,27),2)]+list(combinations(range(15,27),3))
 tm=np.array([sum(1<<a for a in tup)for tup in triples]);part=((cm[:,None]&tm)==tm).T
 live=part.sum(axis=1)>1
 triples=[t for t,b in zip(triples,live)if b];E.append(part[live]);E=csc_matrix(np.vstack(E))
 marked=np.array([(-ds(h),-ds(h),ds(h)*(h%6 not in(0,4)))if h<6 else(-ds(h),ds(h)*(h%6 not in(0,4)),-ds(h))for h in range(12)])
 # prepare uniform outside masks on X and each two darks, so every shape requires only 12+12 bitwise operations, independent of geometrical count.
 dm=np.array([atoms[i][4]for i in j]);mx=np.array([lab[h][1]for h in ar]);dq=np.array([DARK[h]for h in range(12)]);dBase=PCT[dm[:,None]&dq]+(dm[:,None]>>np.arange(12)&1)
 xmate=((mx>>6)|((mx&63)<<6));r0=cm>>1&1;r1=cm>>2&1
 old=np.array(O,dtype=np.int16);c0=2-np.array([[(DARK[i]>>h)&1 for h in range(12)]for i in range(12)])-PCT[dq[:,None]&dq]
 # gate can only pick one of two special passive daughter contacts on its own X label
 req=np.zeros(nb,np.int32)
 for h,(zi,ai)in enumerate(zip(ar,j)):
  ty=lab[zi][0]
  if not ty:continue
  atom=atoms[ai];q=atom[4]>>(6 if ty==1 else 0)&63
  if q.bit_count()!=3:continue
  raw=lab[zi][2];odd=0 if raw>0 else 4
  req[h]=((1<<zzz(odd))|((56 if raw>0 else 7)&~q))<<(6 if ty==1 else 0)
 def get(v,info=False):
  (v,)= (np.asarray(v),)
  u=(1<<(v%6))|(1<<(6+v//6));dP=(((u[:,None]>>np.arange(12))&1).T@(1<<np.arange(12))).astype(np.int32)
  dx=((u[:,None]>>np.arange(12)&1)+((np.r_[u[6:],u[:6]])[:,None]>>np.arange(12)&1)+PCT[u[:,None]&dq])
  xB=2-dx;dB=c0-PCT[dP[:,None]&dP];assert min(xB.min(),dB[np.triu_indices(12,1)].min())>=0
  fx=mx[:,None]>>np.arange(12)&1
  rem=(dB[np.triu_indices(12,1)]==0)
  flag=~np.isin(mx,dP)
  if np.any(rem):
   t=np.array([1<<i|1<<j for i,j in combinations(range(12),2)])[rem]
   flag&=~np.any((dm[:,None]&t)==t,axis=1)
  # q(X,d)=0, no residual atom can see both
  for h in range(12):
   gate=(1<<np.arange(12))[xB[h]==0].sum()
   flag&=~(((mx>>h&1)==1)&((dm&gate)>0))
   # at X_h, out sees Xmate plus two darks, and its own X_h if any
   flag&=(((mx|0)>>h&1)+(xmate>>h&1)+PCT[dm&u[h]]<=2)
   # at dark h, sees X parents + adjacent darks + own dark
   flag&=(dBase[:,h]+PCT[mx&dP[h]]<=2)
   flag&=~(((mx>>h&1)==1)&(req>0)&((req&u[h])==0))
  pdt=np.array([1-int(g==0 and any(p==vv for vv in dP))for g,p,_ in lab]);assert pdt.sum()==72
  fix=[Z[('x',-99,-99,int(t))]for t in u];initial=rhs-old[:,fix].sum(axis=1)
  mom=(12*sx[:,None]*np.array([1,0,0])[None,:]-2*((u[:,None]>>np.arange(12))&1)@marked)
  b=np.r_[initial[:nr],pdt,xB.ravel(),mom.ravel(),initial[nr:],np.ones(len(triples),int)]
  return flag,b
 return E,Q,get,ar,j,lab

def xgsetup():
 E,Q,gen,ar,j,lab=xbase()
 at=xm0()[-1];sx=np.r_[np.full(6,-1),np.full(6,1)]
 ty=np.array([lab[h][0]for h in ar]);mx=np.array([lab[h][1]for h in ar]);g=np.array([lab[h][2]for h in ar]);dx=np.array([at[i][4]for i in j]);mask=(ty==1)*2+(ty==2)*4+8*mx+(dx<<15);mc=(mask[:,None]>>np.arange(27)&1).astype(np.int16)
 w=np.zeros((len(j),3),np.int16);w[ty==1,1]=-g[ty==1];w[ty==2,2]=-g[ty==2]
 pr=np.array([at[i][3]if at[i][1]else tuple(2*s for s in at[i][2])for i in j],np.int16)
 B=np.hstack([1-9*mc,27*w-9*pr]);return E,Q,gen,ar,lab,mask,B
def xgfont(G):
 z,U=np.linalg.eigh(G);s=z>1e-8
 if z.min()<-1e-8:return 'bad',U[:,0]
 V=U[:,s]/np.sqrt(z[s]);return V,U[:,~s]
def cutF(v,data,arc=0):
 E,Q,gen,ar,lab,mask,B=data;K=xc_K(v);G=xfullG(K);V,N=xgfont(G)
 if isinstance(V,str):return ('core',-1,())
 flag,b=gen(v);ar0,big=ar[flag],B[flag];ii=np.flatnonzero(flag)
 YY=big@V
 d=28-np.einsum('ij,ij->i',YY,YY)
 ok=(d>=-1e-7)&(abs(big@N).max(axis=1,initial=0)<1e-6)
 counts=np.bincount(ar0[ok],minlength=84);cold=np.bincount(ar0,minlength=84)
 if np.any((cold>0)&(counts==0)):return ('one',int(ok.sum()),np.flatnonzero((cold>0)&(counts==0)))
 if not arc:return ('ctl',int(ok.sum()),tuple(sorted(counts[counts>0])[:4]))
 # independent pair constraints: if two atoms have >=3 common known neighbors incompatible; at 2 only nonedge; same wing & same sign also force nonedge.
 labels=np.flatnonzero(counts)
 for turn in range(8):
  changed=False
  for h in sorted(labels,key=lambda h:np.sum(ok&(ar0==h))):
   ids=np.flatnonzero(ok&(ar0==h));ja=np.flatnonzero(ok&(ar0!=h))
   if len(ids)>arc:continue
   if not len(ja)or not len(ids):return ('arc',int(ok.sum()),(h,turn))
   X=YY[ja]@YY[ids].T;R=np.maximum(0,d[ja])[:,None]*np.maximum(0,d[ids]);any0=(1-X)**2<=R+1e-6;any1=(-8-X)**2<=R+1e-6
   t0=mask[ii[ja],None]&mask[ii[ids]];n0=(t0&(t0-1));n1=n0&(n0-1);any0&=n1==0;any1&=n0==0
   if lab[h][0]:any1&=np.array([not(lab[t][0]==lab[h][0]and lab[t][2]==lab[h][2])for t in ar0[ja]])[:,None]
   go=np.any(any0|any1,axis=1)
   if not go.all():
    ok[ja[~go]]=False;changed=True
    if np.any(np.bincount(ar0[ok],minlength=84)[labels]==0):return ('arc',int(ok.sum()),(h,turn))
  if not changed:break
 return ('ctl',int(ok.sum()),tuple(sorted(np.bincount(ar0[ok],minlength=84)[labels])[:4]))

def rankF(M):
 a=np.asarray(M,dtype=np.int16)%7;n,k=a.shape;r=0
 for i in range(k):
  z=np.flatnonzero(a[r:,i])
  if not len(z):continue
  p=r+z[0];a[[r,p]]=a[[p,r]];a[r]=a[r]*pow(int(a[r,i]),-1,7)%7
  if r+1<n:a[r+1:]=(a[r+1:]-a[r+1:,i,None]*a[r])%7
  r+=1
  if r==n:break
 return r

import scipy.linalg as sla
L=512; LL=L*L
def nec_psd(A): # integer A or batch A; True always includes all PSD cases
 A=np.asarray(A,np.int64);assert A.shape[-1]==A.shape[-2]
 if A.ndim==2:return bool(nec_psd(A[None])[0])
 if not len(A):return np.ones(0,bool)
 ev,vec=np.linalg.eigh(A)
 neg=np.flatnonzero(ev[:,0]<0);keep=np.ones(len(A),bool)
 for off in range(0,len(neg),256):
  ids=neg[off:off+256];B=A[ids];vv=vec[ids,:,0]
  for s in (16,128,2048):
   w=np.rint(vv*s).astype(np.int64);safe=np.max(np.abs(B),axis=(1,2)).astype(float)*(np.sum(abs(w),axis=1).astype(float)**2)<2**61
   q=(np.einsum('ni,nij,nj->n',w,B,w));keep[ids[safe&(q<0)]]=False
   if not np.any(keep[ids]):break
 return keep
def predict(G,B):
 G=np.asarray(G,np.int64);B=np.asarray(B,np.int64);ev,U=np.linalg.eigh(G)
 take=ev>1e-7;H=U[:,take]/np.sqrt(ev[take]);R=np.rint(L*((B@H)@H.T)).astype(np.int64)
 assert R.shape[1]*max(1,int(abs(R).max()))*max(1,int(abs(G).max()))<2**60
 E=L*B-R@G
 # Every column dependency is verified against the entire original matrix before using it.
 rank=int(take.sum());ker=[]
 if rank:
  pi=sla.qr(G,pivoting=True,mode='economic')[2];I=pi[:rank];J=pi[rank:]
  Z=sla.solve(G[np.ix_(I,I)],G[np.ix_(I,J)],assume_a='sym') if len(J) else np.empty((rank,0))
  for j,zz in zip(J,Z.T):
   for d in (1,2,3,4,6,8,12,14,18,21,24,28,36,42,56,72,84,126,168,252,504,1008,2016):
    u=np.zeros(len(G),np.int64);u[j]=-d;u[I]=np.rint(d*zz).astype(np.int64)
    if max(map(abs,u))<2**30 and not np.any(G@u):ker.append(u);break
 kr=(np.max(np.abs(B@np.array(ker).T),axis=1)==0) if ker else np.ones(len(B),bool)
 assert len(G)*max(1,int(abs(R).max()))*(max(1,int(abs(E).max()))+L*max(1,int(abs(B).max())))<2**60
 return R,E,B,kr
def predprod(p,ids=None):
 R,E,B,_=p
 if ids is not None:R,E,B=R[ids],E[ids],B[ids]
 return (R@(L*B.swapaxes(-1,-2)))+(E@R.swapaxes(-1,-2))
def preddiag(p):
 R,E,B,_=p;return np.einsum('ij,ij->i',R,L*B+E)
def predcross(p,Y,Z):
 R,E,B,_=p
 return (R[Y]@(L*B[Z].swapaxes(-1,-2)))+(E[Y]@R[Z].swapaxes(-1,-2))
def sqcmp(V,D):
 # S²<=diagonal product; all entries are integers. Use Python integer fallback in case of large residual.
 if max(int(np.max(abs(V),initial=0)),int(np.max(abs(D),initial=0)))<2**30:return V*V<=D[:,None]*D
 u=V.astype(object);d=D.astype(object);return u*u<=d[:,None]*d

def xpdecode(v,pp,D,solve=True):
 E,Q,get,ar,lab,mask,B=D;_,_,_,_,_,_,_,_,_,atoms=xm0();F,R,G,O0,r,rhs,face,far,Z,near=common0();idx=[a[0]for a in atoms if a[1]]
 # atom ids order in joint array from recomputation rather than guessing absent types
 kid=[];lx=[]
 for h,(ty,px,s0)in enumerate(lab):
  for a in atoms:
   k,g,fx,pr,dm,i,j=a
   if g==ty and(fx[0]if not ty else i if ty==1 else j)==s0:kid.append(k);lx.append(h)
 kid=np.array(kid);assert np.array_equal(lx,ar)
 ct=['0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'.index(chr(k))if chr(k)in '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'else -1 for k in range(256)]
 lut=np.full((84,60),-1,np.int32);idcode={k:i for i,k in enumerate(idx)}
 for a in range(len(ar)):
  if kid[a]in idcode:lut[ar[a],idcode[kid[a]]]=a
 K=xc_K(v);M=xfullG(K);A,ker=xgfont(M)
 assert nec_psd(M), 'proved negative base core'
 proj=predict(M,B);f,b=get(v);d=28*LL-preddiag(proj);f&=(d>=0)&proj[3]
 packs=[];cnt=[]
 for n,s in enumerate(pp):
  group=1+n//2;sign=(-1,1)[n%2];h=np.array([i for i,(g,x,raw)in enumerate(lab)if g==group and raw==sign])
  a=np.array(ct)[np.frombuffer(s.encode(),dtype=np.uint8)].reshape((-1,6));j=lut[h[None,:],a];assert j.min()>=0
  C=27*np.eye(6,dtype=int)+1
  N=LL*C-predprod(proj,j);good=np.all(f[j],axis=1)&nec_psd(N)
  a0=np.zeros(len(M),int);a0[:3]=-1;a0[group]=-4;a0[27+group]=-sign
  residual=2*B[j].sum(axis=1)-M@a0
  diag=np.max(np.abs(residual),axis=1); good&=diag==0
  cnt.append([len(a),int(np.sum(np.all(f[j],axis=1))),int(good.sum()),float(np.min(diag))]);packs.append(j[good])
 return packs,cnt,K,M,proj,kid,f,ar,lab,mask,B

def xjoin(v,pp,D,sign,cap=99999999,save=False):
 packs,ct,K,M,PV,kid,fl,ar,lab,mask,B=xpdecode(v,pp,D,False);Y=packs[int(sign>0)];Z=packs[2+int(sign>0)]
 truth=[i for i,(_,tp,ax,pr,dm,ii,kk)in enumerate(xm0()[-1])if tp and ii==kk]
 F,R,G,*_=common0()
 aligned=np.array([G[k][0]in ('y','z') and R[G[k][1]-len(F)][1]==R[G[k][1]-len(F)][2] for k in kid],bool)
 pcore=2-K-K@K;np.fill_diagonal(pcore,14-K.sum(axis=1))
 nbit=np.array([i.bit_count()for i in range(4096)],np.uint8)
 def prep(ids):
  # selected wing matches X_i, in slot order, y and z signs are identical as groups
  dm=(mask[ids]>>15)&4095;mc=(mask[ids,None]>>np.arange(27))&1
  cc=mc@K+mc;PY=ids;res=LL*(27*np.eye(6,dtype=np.int64)+1)-predprod(PV,ids);eq=aligned[ids];assert np.all(eq.sum(axis=1)==2)
  coX=np.array([[np.sum((dm>>h)&(dm>>j)&1,axis=1)for h,j in combinations(range(12),2)]])[0].T
  ixmask=mc.astype(np.int16)
  aidx=np.where(eq)[1].reshape((-1,2));return dm,mc,cc,PY,coX,res,aidx
 ay,my,cy,yproj,coY,resY,yi=prep(Y);az,mz,cz,zproj,coZ,resZ,zi=prep(Z)
 ccap=np.array([pcore[15+h,15+j]for h,j in combinations(range(12),2)])
 xlim=pcore[3+(6 if sign>0 else 0):9+(6 if sign>0 else 0),15:]
 xlim1=np.sum((xlim<=1)*(1<<np.arange(12)),axis=1)
 nall=nloc=npsd=nrks=0;saf=[]
 n13=0;example=[]
 for h in range(min(cap,len(Y))):
  overlap=nbit[(ay[h][None,:,None]&az[:,None,:])]+np.eye(6,dtype=np.uint8)[None,:,:]
  compat=np.all(overlap<=2,axis=(1,2)) & np.all((ay[h][None,:]&az&xlim1[None,:])==0,axis=1)
  compat&=np.all(coY[h][None,:]+coZ<=ccap,axis=1)
  rc=np.flatnonzero(compat)
  if not len(rc):continue
  nall+=2*len(Z)
  P=LL-predcross(PV,yproj[h][None],zproj[rc]);S=resY[h,:5,:5]
  for rev in range(2):
   rr=rc;crosss=P.copy();ad=np.zeros((len(rr),2),np.int16)
   cond=np.ones(len(rr),bool)
   for k in range(2):
    a,b=yi[h,k],zi[rc,k^rev];cond&=(overlap[rc,a,b]<=1)
    cond&=np.all(cy[h,a][None,:]+mz[rr,b]<=2,axis=1)
    cond&=np.all(cz[rr,b]+my[h,a][None,:]<=2,axis=1)
    crosss[np.arange(len(rr)),a,b]-=9*LL
   rr=rc[cond];nloc+=len(rr)
   if not len(rr):continue
   X=crosss[cond,:5,:5];A=np.zeros((len(rr),10,10),np.int64);A[:,:5,:5]=S;A[:,5:,5:]=resZ[rr,:5,:5];A[:,:5,5:]=X;A[:,5:,:5]=X.transpose((0,2,1));good=nec_psd(A)
   for z in rr[good]:saf.append((h,int(z),rev))
   npsd+=int(np.sum(good))
   if len(example)<2 and np.any(good):example.append((h,int(rr[good][0]),rev))
  if h%200==0:print('inner',h,nloc,npsd,flush=True)
 return (list(map(len,(Y,Z))),ct,nloc,npsd,example,saf if save else [])

def completeRest(K39,P,T,H,ats,pts,gj,ti,tp,jj,V,zeta,g0,target,ar,lab,i0,k0,kid,sraw,cap=1000000):
 go=jj[g0];out=V[go];tg=pts[go];types=np.array(gj)[go];mi=i0[ats[go]]!=k0[ats[go]];mt=np.array(ti)[go];mt2=np.array(tp)[go]
 prod=predprod(zeta,g0);d=28*LL-np.diag(prod);assert d.min()>=0
 known=out@out.T;diff=tg[:,None]!=tg
 g0a=sqcmp(LL-prod,d)&(known<=2)&diff
 g1a=sqcmp(-8*LL-prod,d)&(known<=1)&diff&(types[:,None]!=types)&(~mi[:,None])&(~mi)
 bas=out+out@K39;g1a&=((bas>=2).astype(np.int16)@out.T==0);g1a&=g1a.T.copy()
 same=types[:,None]==types;g0a &= ~((same&(mt[:,None]==mt))|(same&mi[:,None]&mi&(mt2[:,None]==mt2)))
 # if two chosen vertices consume two further common-neighbor slots of a fixed core pair, that pair must have remaining budget >=2.
 for a,b in np.argwhere(np.triu(P==1,1)):
  w=np.flatnonzero(out[:,a]&out[:,b]);g0a[np.ix_(w,w)]=False;g1a[np.ix_(w,w)]=False
 compat=g0a|g1a;D=[np.flatnonzero(tg==t)for t in target]
 for loop in range(24):
  old=sum(map(len,D));D=[ids[np.all(np.array([np.any(compat[np.ix_(ids,k)],axis=1)for j,k in enumerate(D)if j!=i]),axis=0)]for i,ids in enumerate(D)]
  if any(not len(z)for z in D):return 'arc',None
  if sum(map(len,D))==old:break
 # search actual induced 51 graph; masks had previously retained over-approximate adjacency (both choices allowed for aligned cross).
 cnt=[0,0,0];sol=[];chosen=[];rank39=rankF(27*np.eye(39,dtype=int)+1-9*K39)
 def dfs(i,ds):
  if sol or cnt[0]>=cap:return
  if not ds:
   cnt[0]+=1;ids=np.array(chosen);ty=types[ids];mis=mi[ids]
   Y=np.flatnonzero((ty==1)&~mis);Z=np.flatnonzero((ty==2)&~mis)
   if len(Y)!=2 or len(Z)!=2:return
   if len(set(mt[ids[ty==1]]))!=6 or len(set(mt[ids[ty==2]]))!=6:return
   if len(set(mt2[ids[(ty==1)&mis]]))!=4 or len(set(mt2[ids[(ty==2)&mis]]))!=4:return
   ao=out[ids];sq=ao.T@ao
   if np.any(sq>P):return
   for a,b in ((0,1),(1,0)):
    if not(g1a[ids[Y[0]],ids[Z[a]]]and g1a[ids[Y[1]],ids[Z[b]]]):continue
    u=np.zeros((12,12),np.int16);u[Y[0],Z[a]]=u[Z[a],Y[0]]=u[Y[1],Z[b]]=u[Z[b],Y[1]]=1
    if np.any((~g0a[np.ix_(ids,ids)])&(u==0)&(~np.eye(12,dtype=bool))):continue
    co=np.block([[K39,ao.T],[ao,u]])
    if (co@co+co-100*np.eye(51)).max()>2:continue
    cnt[1]+=1;rank=rankF(27*np.eye(51,dtype=int)+1-9*co)
    if rank<=38:sol.append((ids.tolist(),rank));return
    cnt[2]+=1
   return
  q=min(range(len(ds)),key=lambda h:len(ds[h]));use=ds[q];others=ds[:q]+ds[q+1:]
  for j in use:
   take=[dp[compat[j,dp]]for dp in others]
   if any(not len(a)for a in take):continue
   chosen.append(j);dfs(i+1,take);chosen.pop()
   if sol or cnt[0]>=cap:return
 dfs(0,D)
 return ('surv'if sol else 'cap'if cnt[0]>=cap else 'complete'),(cnt,rank39,sol[:1])

def msum():
 raw= xm0()[-1]
 return {a[0]:a for a in raw}
def nextAll(v,pp,D,sign,cap,max_test):
 out=xjoin(v,pp,D,sign,cap,True);boards=out[-1];packs,ct,K,M,PV,kid,fl,ar,lab,mask,B=xpdecode(v,pp,D,False)
 ra=np.array([a[2]for a in lab]);ty=np.array([a[0]for a in lab]);ma=((mask[:,None]>>np.arange(27))&1).astype(np.int16)
 GG=msum();src=[GG[int(k)]for k in kid];i0=np.array([a[5]for a in src]);k0=np.array([a[6]for a in src])
 def paircode(Y,Z,rev):
  iy=np.flatnonzero(i0[Y]==k0[Y]);iz=np.flatnonzero(i0[Z]==k0[Z]);J=np.zeros((12,12),np.int16);J[iy,6+iz[::(1,-1)[rev]]]=1;return J+J.T
 pi=3+np.flatnonzero(np.r_[np.ones(6),-np.ones(6)]==-sign)
 target=np.flatnonzero((ra==-sign)&(ty>0));im=np.where((ra[ar]==-sign)&(ty[ar]>0)&fl)[0];ct=Counter()
 
 other=xjoin(v,pp,D,-sign,cap,True)[-1];ct['otherboards']=len(other)
 dct=[{}for _ in lab];wt=[]
 for bi,(oy,oz,orev) in enumerate(other):
  ids=np.r_[packs[int(-sign>0)][oy],packs[2+int(-sign>0)][oz]];wt.append(ids)
  for a in ids:
   dic=dct[ar[a]];dic[int(a)]=dic.get(int(a),0)|(1<<bi)
 def extend(aa,tt):
  w=(1<<len(other))-1
  for t in target:
   vs=set(map(int,aa[tt==t]));L=0
   for vv in vs:L|=dct[t].get(vv,0)
   w&=L
   if not w:return 0
  return w
 wt=np.array(wt)
 # Opposite boards already fix all other near atoms. Index their uses of every core pair.
 labels=[(a,b)for a,b in combinations(range(27),2)if not(a<3 and b<15)];l=np.array(labels)
 negsets={}; G0=(2-K-K@K)[l[:,0],l[:,1]].astype(np.int64)
 for j0 in range(0,len(wt),128):
  bw=wt[j0:j0+128];cm=ma[bw].astype(np.int16);counts=(np.transpose(cm,(0,2,1))@cm)[:,l[:,0],l[:,1]]
  for t in range(len(l)):
   for v0 in [1,2]:
    idx=np.flatnonzero(counts[:,t]>=v0)
    if len(idx):
     ij=(t,v0);negsets[ij]=negsets.get(ij,0)|sum(1<<(j0+int(jj)) for jj in idx)
 # Per-atom profile labels with too many common known stations.
 ac=ma.astype(np.int16);opBad={}
 for a in np.unique(np.concatenate([packs[int(sign>0)].ravel(),packs[2+int(sign>0)].ravel()])):
  z=0
  for t in target:
   vals=list(dct[t]);ivs=np.array(vals,dtype=int)
   for i in ivs[ac[ivs]@ac[a]>2]:z|=dct[t][i]
  opBad[a]=z
 for q,(h,z,rev)in enumerate(boards[:max_test]):
  Y,Z=packs[int(sign>0)][h],packs[2+int(sign>0)][z];joint=np.r_[Y,Z]
  I=ma[joint];used=(I.T@I)[l[:,0],l[:,1]];rem=G0-used;base=(1<<len(other))-1
  for t in np.flatnonzero((rem<2)&(used>0)):base&=~negsets.get((t,int(rem[t])+1),0)
  for a in joint:base&=~opBad[a]
  if not base:ct['boardBudget']+=1;continue
  ct['pairBudget']+=base.bit_count()
  J=paircode(Y,Z,rev);co=np.block([[K,I.T],[I,J]]);P=2-co-co@co;np.fill_diagonal(P,14-co.sum(axis=1));assert P.min()>=0
  T=np.block([[M,B[joint].T],[B[joint],27*np.eye(12,dtype=int)+1-9*J]])
  H,zer=xgfont(T)
  if not nec_psd(T):ct['basePSD']+=1;continue
  # for each actual site in each half of opposite sign. Matching-neighbor indices in the two promoted sectors determine its 12 new incidences.
  ds=[];ats=[];pts=[];ti=[];tp=[];gj=[];wgt=[]
  for k in im:
   t=ty[ar[k]];A0=Y if t==1 else Z;A1=Z if t==1 else Y;P0=np.arange(6)+(6 if t==2 else 0);P1=np.arange(6)+(6 if t==1 else 0)
   ids=[];mismatch=i0[k]!=k0[k]
   mg=(i0[A1]==i0[k])&(k0[A1]==k0[k])
   for a in range(6):
    for b1 in (list(np.flatnonzero(mg))if mismatch else [-1]):
     c=1<<int(P0[a]);f1=-1
     if b1>=0:c|=1<<int(P1[b1]);f1=b1
     ids.append((c,a,f1))
   for m,a,b1 in ids:
    ds.append(m);ats.append(k);pts.append(ar[k]);ti.append(a);tp.append(b1);gj.append(t)
  ds=np.array(ds,np.int16);ats=np.array(ats);pts=np.array(pts);V=np.hstack([ma[ats],(ds[:,None]>>np.arange(12))&1])
  good=np.all(V+V@co<=2,axis=1)
  zero=np.argwhere(np.triu(P==0,1));good&=~(V[:,zero[:,0]]&V[:,zero[:,1]]).any(axis=1)
  if len(np.unique(pts[good]))<12:ct['missingGeo']+=1;continue
  jj=np.flatnonzero(good)
  ex=extend(ats[jj],pts[jj])
  ex&=base
  if not ex:ct['oppGeo']+=1;continue
  conc=np.hstack([B[ats[jj]],1-9*V[jj,27:]]);zeta=predict(T,conc)
  g0=(preddiag(zeta)<=28*LL)&zeta[3]
  if len(np.unique(pts[jj[g0]]))<12:ct['missingPSD']+=1;continue
  ex=extend(ats[jj[g0]],pts[jj[g0]])
  ex&=base
  if not ex:ct['oppGram']+=1;continue
  ct['oppGramCount']+=ex.bit_count()
  # Each full opposed physical near board fixes all twelve atom indices. Keep only candidates present in such a board.
  can=[]
  while ex:
   z0=(ex&-ex).bit_length()-1;ex^=1<<z0;can.append(z0)
  poss=np.unique(wt[can].ravel());g0&=np.isin(ats[jj],poss)
  tag,info=completeRest(co,P,T,H,ats,pts,gj,ti,tp,jj,V,zeta,g0,target,ar,lab,i0,k0,kid,sign)
  ct[tag]+=1
  if tag=='complete':
   for j0,v0 in enumerate(info[0]):ct['dfs'+str(j0)]+=v0
  if ct[tag]==1 and info:print('rest',q,h,z,rev,tag,info,flush=True)
  ct['control']+=1
  if ct['control']<=1:print('control',q,h,z,rev,len(jj),int(g0.sum()),[int(np.sum(pts[jj[g0]]==t))for t in target],rankF(27*np.eye(39,dtype=np.int16)+1-9*co),flush=True)
 print('NEXT',v,sign,cap,len(boards),max_test,ct,flush=True)
 return len(boards),ct

# The JS routine only orders the explicitly enumerated geometric 6-profiles. It gets its atom list here rather than trusting a saved list.
if __name__=='__main__':
 import sys,os
 ix=int(sys.argv[1])if len(sys.argv)>1 else 1981
 rows=[list(a)for a in xm0()[-1]if a[1]];assert len(rows)==60
 JS="function perms(a){if(!a.length)return [[]];let t=[];for(let i=0;i<a.length;i++)for(let p of perms(a.filter((x,j)=>i!=j)))t.push([a[i],...p]);return t}function pc(x){let j=0;for(;x;x&=x-1)j++;return j}const Fs=[4,3,5,1,0,2];\nconst choice=perms([0,1,2]).map(p=>{let o=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(p[i]!=j)o.push(i+6*j);return o});const p6=perms([0,1,2,3,4,5]);\nfunction Araw(){let out=[],n=0;for(let P of choice)for(let a of choice)for(let flow of p6){let v=[...P,...flow.map(i=>a[i]+21)],kw=v.slice(0,6).map((x,i)=>x+36*v[i+6]).sort((a,b)=>a-b);\n function rep(s,u){let h=[];for(let i=0;i<6;i++){let l=[];for(let j=0;j<2;j++){let n=v[i+6*j],a=n%6,b=Math.floor(n/6);if(s)[a,b]=[b,a];if(u){a=Fs[a];b=Fs[b]}l.push(a+6*b)}if(u)l.reverse();h.push(l[0]+36*l[1])}return h.sort((a,b)=>a-b)}\n let key=JSON.stringify(kw);if([[0,1],[1,0],[1,1]].some(([s,u])=>{let r=rep(s,u);for(let h=0;h<6;h++)if(kw[h]!=r[h])return r[h]<kw[h];return false}))continue;\n out.push(v)}return out}\nfunction makeX(v){let n=27,rows=Array(n).fill(0);let edge=(x,y)=>{rows[x]|=1<<y;rows[y]|=1<<x};\n for(let i=0;i<3;i++)for(let j=0;j<i;j++)edge(i,j);\n for(let i=0;i<12;i++){edge(0,i+3);if(i<6)edge(i+3,i+9);edge(3+i,15+v[i]%6);edge(3+i,21+Math.floor(v[i]/6))}\n for(let o of [15,21])for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!=j)edge(o+i,o+3+j);edge(15,21);edge(19,25);return rows}\nfunction necessaryx(v){let a=makeX(v);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(pc(a[i]&a[j])+((a[i]>>j)&1)>2)return false;return true}\nconst near=JSON.parse(require('fs').readFileSync(0,'utf8'));\nfunction gateDomains(v){let K=makeX(v),cp=K.map((u,i)=>K.map((s,j)=>2-((u>>j)&1)-pc(u&s)));let cand=[[],[],[],[]],allnear=[[],[]];\n let ds=h=>h<3?1:-1;\n for(let i=0;i<12;i++){let raw=i<6?-1:1;for(let [id,ty,f,pr,dm,ii,kk] of near){if((ty==1?ii:kk)!=raw)continue;let mask=(1<<ty)|(1<<(i+3))|(dm<<15);let ok=true;for(let k=0;k<27;k++)if(pc(K[k]&mask)+((mask>>k)&1)>2)ok=false;\n for(let a=mask;a&&ok;a&=a-1)for(let b=a&(a-1);b;b&=b-1)if(cp[31-Math.clz32(a&-a)][31-Math.clz32(b&-b)]==0)ok=false;\n if(!ok)continue;\n let off=ty==1?6:0,pass=(dm>>off)&63,req=0,other=-1,high=pc(pass)==3;\n if(high){let odd=raw>0?0:4;req=(1<<((odd+3)%6))|((raw>0?56:7)&~pass);if(pc(req)!=2)throw 'two required';let here=ty==1?Math.floor(v[i]/6):v[i]%6;if(!(req&(1<<here)))continue;other=31-Math.clz32(req&~(1<<here))}\n let a={id,ty,i,dm,ii,kk,mask,req,other,high};allnear[ty-1].push(a);if(high)cand[(ty-1)*2+ +(raw>0)].push(a)\n }}\n let pairdom=cand.map(ls=>ls.flatMap(h=>{let ans=[];for(let u of allnear[2-h.ty]){if(h.ii!=u.ii||h.kk!=u.kk)continue;let off=h.ty==1?6:0;let active=(u.dm>>off)&63;if(active!=1<<h.other)continue;if(u.high&&((h.dm>>(6-off))&63)!=(1<<u.other))continue;\n if(pc(h.mask&u.mask)>1)continue;let bad=false;for(let i=0;i<27;i++){if(((u.mask>>i)&1)+pc(K[i]&h.mask)+((h.mask>>i)&1)>2||((h.mask>>i)&1)+pc(K[i]&u.mask)+((u.mask>>i)&1)>2)bad=true;\n for(let j=i+1;j<27;j++)if(cp[i][j]<(((h.mask>>i)&(h.mask>>j)&1)+((u.mask>>i)&(u.mask>>j)&1)))bad=true}\n if(!bad)ans.push([h,u]);}return ans}));\n return [cand,pairdom,allnear]\n}\nfunction markP(h){let s=h%6<3?1:-1;return h<6?[-s,-s,s*(h%6!=0&&h%6!=4)]:[-s,s*(h%6!=0&&h%6!=4),-s]}\nfunction bit(x){let a=[];for(;x;x&=x-1)a.push(31-Math.clz32(x&-x));return a}\nfunction halfNear(v,g,s,collect){\n let K=makeX(v),[cs,pd,ns]=gateDomains(v);let aa=ns[g-1],by=Array.from({length:6},(_,i)=>aa.filter(a=>a.i==i+6*(s>0)));\n let req=Array.from({length:12},(_,i)=>1-s*markP(i)[g]);let dm0=Array(6),aa0=Array(6),occ=Array(144).fill(0);let ex=0,mis=0,total=0,results=[];\n let cp=K.slice(15).map((a,i)=>K.slice(15).map((b,j)=>2-((a>>(15+j))&1)-pc(a&b)));\n function rec(i){if(i==6){if(ex!=1||mis!=4||req.some(x=>x))return;total++;if(collect)results.push(aa0.map(a=>a.id));return}\n  for(let a of by[i]){let mi=+(a.ii!=a.kk),hi=+a.high;\n   if(ex+hi>1||mis+mi>4 || ex+hi+(5-i)<1||mis+mi+(5-i)<4)continue;\n   let hx=bit(a.dm);if(hx.some(d=>!req[d]))continue;if(dm0.slice(0,i).some(d=>pc(a.dm&d)>1))continue;\n   let pp=[];for(let x=0;x<hx.length;x++)for(let y=0;y<x;y++)pp.push(12*hx[y]+hx[x]);\n   if(pp.some(z=>occ[z]>=cp[z/12|0][z%12]))continue;\n   for(let z of pp)occ[z]++;for(let h of hx)req[h]--;ex+=hi;mis+=mi;dm0[i]=a.dm;aa0[i]=a;rec(i+1);ex-=hi;mis-=mi;for(let h of hx)req[h]++;for(let z of pp)occ[z]--;\n  }}rec(0);return collect?results:total}\n\nconsole.log(JSON.stringify((function(ix){let v=Araw()[ix], out=[],alph='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_';for(let g of [1,2])for(let s of [-1,1]){let ls=halfNear(v,g,s,true);out.push(ls.map(x=>x.map(j=>alph[near.findIndex(a=>a[0]==j)]).join('')).join(''))}return [v,out]})(+process.argv[1])));\n"
 v,pp=json.loads(subprocess.check_output(['node','-e',JS,str(ix)],input=json.dumps(rows).encode()))
 if ix==1981: assert v==[6,12,1,7,2,14,33,22,35,21,28,29] and [len(s)//6 for s in pp]==[1014,1500,700,896]
 D=xgsetup();n,ct=nextAll(v,pp,D,-1,99999999,99999999)
 if ix==1981:assert n==3012 and ct['otherboards']==444 and ct['basePSD']+ct['missingGeo']+ct['oppGeo']+ct['missingPSD']+ct['oppGram']+ct['arc']+ct['complete']==n
 if ix==1981:assert ct['dfs1']==ct['dfs2']==ct['surv']==ct['cap']==0
 print('PASS: no GF7 rank rejection used',ix,flush=True)
