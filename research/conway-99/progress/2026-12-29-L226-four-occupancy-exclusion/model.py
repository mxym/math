import itertools as it, numpy as np
from collections import Counter
from functools import cache
cases=[(11,3),(14,2),(14,1),(15,1),(16,1)]
@cache
def rows(n,c):
 if not c:return [()] if n==0 else []
 return [(i,*z) for i in range(min(n,c[0])+1) for z in rows(n-i,c[1:])]
def tables(r,c):
 if not r:
  if not any(c):yield ()
  return
 for row in rows(r[0],c):
  for z in tables(r[1:],tuple(a-b for a,b in zip(c,row))):yield (row,*z)
def orbit(T,swap):
 ps=[(0,1,2,3),(0,2,1,3)]
 return min(tuple(tuple(T[p[i]][q[j]]if not a else T[q[j]][p[i]] for j in range(4))for i in range(4))for p,q,a in it.product(ps,ps,range(1+int(swap))))
def iter0():
 for sA,rA in cases[:1]:
  for sB,rB in cases:
   for n in range(max(20-rA,20-rB),20):
    u=(n-20+rA,10-rA,10-rA,rA);v=(n-20+rB,10-rB,10-rB,rB)
    for T in tables(u,v):
     if orbit(T,sA==sB and rA==rB)!=T:continue
     r=[sum(T[i][j] for i in range(4)for j in range(4) if (i&a)and(j&b)) for a,b in it.product([1,2],repeat=2)]
     if min(r)<1 or max(r)>6:continue
     yield sA,sB,rA,rB,n,T,r

