import sys,importlib.util,base64,zlib,json
from pathlib import Path
import numpy as np
from scipy.sparse import csc_matrix,hstack,vstack
from itertools import product
top=Path(__file__).resolve().parent
def pick(names):
 for n in names:
  f=top/n
  if f.exists():return f
 raise FileNotFoundError(names)
ref=pick(['verify.py','conway99-121-AA-12-K3-9224-46-verify.py'])
sp=importlib.util.spec_from_file_location('base',str(ref));base=importlib.util.module_from_spec(sp);sp.loader.exec_module(base)
for n in ['mat_init','common0','sg','ds','bit','zzz','mm','DARK','Ks','assign','LIVE']:globals()[n]=getattr(base,n)

base_mat=mat_init
def mat_init(S,p,z):
 E,Q,var,nnz,meta=base_mat(S,p,z);dt,ar,ak=meta
 F,R,G,O,nr,rhs,face,X,Z,near=common0()
 axes=np.array([ax for k,m,ax,bb in X])[ak]
 pm=np.array([(1<<a)|(1<<b)for a,b in dt]);par=((pm[ar,None]>>np.arange(12))&1)
 H=np.array([[(int(S[i])>>j)&1 for j in range(12)]for i in range(12)],int)
 rg=np.array([sg(i)*[1,-1,-1][i//4]for i in range(12)])
 V=(np.arange(12)[:,None]//4==np.arange(3))*rg[:,None]
 AX=[]
 for h in range(12):
  d=ds(h);l=d if h%6 in (0,4)else 0
  AX.append((-d,-d,d-l)if h<6 else(-d,d-l,-d))
 AX=np.array(AX)
 feats=lambda a: np.concatenate((a,a*a,(a[:,0]*a[:,1])[:,None],(a[:,0]*a[:,2])[:,None],(a[:,1]*a[:,2])[:,None]),axis=1)
 # local rows use 2*x, to preserve integer targets.
 Gx=np.vstack([(2*par[:,:,None]*axes[:,None,:]).reshape(len(ar),36).T,feats(axes).T]);out=vstack([E[:Q],hstack([csc_matrix(Gx),csc_matrix((45,E.shape[1]-nnz))]),E[Q:]],format='csc')
 base=(12*np.eye(12,dtype=int)-H-H@H)@V
 globalp=np.array([0]*3+[30]*3+[-4]*3)-feats(AX).sum(axis=0)
 def varnew(w,d):
  sign,target=var(w,d);contact=((np.array(w)[:,None]>>np.arange(12))&1)
  loc=base-2*contact.T@AX
  return sign,np.r_[target[:Q],loc.ravel(),globalp,target[Q:]]
 return out,Q+45,varnew,nnz,meta


def gatework(s,p,z,w):
 import numpy as np
 from scipy.sparse import csc_matrix,hstack,vstack
 E,Q,v,nf,meta=mat_init(s,p,z);dt,ar,ak=meta
 F,R,G,O,nr,rhs,face,X,Z,near=common0()
 nearids=[k for k,(g,h)in near.items()if not face[k]and not(g!='x'and h==2)]
 n=len(nearids);tot=nf+n
 group=[[],[],[],[]]
 def gout(k):
  g,ce,u,v=G[k];ii=-ds(u[0])if g=='x'else R[ce-len(F)][1];kk=ii if g=='x'else R[ce-len(F)][2]
  return ('xyz'.index(g),ii,kk,mm(u+v))
 ny=[gout(k)for k in nearids]
 for k,k0 in enumerate(nearids):
  if near[k0][1]==3:
   g,i,j,m=ny[k];group[2*(g-1)+int((i if g==1 else j)>0)].append(k)
 assert list(map(len,group))==[4]*4
 def nearOK(g,i,k,G,I,K):
  if g==G:return (k if g==2 else i)!= (K if G==2 else I)
  if {g,G}=={1,2}:return (i,k)==(I,K)
  return (k if g==2 else i)==(K if G==2 else I)
 # base physical projections: known core triangle+S+dark, outer vertices F(2 S parents) and remaining K24 sites.
 co=np.zeros((27,27),np.int8);co[:3,:3]=1-np.eye(3,dtype=np.int8)
 for i in range(12):
  co[i//4,3+i]=co[3+i,i//4]=1
  for k in range(12):
   co[3+i,3+k]=(s[i]>>k)&1
   co[15+i,15+k]=(DARK[i]>>k)&1
   co[3+i,15+k]=co[15+k,3+i]=(w[k]>>i)&1
 base=np.zeros((tot,27),np.int8)
 dt=np.array(dt);base[np.arange(nf),3+dt[ar,0]]=1;base[np.arange(nf),3+dt[ar,1]]=1
 ww=np.array([m for k,m,ax,bb in X])[ak]
 base[:nf,15:]=((ww[:,None]>>np.arange(12))&1)
 for k,(g,i,j,m) in enumerate(ny):
  base[nf+k,g]=1;base[nf+k,15:]=[(m>>h)&1 for h in range(12)]
 rg=np.array([sg(i)*[1,-1,-1][i//4]for i in range(12)])
 fac=np.array([a for _,_,a,_ in X])[ak]
 al=[]
 for gg,ii,kk,mm0 in ny:
  ss=(kk if gg==2 else ii)*(-1 if gg==1 or gg==2 else 1)
  # X old site has raw sg(X)=-ds(shared C dark), unlike getter ds
  if gg==0:ss=ii
  ac=np.r_[1+ss*fac[:,gg]-np.sum((dt[ar]//4==gg)&(rg[dt[ar]]==ss),axis=1),np.array([nearOK(g,i,k,gg,ii,kk) for g,i,k,m in ny],int)]
  al.append(ac)
 flag,b=v(w,False)
 # Fix raw sign X case in nearOK: ii in gout must be -ds(u[0]) not +ds.

 # At an actual high gate k, its row of A² tested against each wing sign yields
 # 2 sum_{far~k} x_g + sum_{near~k} (C v_g)_v =12v_g(k)−(C v_g)_k.
 # Every large near vertex has exactly one neighbour in each wing with known raw signs.
 proj=np.empty((tot,3),int);proj[:nf]=2*fac
 tag=np.zeros((tot,3),int);unit=np.zeros((tot,3),int)
 for j,(g,i,l,m0)in enumerate(ny):
  signs=([-i,i,i]if g==0 else(i,-i,l)if g==1 else(l,i,-l))
  proj[nf+j]=np.array(signs)*[1,-1,-1]
  tag[nf+j,g]=1;unit[nf+j,g]=(l if g==2 else i)*[1,-1,-1][g]
 marked=np.array([(-ds(h),-ds(h),ds(h)*(h%6 not in(0,4)))if h<6 else(-ds(h),ds(h)*(h%6 not in(0,4)),-ds(h))for h in range(12)])
 gates={}
 for k in sum(group,[]):
  g,i,l,m=ny[k];off=6 if g==1 else 0;raw=(i if g==1 else l);odd=0 if raw>0 else 4
  req=(1<<zzz(odd))|((56 if raw>0 else 7)&~((m>>off)&63))
  needbit=list(bit(req));assert len(needbit)==2
  masksum=np.r_[ww,[x[-1]for x in ny]]
  rules=list(tag.T)+list(proj.T)+[((masksum>>(off+t))&1)*((np.arange(tot)>=nf)&(tag[:,g]==0))for t in needbit]
  rh=[1]*3+(12*unit[nf+k]-proj[nf+k]-2*marked[list(bit(m))].sum(axis=0)).tolist()+[1,1]
  gates[k]=(rules,rh)
 def make(ix,edge,solve=False):
  # ix: near-site indexes, not global old base indices.
  N=len(ix);ids=np.array(ix)+nf;H=27+N
  K=np.zeros((H,H),np.int8);K[:27,:27]=co;K[27:,:27]=base[ids];K[:27,27:]=base[ids].T;K[27:,27:]=edge
  P=2-K-K@K;np.fill_diagonal(P,14-K.sum(axis=1))
  if P.min()<0:return None
  rgp={j for gr in group for j in gr if any(k in gr for k in ix)}
  take=flag.copy();take[[nf+j for j in rgp]]=False
  sub=np.flatnonzero(take);b0=b-np.asarray(E[:,ids].sum(axis=1)).ravel()
  pp=np.array([[i,j]for j in range(27,H)for i in range(j+1)])
  zero=np.argwhere(np.triu(P==0,1))
  outs=[];gx=[];orig=[]
  ghos=np.array([ny[h][0] for h in ix]);signs=np.array([-ny[h][1 if ny[h][0]==1 else 2]for h in ix])
  for bits in product(range(2),repeat=N):
   sel=np.array(bits,dtype=bool);good=np.ones(len(sub),bool)
   if sel.any():
    a=np.array([al[k][sub]for k in ix])[sel]
    good &= np.all(a>0,axis=0)
    for g,sgn in {(ghos[h],signs[h])for h in np.flatnonzero(sel)}:
     kk=np.flatnonzero(sel&(ghos==g)&(signs==sgn));fp=sub<nf
     if len(kk)>1:good[fp]&=al[ix[kk[0]]][sub[fp]]>=len(kk)
    for g in set(ghos[sel]):
     if np.sum(sel&(ghos==g))>1:good[sub>=nf]=False
   C=np.hstack([base[sub],np.broadcast_to(np.array(bits,dtype=np.int8),(len(sub),N))])
   good&=np.all(C+C@K<=2,axis=1)
   # in core and exterior together, codegree for any core pair cannot exceed 1/2
   if len(zero):good&=~np.any(C[:,zero[:,0]]&C[:,zero[:,1]],axis=1)
   u=sub[good];d=C[good]
   gx.append(np.vstack([int(bits[h])*rule[u]for h,k in enumerate(ix)for rule in gates[k][0]]).astype('int8'))
   orig.extend(u.tolist());outs.append(csc_matrix((d[:,pp[:,0]]*d[:,pp[:,1]]).T))
  if not orig:return None
  rhs1=P[pp[:,0],pp[:,1]]
  rhs2=np.concatenate([np.array(gates[k][1])-np.array([np.asarray(rule)[ids]@np.asarray(edge)[h]for rule in gates[k][0]])for h,k in enumerate(ix)])
  W=vstack([E[:Q,orig],hstack(outs),hstack([csc_matrix(m)for m in gx]),E[Q:,orig]],format='csc');q=Q+len(pp)+len(rhs2);tar=np.r_[b0[:Q],rhs1,rhs2,b0[Q:]]
  return W,q,tar,orig
 return group,ny,make


def checkprice(M,Q,b,pr,C=72):
 # Python checks integer bounds before every int64 reduction.
 q=np.zeros(M.shape[0],dtype=np.int64)
 for i,v in pr:
  assert 0<=i<len(q) and not q[i];q[i]=v
 assert all(q[Q:]>=0)
 cmax=max((abs(int(x)) for x in M.data),default=0);bmax=max((abs(int(x)) for x in b),default=0)
 assert sum(abs(int(z))for z in q)*max(cmax,bmax)<2**62//max(1,C)
 assert int(q@b)<C*min(0,int((q@M).min(initial=0)))


def replay(w,s,p,z,key,data):
 E,Q,vr,nf,meta=mat_init(s,p,z);fl,b=vr(w,False)
 if key=='mom':checkprice(E[:,fl],Q,b,data);return 1,0
 gr,ny,make=gatework(s,p,z,w)
 tot=[0,0]
 def walk(t,ix=(),ea=(),used=()):
  (tag,ix0),*rest=t;assert tag=='g'and ix0 in range(4)and ix0 not in used
  need={(ix+(k,),ea+bits)for k in gr[ix0]for bits in product(range(2),repeat=len(ix))}
  for tag,ix1,ea1,pr in rest:
   ix1=tuple(ix1);ea1=tuple(ea1);assert(ix1,ea1)in need;need.remove((ix1,ea1))
   if tag=='t':walk(pr,ix1,ea1,used+(ix0,));continue
   assert tag=='p';K=np.zeros((len(ix1),len(ix1)),int)
   for j in range(len(ix1)):
    for h in range(j):K[j,h]=K[h,j]=ea1[j*(j-1)//2+h]
   a=make(ix1,K)
   if pr is None:assert a is None;tot[1]+=1
   else:M,q,b,_=a;checkprice(M,q,b,pr);tot[0]+=1
  assert not need
 walk(data)
 return tuple(tot)
def fullreplay(db):
 s,p,z=Ks(2)[3];A=assign(s,p,z,2,0);B=assign(s,p,z,2,1)
 chosen=set();tally={};sums=[0,0];rem=[]
 for ci,ks in LIVE.items():
  for k in ks:
   key,buf=db[str(ci)+'x'+str(k)];chosen.add(str(ci)+'x'+str(k))
   data=json.loads(zlib.decompress(base64.b85decode(buf)));tally[key]=tally.get(key,0)+1
   if key=='REMAIN':
    assert data is False;rem.append((ci,k));continue
   assert key in ('mom','gates')
   n,b=replay(A[ci][1]+B[k][1],s,p,z,key,data);sums[0]+=n;sums[1]+=b
 assert chosen==set(db)
 return tally,rem,sums

if __name__=='__main__':
 data=''.join(pick(['gates.'+str(k),'conway99-121-AA-12-K3-9224-46-gates.'+str(k)]).read_text().strip()for k in range(3))
 tally,remaining,totals=fullreplay(json.loads(data))
 assert tally=={'mom':13,'gates':33}and not remaining and totals==[109,72]
 print('PASS: all 46 remaining K3 parent placements excluded; 13 direct moment, 33 actual-gate trees, 109 integer prices including the 13 direct, 72 impossible core leaves.')
