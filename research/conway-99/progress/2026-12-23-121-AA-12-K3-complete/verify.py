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
from scipy.sparse import csc_matrix,vstack,hstack
PCT=np.array([i.bit_count()for i in range(4096)],np.uint8)
def mat_init(S,p,z):
 F,R,G,O,nr,rhs,face,X,Z,near=common0()
 dt=[(a,b)for (a,b),v in p.items()if v];n=len(dt);A=np.array(dt);gg=np.array([a//4 for a in range(12)])
 ww=np.array([m for k,m,ax,bb in X]);xx=np.array([k for k,m,ax,bb in X]);ax=np.array([ax for k,m,ax,bb in X]);nearids=np.array([k for k,(g,h)in near.items()if not face[k]and not(g!='x'and h==2)]);nx=len(ww);nn=len(nearids)
 rg=np.array([sg(i)*(1 if i//4==0 else -1)for i in range(12)]);pm=(1<<A[:,0])|(1<<A[:,1]);sig=rg[A].sum(axis=1)//2
 base=np.ones((n,nx),dtype=bool)
 for g in range(3):
  tot=(rg*(gg==g))[A].sum(axis=1);num=(gg==g)[A].sum(axis=1)
  base&=(np.abs(ax[None,:,g]*2-tot[:,None])<=2-num[:,None])
 ar,ak=np.where(base)
 m=ww[ak];Gid=np.r_[xx[ak],nearids];nnz=len(ar);total=len(Gid)
 ind=np.arange(nnz);jc=np.arange(total)
 us=np.array(S);dk=np.array(DARK)
 scc=((pm[:,None]>>np.arange(12))&1)+PCT[pm[:,None]&us]
 def sigmask(x,i):return ((x==i)@(1<<np.arange(12))).astype('uint16')
 s1,s2=sigmask(scc,1),sigmask(scc,2)
 dval=(ww[:,None]>>np.arange(12)&1)+PCT[dk&ww[:,None]]
 d1,d2=sigmask(dval,1),sigmask(dval,2);Q=n+144+nr
 raw=np.array(O,dtype=np.int16);one=np.zeros((n+144,total),dtype=np.int8)
 one[ar,ind]=1
 for a in range(12):
  for h in range(12):
   b=(pm[ar]>>a)&(m>>h)&1;one[n+12*a+h,ind[b.astype(bool)]]=1
 pmask=np.array([1<<a|1<<b for a,b in pairs]);incd=(m[None]&pmask[:,None])==pmask[:,None]
 remain=np.zeros((66,total),np.int8);remain[:,:nnz]=incd
 E=vstack([csc_matrix(one),csc_matrix(raw[:nr,Gid]),csc_matrix(remain),csc_matrix(raw[nr:,Gid])],format='csc')
 pp=np.array([p[t]for t in dt]);bs0=np.array([2-bit0-(DARK[h]&DARK[k]).bit_count()for h,k in pairs for bit0 in [(DARK[h]>>k&1)]],np.int16)
 def variant(w,do9):
  w=np.array(w,dtype='uint16');U=((w[:,None]>>np.arange(12)&1).T@(1<<np.arange(12))).astype('uint16')
  sigd=np.array([sum(rg[list(bit(int(m)))])//2 for m in w]);bad1=mm(np.flatnonzero(sigd==1));bad2=mm(np.flatnonzero(sigd==-1))
  fix=[]
  for i,mv in enumerate(U):
   fix.append(Z[(('x',-99,-99,mv)if i<4 else (('y',sg(i),sg(z[i%4]),mv)if i<8 else ('z',sg(z.index(i%4)),sg(i),mv)))])
  assert all(face[k]==0 for k in fix)
  need=2-(((U[:,None]>>np.arange(12))&1)+PCT[us[:,None]&w]+PCT[U[:,None]&dk]);ct=pp-PCT[U[A[:,0]]&U[A[:,1]]];cd=bs0-np.array([(int(w[i]&w[k])).bit_count()for i,k in pairs])
  assert need.min()>=0 and ct.min()>=0 and cd.min()>=0
  fail=(((ww[:,None]&pmask[cd==0])==pmask[cd==0]).any(axis=1));vr=PCT[ww[:,None]&U]
  f=~(fail|(vr.max(axis=1)>2));ss1=sigmask(vr,1);ss2=sigmask(vr,2)
  fx=(need==0)@(1<<np.arange(12));fx=fx[A[:,0]]|fx[A[:,1]]
  if do9:fx|=np.where(sig>0,bad2,np.where(sig<0,bad1,0))
  n1=U[A[:,0]]^U[A[:,1]];n2=U[A[:,0]]&U[A[:,1]]
  flag=(ct[ar]>0)&f[ak]&((fx[ar]&m)==0)&((ss2[ak]&(s1[ar]|s2[ar]))==0)&((ss1[ak]&s2[ar])==0)&((d2[ak]&(n1[ar]|n2[ar]))==0)&((d1[ak]&n2[ar])==0)
  nearok=~np.isin(nearids,[k for k in fix if near[k][0]=='x'])
  t=rhs-np.sum(raw[:,fix],axis=1) if isinstance(rhs,np.ndarray) else np.array(rhs)-np.sum(raw[:,fix],axis=1)
  return np.r_[flag,nearok],np.r_[ct,need.ravel(),t[:nr],cd,t[nr:]]
 return E,Q,variant,nnz,(dt,ar,ak)

def map_pairs(s,A,B):
 lookup=[{tuple(w):i for i,(_,w)in enumerate(b)}for b in(A,B)]
 info=[]
 for ns,ds0 in sym:
  if tuple(s)!=cs(s,ns):continue
  sw=int(ds0[0]>=6);mp=[]
  for side,ww in enumerate((A,B)):
   target=side^sw;lbl=lookup[target];j=[]
   for old,w in ww:
    rep=[0]*6
    for h,q in enumerate(w):
     rep[ds0[6*side+h]%6]=mm(ns[t]for t in bit(q))
    assert tuple(rep)in lbl
    j.append(lbl[tuple(rep)])
   mp.append(j)
  info.append([sw]+mp)
 return info
def catalog2(id):
 s,p,z=Ks(2)[id];A=assign(s,p,z,2,0);B=assign(s,p,z,2,1);maps=map_pairs(s,A,B)
 aa=np.array([m for m,w in A],np.int32);ab=np.array([w for m,w in A],np.int32);ba=np.array([m for m,w in B],np.int32);bw=np.array([w for m,w in B],np.int32)
 h=np.arange(6);sites=np.arange(12);dk=np.array(DARK,dtype=int);S=np.array(s);J=np.arange(len(B));pairs0=np.array(pairs)
 # 66 near-near budgets in the *remaining* far field after the other circle.
 rcap=np.array([p[x]for x in pairs],int)[None,:]-PCT[ba[:,pairs0[:,0]]&ba[:,pairs0[:,1]]]
 # 12 near vs D-dark; initially only D marks.
 dv=np.transpose(2-((bw[:,:,None]>>sites)&1)-PCT[bw[:,:,None]&S[None,None,:]],(0,2,1))-PCT[ba[:,:,None]&(dk[None,None,6:]>>6)]
 maskC=dk[:6]>>6;maskD=dk[6:]&63;dcap=2-np.array([[(DARK[i]>>(6+k)&1)+(DARK[i]&DARK[6+k]).bit_count()for k in range(6)]for i in range(6)])
 maps=[(sw,np.array(c),np.array(d))for sw,c,d in maps];gr={}
 for i in range(len(A)):
  ix=J.copy();ac=aa[i];aw=ab[i];
  for sw,cm,dm in maps:
   ci,cj=(dm[ix],cm[i])if sw else(cm[i],dm[ix]);ix=ix[(ci>i)|((ci==i)&(cj>=ix))]
  if not len(ix):continue
  ix=ix[~np.any(rcap[ix]<PCT[ac[pairs0[:,0]]&ac[pairs0[:,1]]],axis=1)]
  if not len(ix):continue
  ix=ix[~np.any(PCT[aw[None,:,None]&bw[ix,None,:]]>dcap,axis=(1,2))]
  if not len(ix):continue
  cp=2-(((aw[:,None]>>sites)&1)+PCT[aw[:,None]&S]).T-PCT[ac[:,None]&(dk[:6]&63)]
  ix=ix[~np.any(PCT[ba[ix,:,None]&maskC]>cp,axis=(1,2))]
  if not len(ix):continue
  ix=ix[~np.any(PCT[ac[:,None]&maskD]>dv[ix],axis=(1,2))]
  if len(ix):gr[i]=ix.tolist()
 return s,p,z,A,B,gr


def readbank(s):
 import lzma,base64
 data=memoryview(lzma.decompress(base64.b85decode(s)));p=0
 def take():
  nonlocal p
  z=b=0
  while True:
   y=data[p];p+=1;z+=(y&127)<<b
   if y<128:return z
   b+=7
 bank=[]
 while p<len(data):
  n=take();r=[];j=0
  for k in range(n):
   j+=take();u=take();v=(-(u>>1)if u&1 else u>>1);r.append((j,v))
  bank.append(r)
 return bank
def replayfirst(id,bank,expect):
 s,p,z,A,B,cases=catalog2(id);E,Q,var,nnz,_=mat_init(s,p,z)
 price=[];claim={};assert max(abs(int(u))for u in E.data)<=64
 for row in bank:
  q=np.zeros(E.shape[0],np.int64)
  for i,v in row:
   assert 0<=i<len(q)and not q[i];q[i]=v
  assert q[Q:].min(initial=0)>=0 and sum(abs(int(n)) for n in q)*100*72<2**62
  c=q@E;lo=np.flatnonzero(c<0);price.append((q,lo,c[lo]))
 seen=0
 for ci,di in cases.items():
  vs,b=zip(*(var(A[ci][1]+B[k][1],False)for k in di));vs=np.array(vs);b=np.array(b);assert abs(b).max()<100
  ix=np.arange(len(di))
  for q,neg,cc in reversed(price):
   r=b[ix]@q;fl=r<0
   if fl.any()and len(neg):
    it=ix[fl];cmin=np.min(np.where(vs[np.ix_(it,neg)],cc[None,:],0),axis=1,initial=0);fl[fl]=r[fl]<72*cmin
   ix=ix[~fl]
   if not len(ix):break
  if len(ix):claim[ci]=[di[k]for k in ix]
  seen+=len(di)
 assert seen==expect and len(bank)==730;assert claim==LIVE
 print('PASS weak whole-wing application',seen,sum(map(len,claim.values())),len(bank),flush=True)
 return claim

LIVE={"126":[648],"150":[1422],"231":[1421],"232":[1421,1422],"235":[1421],"245":[1421],"249":[438,464,480],"375":[1589],"382":[1476],"438":[1415,1417,1421,1424,1427,1429,1564],"449":[449,453,513],"453":[453,513,1266],"457":[1036,1041,1567],"459":[512,1429],"464":[512,1041,1427,1429],"465":[472],"472":[481],"473":[512],"479":[512],"480":[512,1427,1567,1591],"499":[512,1591],"513":[513,1206]}
LIVE={int(k):v for k,v in LIVE.items()}
from pathlib import Path
def packed():
 top=Path(__file__).resolve().parent
 def loc(k):
  files=[top/('prices.'+str(k)),top/('conway99-121-AA-12-K3-9224-46-prices.'+str(k))]
  return next(f for f in files if f.is_file())
 return ''.join(loc(k).read_text().strip()for k in range(6))
if __name__=='__main__':
 replayfirst(3,readbank(packed()),9224)