import math,json
def build(s,u,ra,rb,N,T,r,dp,dh):
 dq=18-s-ra-dp;dz=18-u-rb-dh;ds=[dp,dq,dh,dz]
 masks=[(i,j)for i,j in it.product(range(4),repeat=2)if T[i][j]];m=len(masks);ns=[T[i][j]for i,j in masks]
 edges=[(i,j)for i,J in enumerate(masks)for j,K in enumerate(masks)if j>=i and ns[i]*ns[j]>(i==j) and not (J[0]&K[0] or J[1]&K[1])]
 ed={p:k for k,p in enumerate(edges)};names=[('e',i,j) for i,j in edges]; tot=len(edges);mT=tot
 bins=[] 
 for v,d in enumerate(ds):
  sizes=[2+d,4-d,4-d,d];codes=[]
  for j,k in it.combinations_with_replacement(range(4),2):
   cap=sizes[j]*sizes[k]if j!=k else math.comb(sizes[j],2)
   if cap:codes.append((j,k,cap))
  bins.append(codes)
 xx={}
 for i,J in enumerate(masks):
  for v,bs in enumerate(bins):
   M=J[v//2]
   for j,k,h in bs:
    if (k|j)&M:continue
    xx[i,v,j,k]=tot;names.append(('x',i,v,j,k));tot+=1
 rows=[];rhs=[];eq=[];lh=[]
 def new():return np.zeros(tot,dtype=int)
 for i,J in enumerate(masks):
  D=new();each=[new()for _ in range(4)]
  for (a,b),v in ed.items():
   for t,k in [(a,b),(b,a)]:
    if i!=t:continue
    D[v]+=1
    for z,(h,b1) in enumerate([(0,1),(0,2),(1,1),(1,2)]):
     if masks[k][h]&b1:each[z][v]+=1
  # Six W contacts total; between each group linear degree <= 6
  rows.append(D);rhs.append(6*ns[i])
  for v,bs in enumerate(bins):
   Q=new()
   for j,k,cap in bs:
    key=(i,v,j,k)
    if key not in xx:continue
    h=xx[key];Q[h]=1
    for a,bit in enumerate([1,2]):
     each[v//2*2+a][h]+=bool(j&bit)+bool(k&bit)
   eq.append(Q);lh.append(ns[i])
  for z,(a,b) in enumerate([(0,1),(0,2),(1,1),(1,2)]):
   eq.append(each[z]);lh.append(0 if J[a]&b else 4*ns[i])
 for v,bs in enumerate(bins):
  for j,k,cap in bs:
   t=new()
   for i in range(m):
    if (i,v,j,k)in xx:t[xx[i,v,j,k]]=1
   rows.append(t);rhs.append(cap)
 for (i,j),h in ed.items():
  t=new();t[h]=1;rows.append(t);rhs.append(ns[i]*ns[j]if i!=j else math.comb(ns[i],2))
 # Number of private far-far edges for an s11 side is exactly 12 plus #inter-tip edges <=5.
 for z,V in enumerate((s,u)):
  if V==11:
   e=new()
   for (i,j),h in ed.items():
    if {masks[i][z],masks[j][z]}=={1,2}:e[h]=1
   rows.extend([e,-e]);rhs.extend([17,-12])
 # Optional bilateral 2nd moment cone over station sums of each T type, corners, all four leaves, four fields, 1
 # Fixed physical Gram has bottom for singletons corner/leaf, aggregate T populated with n copies.
 S=8+m;dg=np.r_[np.ones(8,dtype=int),ns];G=np.zeros((S+5,S+5),int);E=np.zeros((S,S),int)
 for i,j in it.product(range(2),range(2)):
  h=2+i*2+j+2
  for x,y in [(i,j+2),(i,h),(j+2,h)]:E[x,y]=E[y,x]=1
 G[:S,:S]=2*np.outer(dg,dg)+21*np.diag(dg)-7*E
 fs=np.array([[1,1,-1,-1,*[-1]*4,*[-int(bool(i&b)) for i,j in masks]] for b in (1,2)]+[[-1,-1,1,1,*[-1]*4,*[-int(bool(j&b))for i,j in masks]]for b in(1,2)])
 G[S:S+4,:S]=(7*fs+4)*dg;G[:S,S:S+4]=G[S:S+4,:S].T
 G[S:S+4,S:S+4]=np.array([[26,26-s,r[0],r[1]],[26-s,26,r[2],r[3]],[r[0],r[2],26,26-u],[r[1],r[3],26-u,26]])
 G[-1,:S]=-11*dg;G[:S,-1]=-11*dg;G[-1,S:S+4]=-22;G[S:S+4,-1]=-22;G[-1,-1]=99
 return names,masks,ds,new,ed,rows,rhs,eq,lh,G
from itertools import product
def effects(model,n,T):
 names,C,ds,new,ed,rows,rhs,eq,lh,G=model
 ns=np.array([T[a][b]for a,b in C]);tot=len(names);tags=['rW']+[('W',i)for i in range(len(C))]+[(z,i)for z in range(4)for i in range(4) if [2+ds[z],4-ds[z],4-ds[z],ds[z]][i]]
 ts=np.array([51-n,*ns,*[x for d in ds for x in (2+d,4-d,4-d,d)if x]])
 hit=np.array([[bool(c[j//2]&(1<<(j%2)))for j in range(4)]for c in C],int)
 # (field, region, coefficients,including constant); likewise squared target
 num=np.zeros((4,len(tags),tot+1),dtype=int)
 for k,N in enumerate(names):
  if N[0]=='e':
   a,b=N[1:]
   for i,j in [(a,b),(b,a)]:
    num[:,tags.index(('W',i)),k]+=hit[j]
    num[:,0,k]-=hit[j]
  else:
   i,z,a,b=N[1:]
   for j in a,b:num[:,tags.index((z,j)),k]+=hit[i]
 num[:,0,-1]=60
 S=hit.T@np.diag(ns)@hit
 assert np.array_equal(S.diagonal(),[10]*4)
 norms=np.zeros((4,4,tot+1),dtype=int)
 norms[:,:,-1]=12*S+200
 for (i,j),k in ed.items():
  b=np.outer(hit[i],hit[j]);norms[:,:,k]=-b-b.T
 codes=np.array([z for z in product((-1,0,1),repeat=4)if next((v for v in z if v),-1)==1])
 fn=np.tensordot(codes,num,axes=(1,0));goal=np.einsum('ki,kj,ijz->kz',codes,codes,norms,optimize=True)
 return tags,ts,fn,goal,codes
sh=list(iter0())
def shortmodel(i,p,h,w,cs):
 s,u,ra,rb,n,T,r=sh[i];mod=build(*sh[i],p,h)
 names,C,ds,new,ed,rows,bs,eq,es,G=mod
 if w is not None:
  for x,b in zip(ed.values(),w):
   v=new();v[x]=1;eq.append(v);es.append(b)
 aff0=len(rows)
 if any(cc[0]=='c' for cc in cs):tags,ns,fn,goal,_=effects(mod,n,T)
 for c in cs:
  if c[0]=='p':
   q=np.array(c[1],dtype=np.int64);row=new()
   for (a,b),z in ed.items():row[z]=14*q[8+a]*q[8+b]
   B=int(q@G@q)
  else:
   h_,k=c[1],np.array(c[2]);v=(2*k+1)@fn[h_]-goal[h_];B=int((k*(k+1))@ns-v[-1]);row=v[:-1]
  rows.append(row);bs.append(B)
 ub=[]
 for name in names:
  if name[0]=='x':ub.append(T[C[name[1]][0]][C[name[1]][1]])
  else:
   _,a,k=name;x=T[C[a][0]][C[a][1]];y=T[C[k][0]][C[k][1]];ub.append(x*y if a!=k else math.comb(x,2))
 return np.array(rows+eq,dtype=np.int64),np.array(bs+es,dtype=np.int64),len(rows),aff0,ub
@cache
def opG(s,u,r,labels,ev):
 n=8+len(labels);E=np.zeros((n,n),dtype=int)
 for i in (0,1):
  for j in (2,3):
   v=4+2*i+j-2;E[i,j]=E[j,i]=E[i,v]=E[v,i]=E[j,v]=E[v,j]=1
 for x,y in ev:E[x+8,y+8]=E[8+y,8+x]=1
 fields=np.array([[1,1,-1,-1,*[-1]*4,*[-int(bool(i&bit)) for i,j in labels]] for bit in (1,2)]+[[-1,-1,1,1,*[-1]*4,*[-int(bool(j&bit)) for i,j in labels]]for bit in (1,2)])
 B=np.zeros((4,4),int);np.fill_diagonal(B,26);B[0,1]=B[1,0]=26-s;B[2,3]=B[3,2]=26-u;B[:2,2:]=np.array(r).reshape(2,2);B[2:,:2]=B[:2,2:].T
 G=np.block([[2*np.ones((n,n),int)+21*np.eye(n,dtype=int)-7*E,(7*fields+4).T,np.full((n,1),-11)],[(7*fields+4),B,np.full((4,1),-22)],[np.full((1,n),-11),np.full((1,4),-22),np.array([[99]])]])
 V=np.vstack([3*np.eye(n,dtype=int)-E, fields,np.ones((1,n),int)])
 names=['p','q','h','z','ph','pz','qh','qz']+[f'R{j}' for j in range(len(labels))]+['b1','b2','d1','d2','1']
 return G,V,E,names,np.array([1]*n+[2]*4+[-9])
def charges(i,j,ne,member,which,holes,dual):
 # explicit triangle/degree check for t in a side's double. 4 tip contacts distributed 
 # among (absent, only1, only2, both), one per location; only as a loose initial prune
 bb=[(ne[dual.index(v)] if v in dual else None) for v in holes]
 for a in it.product([0,1],repeat=sum(k is None for k in bb)):
  aa=iter(a);vv=[next(aa)if x is None else x for x in bb]
  d1=sum(z for z,v in zip(vv,holes) if v[which]&1);d2=sum(z for z,v in zip(vv,holes) if v[which]&2)
  if (j&1 and d1)or(j&2 and d2): continue
  x1=0 if j&1 else 4-d1;x2=0 if j&2 else 4-d2
  if min(x1,x2)>=0 and max(0,x1+x2-4)<=member:return True
 return False
def iterate(s,u,rA,rB,n,T,r):
 labels=tuple([(i,j,k) for i,j in it.product(range(4),repeat=2)for k in range(T[i][j])])
 RR=[v for v in labels if v[0]==3 or v[1]==3]
 pairs=[(i,j) for i,j in it.combinations(range(len(RR)),2) if not(RR[i][0]&RR[j][0]or RR[i][1]&RR[j][1])]
 for mask in range(1<<len(pairs)):
  ev=tuple((i,j)for k,(i,j)in enumerate(pairs)if mask>>k&1);go=1
  for p,t in enumerate(RR):
   ne=[int((min(p,v),max(p,v)) in ev)for v in range(len(RR))]
   for a in (0,1):
    if t[a]!=3:continue
    h=[v for v in labels if not v[a]]
    if not charges(p,t[1-a],ne,(18-u-rB)if a==0 else (18-s-rA),1-a,h,RR):go=0;break
   if not go:break
  if go:yield RR,ev
@cache
def graphs(n,m):
 out={}
 for R in it.combinations_with_replacement(range(1<<n),n):
  if sum(t.bit_count()for t in R)!=m:continue
  if any((a&b).bit_count()>2 for a,b in it.combinations(R,2)):continue
  tr=[sum((r>>j&1)<<i for i,r in enumerate(R))for j in range(n)]
  if any((a&b).bit_count()>2 for a,b in it.combinations(tr,2)):continue
  perm=lambda w,p:sum((w>>p[k]&1)<<k for k in range(n))
  K=min(tuple(sorted(perm(r,p)for r in R))for p in it.permutations(range(n)))
  if K!=R:continue
  out[R]=[(i,j)for i,r in enumerate(R)for j in range(n)if r>>j&1]
 return out
def boards(w):
 s,u,ra,rb,n,T,r=list(it.islice(iter0(),56,57))[0];mm=tuple((i,j) for i,j in it.product(range(4),repeat=2)for t in range(T[i][j]));eta=tuple(8+i for i in range(n));G0,V,E,l,q=opG(s,u,tuple(r),mm,());C=[v for v in [(0,3),(3,0),(1,1),(2,2),(1,2),(2,1)]];slots=[[i+8 for i,M in enumerate(mm)if M==c]for c in C]
 for g in it.product(*(graphs(n,e).items()for n,e in zip((2,3,4),w))):
  ed=[(x,y)for k,(_,z)in enumerate(g)for a,b in z for x,y in [(slots[2*k][a],slots[2*k+1][b])]]
  G=G0.copy()
  for a,b in ed:G[a,b]-=7;G[b,a]-=7
  yield tuple(z[0] for z in g),G
