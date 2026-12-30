from transfer import att,profiles,parent
import numpy as np,itertools,sys,subprocess,time,json
from pathlib import Path
from functools import lru_cache
from scipy.sparse import csr_matrix
from bounds import propagate

from population import board
Qw=np.r_[[-1]*4,[1]*4];qs=np.r_[[1]*4,[2]*4,[1]*4];typemap={}
@lru_cache(64)
def initial(t,j,k):
 r=parent(t,j);f,n,g=board(r);S=np.array(f);N=np.array(n);g=np.array(g);w=S@Qw;O=np.repeat(np.flatnonzero(w%2),N[w%2!=0]);P=w[O]==1;pm=sum((2**h)*int(z) for h,z in enumerate(P));pp=[(i,j)for i in range(10)for j in range(i)]
 raw={z[0]:z[3] for l in Path(f'lowtriple-{t}.jsonl').read_text().splitlines() if (z:=json.loads(l))[1]=='LIVE'}
 b=np.zeros((len(n),len(n)),int);b[np.tril_indices(len(n))]=list(map(int,raw[j]));b+=np.tril(b,-1).T
 st,aa=att(t,j,r,profiles(t)[k],b);assert st=='XY';i0,u,h,di,x,y,fg,E=aa;idx={(a,b,c):i for i,(a,b,c)in enumerate(zip(i0,u,h))}
 ooS=(N*(w%2))@S;sg=(N*(w%2)*w)@S;xx=(g@Qw-7*sg-2*qs[:8]*(2*t-10))//2;yy=(7*ooS+20*qs[:8]-g@Qw)//2
 # Refined physical nonanchor role includes actual adjacency to the triangle leaves. The marks are forced apart or unique in their wing; empty-mask far admits all 16 by relaxation.
 W=[];sz=[];ids=[];ub=[]
 for i,s in enumerate(S):
  if i<8 or w[i]%2:continue
  cs=list(np.flatnonzero(s[:4]<0));bs=list(np.flatnonzero(s[4:]<0))
  if not cs and not bs:
   for m in range(16):W.append([*s,*[-(m>>h&1)for h in range(4)]]);sz.append(-1);ub.append(1 if m.bit_count()>=3 else 2 if m.bit_count()==2 else N[i]);ids.append(i)
  else:
   deps=[int(len(cs)==len(bs)==1 and ((cs[0]==(a+2)%4 and bs[0]==(a+1)%4)or(cs[0]==(a+3)%4 and bs[0]==a)))for a in range(4)]
   if sum(deps):W.append([*s,*np.negative(deps)]);sz.append(1);ub.append(1);ids.append(i)
   if N[i]>bool(sum(deps)):W.append([*s,0,0,0,0]);sz.append(N[i]-bool(sum(deps)));ub.append(sz[-1]);ids.append(i)
 W=np.array(W,int);ids=np.array(ids);sz=np.array(sz);ub=np.array(ub)
 F0=np.c_[S[:8],np.r_[np.array([[-int(i in(a,(a+1)%4))for a in range(4)]for i in range(4)]),3*np.eye(4,dtype=int)]];F=np.r_[F0,np.c_[S[O],np.zeros((10,4),int)]]
 LF=7*F0[4:, :8]+2*qs[None,:8];G=np.block([[g,LF.T],[LF,21*np.eye(4,dtype=int)+2]]);anc=[0,1,2,3,8,9,10,11]
 return S,N,g,w,O,pm,pp,aa,idx,W,sz,ids,ub,F,G,anc,xx,yy
def nonneg(H,V,diag,why=False):
 # For each station consider vectors (a,-scale); only an exact signed integer test may reject.
 val,vec=np.linalg.eigh(H.astype(float))
 if val[0]<-1e-6:
  for s in (16,64,256,1024,4096):
   a=np.rint(vec[:,0]/np.max(abs(vec[:,0]))*s).astype(np.int64)
   if a.astype(object)@H.astype(object)@a.astype(object)<0:return None
 keep=(val>1e-7);y=((V@vec[:,keep])/val[keep])@vec[:,keep].T
 ans=np.ones(len(V),bool);bad=np.sum(y*V,axis=1)>diag+1e-8
 nul=vec[:,~keep]
 if nul.size and len(V):
  J=np.argmax(abs(V@nul),1);needs=np.max(abs(V@nul),1)>1e-6
  for ss in (256,4096,32768):
   a=np.rint(nul[:,J].T*ss).astype(np.int64);a=a.astype(object);ha=np.sum(a*(a@H),axis=1);av=np.sum(a*V,axis=1);ans&=~(needs & (av*av>diag*ha))
 for s in (32,128,512,2048):
  b=bad&ans
  if not b.any():break
  a=np.rint(y[b]*s).astype(np.int64)
  if abs(a).max()>1000000:continue
  a=a.astype(object);v=np.sum(a*(a@H),axis=1)-2*s*np.sum(a*V[b],axis=1)+diag*s*s;ans[b]=v>=0
 return ans
