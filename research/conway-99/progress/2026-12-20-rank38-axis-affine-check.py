
import numpy as np, itertools,sys,json,time
from collections import Counter,defaultdict
def parts(n,a=1):
 if n==0:yield ()
 for k in range(a,n+1):
  for t in parts(n-k,k):yield(k,)+t
def setup(pt):
 P=np.arange(12)^1;Q=np.zeros(12,dtype=int);B=[];g=[];u=0
 for b in pt:
  m=2*b;bs=tuple(range(u,u+m));B.append(bs)
  for j in range(m):Q[u+j]=u+((j+1) if j%2 else j-1)%m
  for f in (lambda j:(j+2)%m,lambda j:(1-j)%m):
   a=np.arange(12);a[bs[0]:bs[-1]+1]=[u+f(j)for j in range(m)];g.append(tuple(a))
  u+=m
 for i in range(1,len(B)):
  if len(B[i])==len(B[i-1]):
   a=list(range(12))
   for j,k in zip(B[i],B[i-1]):a[j],a[k]=k,j
   g.append(tuple(a))
 I=np.eye(12,dtype=int);A=np.block([[3*I-I[P],-I],[-I,3*I-I[Q]]]);return P,Q,g,A
def labels(g):
 seen=set();tu=[]
 for a,b in itertools.permutations(range(12),2):
  for c,d in itertools.permutations(range(12),2):
   v=(a,b,c,d)
   if v in seen:continue
   new=[v];seen.add(v);size=0
   while new:
    x=new.pop();size+=1
    for z in [tuple(t[i] for i in x) for t in g]+[(x[1],x[0],x[3],x[2])]:
     if z not in seen:seen.add(z);new.append(z)
   tu.append((v,size))
 assert len(seen)==17424
 return tu
def rref(A):
 u=np.c_[A,np.eye(A.shape[0],dtype=int)]%7;pp=[];n=A.shape[1]
 for j in range(n):
  k=len(pp);idx=np.flatnonzero(u[k:,j])
  if not len(idx):continue
  i=k+idx[0];u[[i,k]]=u[[k,i]];u[k]=u[k]*pow(int(u[k,j]),-1,7)%7;v=u[:,j].copy();v[k]=0;u=(u-v[:,None]*u[k])%7;pp.append(j)
 t=len(pp);J=np.zeros((n,A.shape[0]),int);J[pp]=u[:t,n:];free=[i for i in range(n)if i not in pp];K=np.zeros((n,len(free)),int);K[free]=np.eye(len(free),dtype=int);K[pp]=-u[:t,free]%7
 return J,K,u[t:,n:]
