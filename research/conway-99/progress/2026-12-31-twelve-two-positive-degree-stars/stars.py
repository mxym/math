import numpy as np, itertools as it
import transfer as g
from scipy.sparse import coo_matrix
def csplit(F,n,m):
 W=F[:,4:].sum(1)-F[:,:4].sum(1);orig=[];nn=[]
 for i,k in enumerate(n):
  if W[i]==1:orig+=([i]*k);nn+=[1]*k
  else:orig.append(i);nn.append(k)
 Q=np.zeros((len(n),len(n)),int);Q[np.tril_indices(len(n))]=list(map(int,m));B=np.maximum(Q,Q.T)[np.ix_(orig,orig)]
 return F[orig],np.array(nn), ''.join(map(str,B[np.tril_indices(len(nn))]))
def packet(j,F,n,mask,ip,ts,pr):
 F,n,mask=csplit(F,n,mask);t=2;G=(F.T*n)@F;W=F[:,4:].sum(1)-F[:,:4].sum(1);O=W%2;pid=np.flatnonzero(W==1);e,ep,a,k=pr[ip];A,q=g.gram(t,F,n,G);A=g.complete(A,t,pr[ip]);M=np.zeros((12,12),int);M[:10,:10]=A;pi=np.c_[F[pid],-1+ep-np.array(ts),1-np.array(ts)]
 V=7*pi+2*q;M[10:,:10]=V;M[:10,10:]=V.T;M[10:,10:]=[[23,2-7*ep],[2-7*ep,23]];q=np.r_[q,1,1]
 E=np.zeros((len(n),len(n)),int);E[np.tril_indices(len(n))]=list(map(int,mask));E=np.maximum(E,E.T);rr=[]
 for i,(f,w,o)in enumerate(zip(F,W,O)):
  opts=[]
  for ta,hm in it.product(range(4),range(4)):
   hh=[hm&1,hm>>1];h=sum(hh);di=4+2*w+h-ta
   if (h>2*ta or 2*ta-h>10-int(w==-1)or not 0<=di<=14 or(w==-2 and di)):continue
   if i in pid:
    d=int(i==pid[1]); 
    if ts[d]!=ta or hm!=(ep<<(1-d)):continue
   if i<4 and (hh!=list(map(int,F[pid,i]<0))or 2*ta!=sum(n*(F[:,i]==-1)*O)):continue
   if 4<=i<8 and (ta or hm):continue
   if any(i!=pj and not(E[i,pj]>>hh[k]&1)for k,pj in enumerate(pid)):continue
   x=(w-3*o*w+2*h-2*ta)//2;y=(3*o-2*ta-w)//2;ds=[3 if i==p else -hh[d]for d,p in enumerate(pid)]
   opts.append([*f,x,y,*ds]); 
  rr.append(opts)
 return [j,ip,*ts,len(n),*q,*M.flat,*E.flat,*pid,*(v for l,N in zip(rr,n)for v in [N,len(l),*(p for z in l for p in z)])]
def prep(v):
 it0=iter(v);get=lambda n:np.array([next(it0)for _ in range(n)],int);j,ip,ta,tb,m=get(5);q=get(12);G=get(144).reshape(12,12);E=get(m*m).reshape(m,m);p=get(2);N=[];ss=[];R=[]
 for i in range(m):
  n,no=get(2);N.append(n)
  for u in range(no):ss.append(get(12));R.append(i)
 return (j,ip,ta,tb),q,G,E,p,np.array(N),np.array(ss),np.array(R)
def model(data,perm=None):
 key,q,G,E,p,N,ss,rr=data;t=2;m=len(N);F=np.array([ss[np.nonzero(rr==i)[0][0],:8]for i in range(m)]);orig=len(rr)
 if perm is not None:ind=np.nonzero(perm)[0];ss=ss[ind];rr=rr[ind]
 S=len(rr)
 if len(set(rr))<m:return None
 W=F[:,4:].sum(1)-F[:,:4].sum(1);O=W%2;P=(W==1)*1;I=(W==-2)*1;sig=np.c_[np.ones(m,int),F,O,P,I]
 sr=ss[:,:8];ws=W[rr];os=O[rr];tau=(3*os-ws)//2-ss[:,9]
 h=-(ss[:,10:].clip(max=0)).sum(axis=1);di=4+2*ws+h-tau;fext=np.c_[h,2*tau,di,ss[:,8],ss[:,9]];extsum=np.c_[12*P[rr]-h+4,12*O[rr]-2*tau+24,12*I[rr]-di+36,-4*ss[:,8]-2*q[8],-4*ss[:,9]-2*q[9]]
 rate=np.r_[14,-2*q[:8]];dual=np.c_[np.full(S,14),-4*ss[:,:8]-2*q[:8],2*tau,h,di];edge={};R=[];C=[];V=[];rhs=[];lo=[];hi=[];ncol=0
 def rows(values):
  k=len(rhs);rhs.extend(values);return np.arange(k,len(rhs))
 def col(l,h):
  z=len(lo);lo.append(l);hi.append(h);return z
 def add(c,r,v):
  if np.isscalar(r):
   if v:R.append(int(r));C.append(c);V.append(int(v))
  else:
   for i,x in zip(r,v):
    if x:R.append(int(i));C.append(c);V.append(int(x))
 mass=rows(N);loads=[rows(np.zeros(12,int))for _ in range(S)];extR=[rows(np.zeros(5,int))for _ in range(m)];sy={(j,i):rows([0])[0]for i in range(m)for j in range(i)};gm=rows([G[a,b]for a in range(12)for b in range(a+1)if a>=8]);counts=[]
 for k,(j,f)in enumerate(zip(rr,ss)):
  s=col(0,N[j]);counts.append(s);add(s,mass[j],1);add(s,loads[k],-dual[k]);add(s,extR[j],-extsum[k]);add(s,gm,[f[a]*f[b]for a in range(8,12)for b in range(a+1)])
 neg=F[:,4:]<0;seen=(F[:,:4]<0).astype(int)@(F[:4,4:]>0).astype(int);arcs=0
 for k,(j,f)in enumerate(zip(rr,ss)):
  for i in range(m):
   cap=N[i]-int(j==i);mask=E[i,j]
   if not cap:continue
   if (4<=i<8 and W[j])or(4<=j<8 and W[i])or(I[i] and I[j])or any(neg[i]&neg[j]&((seen[i]==0)|(seen[j]==0))):mask&=1
   if i in p:mask&=1<<(-f[10+int(i==p[1])])
   if not mask:
    eq=rows([0])[0];add(counts[k],eq,1);continue
   if not mask&2:continue
   cap=min(cap,14);c=col(0,cap*N[j]);add(c,loads[k],sig[i]);add(c,extR[i],fext[k]);arcs+=1
   if i<j:add(c,sy[i,j],1)
   if j<i:add(c,sy[j,i],-1)
   if mask==3:continue
   eq=rows([0])[0];add(c,eq,1);add(counts[k],eq,-cap)
   if mask&1:add(col(0,cap*N[j]),eq,1)
 M=coo_matrix((V,(R,C)),shape=(len(rhs),len(lo))).tocsc();return M,np.array(rhs),np.array(lo),np.array(hi)
