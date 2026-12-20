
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
  H=np.r_[np.eye(12,dtype=int)[a]-np.eye(12,dtype=int)[b],np.eye(12,dtype=int)[c]-np.eye(12,dtype=int)[d],4 if mt else 3,-4 if mt else -3]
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
 for j,rv in [(a,r0),(b,-r0)]:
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
   t=(sum(pa)+sum(qa))%7;rn=([0,3] if t==0 and not mt else [0]) if t==0 else [1] if t==6 else [2] if t==1 else []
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


def phys(mt,inp,e,g,ret=False):
 idx,mult,(a,b,c,d),p,q,ve,vf,P,Q=inp;vR=np.zeros(12,int);vR[a]=1;vR[b]=-1;rm=np.zeros(12,int);rm[e]=1;rm[g]=-1
 ia=np.arange(12);bud=2-np.eye(12,dtype=int)-np.eye(12,dtype=int)[P]-np.eye(12,dtype=int)[Q];target= (3*vR-rm)%7
 pm=np.array([x for x in combinations(range(12),2)if P[x[0]]!=x[1]]);qm=np.array([x for x in combinations(range(12),2)if Q[x[0]]!=x[1]])
 sp=np.repeat(pm,60,axis=0);sq=np.tile(qm,(60,1))
 # supports p/q within-shore pairs exactly once
 rr=[];cc=[];value=[];R={};y=[];cn=0
 def row(k,v):
  assert k not in R;R[k]=len(y);y.append(int(v))
 for k in range(60):row(('p',k),1);row(('q',k),1)
 for i,j in product(range(12),repeat=2):row(('c',i,j),bud[i,j])
 for i in ia:row(('o',i),1);row(('i',i),1)
 for k1,(h0,h1,x,z) in enumerate([(a,c,e,g),(b,d,g,e)]):
  for k in ia:
   row(('pv',k1,k),2-int(k==h0)-int(k==P[h0])-int(k==h1)-int(k==x))
   row(('qv',k1,k),2-int(k==h1)-int(k==Q[h1])-int(k==h0))
 for h,z in enumerate([40,10,10,0] if mt else [41,9,9,1]):row(('r',h),z)
 if min(y)<0:return 'row',None
 def col(m):
  nonlocal cn
  rr.extend([R[k] for k in m]);cc.extend([cn]*len(m));value.extend([1]*len(m));cn+=1
 for i,j in product(range(12),repeat=2):
  if ((i==a)!=(j==c) or (i==b)!=(j==d)) or ((p[i]+q[j]-target[i])%7) or not bud[i,j]:continue
  A=[('o',i),('i',j),('c',i,j)]
  if i==e:A.append(('qv',0,j))
  if i==g:A.append(('qv',1,j))
  if all(y[R[k]]>0 for k in A):col(A)
 for h,rs in [(0,0),(1,1),(2,-1)]+([] if mt else [(3,0)]):
  feasible=(p[sp].sum(1)+q[sq].sum(1)+rs)%7==0
  ap=sp[feasible];aq=sq[feasible];rid=np.flatnonzero(feasible)
  for n,(v,w) in enumerate(zip(ap,aq)):
   x=rid[n]//60;z=rid[n]%60;C=[('p',x),('q',z),('r',h)]+[('c',i,j) for i,j in product(v,w)]
   ok=True
   for hidx,hn,hq,hm in [(0,a,c,e),(1,b,d,g)]:
    inR=int(h in ([1,3]if hidx==0 else [2,3])); nn=int(hn in v)+int(hq in w)
    if inR:
     if nn>1:ok=False;break
     C.extend([('pv',hidx,i)for i in v]+[('qv',hidx,j)for j in w])
    if nn+int(mt and h>0 and not inR)>2-inR:ok=False;break
    # P_i,Q_i edges, when selected, can't have both their known opposite-colour and R neighbors selected
    if inR and hn in v and hn in w:ok=False;break
    if inR and hq in v and hq in w:ok=False;break
   if ok and all(y[R[k]]>0 for k in C):col(C)
 if not cn:return 'row',None
 A=coo_matrix((value,(rr,cc)),shape=(len(y),cn)).tocsr();y=np.array(y,int)
 if np.any(np.asarray(A.sum(axis=1)).ravel()<y):return 'row',None
 return 'LP',(A,y,np.ones(cn,dtype=int))