def decomp(pt,mt,gen=False):
 P,Q,g,A=setup(pt);vv=labels(g);X=[];total=Counter(); hist=Counter();rec=[]
 for idx,((a,b,c,d),mult) in enumerate(vv):
  # The four special sites: P-transverse for R+=a,R-=b; Q-transverse at c,d. May coincide as numbers but not as physical sites.
  H=np.r_[UU*np.eye(12,dtype=int)[a]+VV*np.eye(12,dtype=int)[b],UU*np.eye(12,dtype=int)[c]+VV*np.eye(12,dtype=int)[d],3*UU-VV,3*VV-UU]
  ex=np.zeros((2,24),int);ex[0,[a,12+c]]=1;ex[1,[b,12+d]]=1
  J,K,U=rref(np.r_[A,ex])
  if np.any(U@H%7):continue
  cols=K.shape[1];t=J@H%7;Y=(t+np.array(list(itertools.product(range(7),repeat=cols)),int).reshape(-1,cols)@K.T)%7 if cols else t[None,:]
  total['solrows']+=len(Y);total['solsources']+=1;hist[cols]+=1
  for y in Y:
   p=y[:12];q=y[12:];pa=np.bincount((-np.delete(p,[a,b]))%7,minlength=7);qb=np.bincount(np.delete(q,[c,d]),minlength=7);del0=qb-pa
   if mt:
    opts=[(-1,-1)] if not np.any(del0) else []
   else:
    opts=[]
    for ve in np.flatnonzero(pa):
     for vf in np.flatnonzero(pa):
      if vf==ve and pa[ve]<2:continue
      diff=np.zeros(7,dtype=int);diff[ve]-=1;diff[vf]-=1;diff[(ve-1)%7]+=1;diff[(vf+1)%7]+=1
      if np.array_equal(diff,del0):opts.append((int((-ve)%7),int((-vf)%7)))
   if not opts:continue
   total['histrows']+=1;total['histopts']+=len(opts)
   # reject physically negative counts on P_i,Q_j whose corresponding R partner is already fixed
   # raw common in old P and Q + direct edge + R; nonspecial permutation unknown here.
   if any(sum([i==j,P[i]==j,Q[j]==i])+int((i,j)in[(a,c),(b,d)])>2 for i in range(12)for j in (i,int(P[i]),int(Q[i]))):continue
   # R endpoints also forced: min cross(P_i,R_a) and Q similarly, but R mates (and Q mate image) of a,b are unknown if not paired.
   if mt and (P[a]==b and c==b or P[b]==a and d==a or Q[c]==d and a==d or Q[d]==c and b==c):continue
   for ve,vf in opts:
    if gen:yield (idx,mult,(a,b,c,d),p,q,ve,vf,P,Q)
    total['physopts']+=1
 print('SOURCES',pt,int(mt),len(vv),dict(hist),dict(total),flush=True)

from scipy.sparse import coo_matrix
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,product
def cc(v,M):return Counter(tuple(sorted((int(v[i]),int(v[j])))) for i,j in combinations(range(12),2) if M[i]!=j)
def data(mt,ab,p,q,ve,vf,P,Q):
 a,b,c,d=ab;r0=4 if mt else 3;vn=np.bincount(p,minlength=7);wn=np.bincount(q,minlength=7);PQ=2*vn[:,None]*wn[None,:];T=np.arange(12);np.add.at(PQ,(p,q),-1);np.add.at(PQ,(p,q[P]),-1);np.add.at(PQ,(p,q[Q]),-1)
 z=Counter((int(v),int(-v)%7) for v in p)
 for j,rv in [(a,3*UU-VV),(b,3*VV-UU)]:
  z[int(p[j]),int(-p[j])%7]-=1;z[int(p[j]),int(rv-p[j])%7]+=1
 if not mt:
  for u,rv in [(ve,-1),(vf,1)]:z[u,(-u)%7]-=1;z[u,(rv-u)%7]+=1
 if min(z.values())<0:return
 for j,v in z.items():PQ[j]-=v
 ppr=cc(p,P);qqr=cc(q,Q)
 PCR=[];QCR=[]
 for a0,c0,me,mq in [(a,c,p[b] if mt else ve,q[d] if mt else -1-ve),(b,d,p[a] if mt else vf,q[c] if mt else 1-vf)]:
  pr=2*vn.copy();qr=2*wn.copy();np.add.at(pr,[int(v)%7 for v in (p[a0],p[P[a0]],p[c0],me)],-1)
  np.add.at(qr,[int(v)%7 for v in (q[c0],q[Q[c0]],q[a0],mq)],-1)
  PCR.append(pr);QCR.append(qr)
 if PQ.min()<0 or any(z.min()<0 for z in PCR+QCR):return
 assert PQ.sum()==240 and all(z.sum()==20 for z in PCR+QCR)
 # zero R totals are consequences of per-word pairing degrees.
 rows={('p',*a):k for a,k in ppr.items()};rows.update({('q',*a):k for a,k in qqr.items()});rows.update({('pq',a,b):int(PQ[a,b]) for a,b in product(range(7),repeat=2)})
 for g,bank in [('pr',PCR),('qr',QCR)]:
  for h in range(2):
   for a in range(7):rows[g,a,h]=int(bank[h][a])
 rc=[40,10,10,0] if mt else [41,9,9,1]
 for h,n in enumerate(rc):rows['r',h]=n
 RR=[(0,0),(0,1),(1,0),(1,1)];x=[]
 for pa in ppr:
  for qa in qqr:
   if any(PQ[u,v]==0 for u in pa for v in qa):continue
   t=(sum(pa)+sum(qa))%7;rn=[h for h,tt in enumerate([0,UU,VV]) if (t+tt)%7==4]
   for h in rn:
    D=Counter([('p',*pa),('q',*qa),('r',h)])
    for u,v in product(pa,qa):D['pq',u,v]+=1
    for j in ([0] if h==1 else [1] if h==2 else [0,1] if h==3 else []):
     for u in pa:D['pr',u,j]+=1
     for u in qa:D['qr',u,j]+=1
    if all(rows[row]>=v for row,v in D.items()):x.append((pa,qa,h,D))
 return rows,x