def calc(t,j,k,word,level=1):
 S,N,g,w,O,pm,pp,aa,idx,W,sz,ids,ub,F,G,anc,xx,yy=initial(t,j,k);i0,u,h,di,x,y,fg,E=aa; e,ep,a,ik=profiles(t)[k]
 Z=np.zeros((10,10),int)
 for b,(s,l) in enumerate(pp):Z[s,l]=Z[l,s]=(word>>b)&1
 A=np.zeros((18,18),int);A[:8]=(F[:,anc]<0).T;A[:,:8]=A[:8,:].T;A[8:,8:]=Z;deg=A.sum(1);need=2-A-A@A;np.fill_diagonal(need,14-deg)
 if need.min()<0:return 'inside',None
 yz=np.array([idx[(v,Z[l].sum()//2,sum(int(z)*(pm>>i&1) for i,z in enumerate(Z[l])))]for l,v in enumerate(O)])
 zz=np.r_[[idx[(i,int(sum(A[i,8:])//2),sum(int(z)*(pm>>b&1)for b,z in enumerate(A[i,8:])))]for i in range(8)],yz]
 msk=np.array([m for m in range(1024) if m.bit_count()in(0,2,4)],int);NB=(msk[:,None]>>np.arange(10))&1;cnt=NB.sum(1);dh=NB@((pm>>np.arange(10))&1)
 opt=[];FX=F[8:];R=7*FX+2*qs;GG=np.block([[G,R.T],[R,21*np.eye(10,dtype=int)+2-7*Z]]);q=np.r_[qs,np.ones(10,int)];HC=9*GG-11*np.outer(q,q);HP=44*np.eye(18,dtype=int)+11*A-2
 for i,fr in enumerate(W):
  nn=-(fr[anc]);fr0=int(ids[i]);vv=np.array([idx.get((fr0,int(s)//2,int(hi)),-1)for s,hi in zip(cnt,dh)])
  L=np.c_[np.broadcast_to(nn,(len(cnt),8)),NB];good=(vv>=0)&np.all((L@A+L)<=2,axis=1)
  good&=np.all((E[vv[:,None],zz[None,:]]&(1<<L))!=0,axis=1)
  for g0 in range(18):
   for h0 in range(g0):
    if need[g0,h0]==0:good&=~((L[:,g0]&L[:,h0]).astype(bool))
  selected=np.flatnonzero(good)
  if len(selected):
   L=L[selected];yy0=np.c_[np.broadcast_to(63*fr+7*qs,(len(L),12)),7-63*L[:,8:]];mm=nonneg(HC,yy0,196);ppp=nonneg(HP,11*L-2,42)
   if mm is None or ppp is None:return 'gram',None
   selected=selected[mm&ppp]
  if not len(selected)and sz[i]>0:return 'single',None
  if len(selected):opt.extend((i,int(m),int(vv[l]))for l,m in zip(selected,msk[selected]))
 op=np.array(opt);u0,m,rr=op.T;B=np.c_[-W[u0][:,anc],(m[:,None]>>np.arange(10))&1];raw=ids[u0];fw=W[u0];I=(w[raw]==-2);XF=x[rr];YF=y[rr];OS=(cnt if False else B[:,8:].sum(1)//2);truth=np.c_[F,x[zz],y[zz]];field=np.c_[fw,XF,YF];qf=np.r_[qs,7-t,3];R=[];rhs=[];eq=[]
 def add(a,b,eq0=True):
  a=np.asarray(a,dtype=int)
  if not a.any() and (b==0 or (not eq0 and b>=0)):return
  R.append(a);rhs.append(int(b));eq.append(eq0)
 for ii0 in np.unique(ids):add(raw==ii0,N[ii0])
 for i,nf in enumerate(sz):
  if nf>0:add(u0==i,nf)
  elif nf<0 and ub[i]<N[ids[i]]:add(u0==i,ub[i],False)
 topk=ik
 for i in range(18):
  add(B[:,i],need[i,i])
  for l in range(i):add(B[:,i]*B[:,l],need[i,l])
  for v in range(14):add(B[:,i]*field[:,v],-4*truth[i,v]-2*qf[v]-A[i]@truth[:,v])
  add(B[:,i]*I,di[zz[i]]-A[i]@(np.r_[(w[:8]==-2),np.zeros(10,bool)]))
  add(B[:,i]*OS,10+6*int(i>=8)-u[zz[i]]-A[i]@u[zz])
  if i>=8:add(B[:,i]*(OS==2),2-u[zz[i]]-A[i]@(u[zz]==2))
 add(OS==2,5-e//4-sum(u[zz]==2))
 add(XF,-11*(7-t)-sum(x[zz]));add(YF,-33-sum(y[zz]))
 for v,cv in [(XF,xx),(YF,yy)]:
  ancvv=x[zz]if v is XF else y[zz]
  for i in range(8):add(v*fw[:,i],cv[i]-F[:,i]@ancvv)
 for vv,cv,ancvv in [(XF*XF,57+t+2*t*t-14*ik,x[zz]**2),(YF*YF,117-6*t-7*e//2,y[zz]**2),(XF*YF,83-14*t+7*(2*ep+a-e)//2,x[zz]*y[zz])]:add(vv,cv-sum(ancvv))
 R=csr_matrix(np.array(R,int));rhs=np.array(rhs,int);eq=np.array(eq,bool);hi=ub[u0]
 p=propagate(R,rhs,eq,hi)
 if isinstance(p,str):return 'bounds',p
 lo,hi=p;use=hi>lo
 return 'priced',(R[:,use].tocsr(),rhs-R@lo,eq,(hi-lo)[use])