def pis(mt,inp,e,g):
 idx,mult,(a,b,c,d),p,q,ve,vf,P,Q=inp;R=np.zeros(12,int);s=np.zeros(12,int);R[a]=1;R[b]=-1;s[e]=1;s[g]=-1;tar=(3*R-s-p)%7
 rem=set(range(12))-{a,b};dst=set(range(12))-{c,d}
 slot=np.full(12,-1,int);slot[a]=c;slot[b]=d
 def rec(rem,dst):
  if not rem:yield tuple(slot);return
  i=min(rem,key=lambda i:sum(q[j]==tar[i] for j in dst))
  for j in dst:
   if q[j]!=tar[i] or (int(i==j)+int(P[i]==j)+int(Q[j]==i)>1):continue
   slot[i]=j;yield from rec(rem-{i},dst-{j})
 for pi in rec(rem,dst):yield pi

def casekey(pt,inp):
 idx,mult,ab,p,q,ve,vf,P,Q=inp
 return '.'.join(map(str,pt))+':'+str(idx)+':'+''.join(map(str,p))+':'+''.join(map(str,q))
def verify_w(data,proof):
 A,b,u=data;ii,zz,reported=proof
 assert len(ii)==len(set(ii)) and len(ii)==len(zz) and all(0<=int(i)<len(b)for i in ii)
 w=[0]*len(b)
 for i,z in zip(ii,zz):w[i]=int(z)
 # Python unbounded integers, including products with the finite column caps.
 left=sum(v*int(t)for v,t in zip(w,b));B=A.tocsc();right=0
 for c in range(B.shape[1]):
  z=sum(w[int(i)]*int(m) for i,m in zip(B.indices[B.indptr[c]:B.indptr[c+1]],B.data[B.indptr[c]:B.indptr[c+1]]))
  right+=int(u[c])*max(z,0)
 assert left-right==reported and reported>0
def run(pt,rc):
 P,Q,g,A=setup(pt);group={tuple(range(12))};todo=list(group)
 while todo:
  a=todo.pop()
  for b in g:
   c=tuple(b[i]for i in a)
   if c not in group:group.add(c);todo.append(c)
 ctot=Counter();raw=[];used=set();left=[];readn=0
 for inp in decomp(pt,True,gen=True):
  id=casekey(pt,inp);idx,m,ab,p,q,ve,vf,P,Q=inp
  assert id not in used;used.add(id);readn+=1;a,b,c,d=ab
  stageA,I,_=assess(True,inp);proof=rc['cert'].get(id)
  if stageA!='LP':
   assert not proof;ctot['A-'+stageA]+=1;continue
  if proof and proof[0]=='A':verify_w(I,proof[1]);ctot['A-cert']+=1;continue
  stageB,I=phys(True,inp,b,a)
  if stageB!='LP':
   assert not proof;ctot['B-'+stageB]+=1;continue
  if proof:
   assert proof[0]=='B';verify_w(I,proof[1]);ctot['B-cert']+=1;continue
  left.append(id);ctot['open']+=1
  for pi in pis(True,inp,b,a):
   assert P[a]!=b and Q[c]!=d and not ({a,b}&{c,d}), (a,b,c,d,P[a],Q[c])
   raw.append((tuple(map(int,pi)),tuple(sorted((int(a),int(b))))))
 assert ctot==rc['counts'] and left==rc['open'] and not(set(rc['cert'])-used)
 inputs=set(raw);D=defaultdict(set);orbs=set();norb=0
 for pi,edge in sorted(inputs):
  oo=set()
  for h in group:
   x=[0]*12
   for k in range(12):x[h[k]]=h[pi[k]]
   x=tuple(x);oo.add(x);D[x].add(tuple(sorted(h[k]for k in edge)))
  if pi not in orbs:norb+=1;orbs.update(oo)
 assert len(orbs)==len(D) and all(len(S)==1 for S in D.values())
 return (readn,ctot,len(raw),len(inputs),norb,len(D))
def main(B):
 total=np.zeros(6,dtype=int)
 for p in parts(6):
  n,c,raw,inp,orb,labels=run(p,B[''.join(map(str,p))]);line=(n,c['open'],raw,inp,orb,labels);total+=line;print('MATE',p,'inputs,surviving fields,field-permutations,marked sources,permutation orbits,labelled permutations:',line,'filters',dict(c))
 assert tuple(total)==(64,27,476,470,70,1838),tuple(total)
 print('every exceptional labelled permutation designates at most one physical mate pair')
if __name__=='__main__':
 import pathlib,json
 p=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).with_name('2026-12-20-rank38-axis-mate-duplicates-certificates.json')
 main(json.loads(p.read_text()))