def assess(mt,inp):
 idx,mult,ab,p,q,ve,vf,P,Q=inp;rr=data(mt,ab,p,q,ve,vf,P,Q)
 if rr is None:return 'neg',None,None
 rows,x=rr;R=[k for k,v in rows.items() if v];ids={v:i for i,v in enumerate(R)};y=np.array([rows[k] for k in R],int);rr=[];cc=[];vs=[];upper=[]
 for j,(*_,D) in enumerate(x):
  upper.append(min(rows[a]//v for a,v in D.items()))
  for a,v in D.items():rr.append(ids[a]);cc.append(j);vs.append(v)
 if not len(x):return 'row',None,None
 A=coo_matrix((vs,(rr,cc)),shape=(len(y),len(x))).tocsr();u=np.array(upper)
 if np.any(A@u<y):return 'row',None,None
 return 'LP',(A,y,u),None



def verify_w(data,proof):
 A,b,u=data;ii,zz,gap=proof
 assert len(ii)==len(zz)==len(set(ii)) and all(0<=i<len(b) for i in ii)
 w=[0]*len(b)
 for i,z in zip(ii,zz):w[i]=int(z)
 left=sum(k*int(y)for k,y in zip(w,b));right=0;C=A.tocsc()
 for j in range(C.shape[1]):
  z=sum(w[int(i)]*int(v)for i,v in zip(C.indices[C.indptr[j]:C.indptr[j+1]],C.data[C.indptr[j]:C.indptr[j+1]]))
  right+=int(u[j])*max(z,0)
 assert left-right==gap and gap>0
def main(db):
 global UU,VV
 totals=Counter()
 for pt in parts(6):
  pp=''.join(map(str,pt));ct=Counter()
  for UU in range(7):
   VV=(1-UU)%7;b=db[pp+'-'+str(UU)];cc=Counter();seen=set()
   for I in decomp(pt,True,gen=True):
    idx,m,(a,b0,c,d),p,q,_,_,P,Q=I;cc['hg']+=1
    assert UU==VV==4
    key=str(idx)+':'+''.join(map(str,p))+':'+''.join(map(str,q))
    if P[a]==b0 and Q[c]==d and (a,b0)==(c,d):
     cc['grid']+=1;continue
    aa,rr,_=assess(True,I)
    if aa!='LP':
     assert aa=='row' and key not in b['cert'];cc['Arow']+=1;continue
    assert key not in seen;seen.add(key);stage,cert=b['cert'][key];assert stage=='A'
    verify_w(rr,cert);cc['Ac']+=1
   assert cc==b['count'] and seen==set(b['cert']);ct.update(cc)
  totals.update(ct);print('AUGMENTED',pt,dict(ct),flush=True)
 assert dict(totals)=={'hg':355,'grid':331,'Arow':3,'Ac':21},dict(totals)
 print('ALL',dict(totals))
if __name__=='__main__':
 import pathlib,json
 p=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).with_name('2026-12-20-rank38-axis-affine-certificates.json')
 main(json.loads(p.read_text()))
