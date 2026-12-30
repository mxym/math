from histograms import *
from itertools import combinations_with_replacement
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from time import time
Q=[[0,0,8,6],[0,4,8,2],[2,4,4,4],[3,2,8,1]]
def LP(F,coupled):
 F=[x for x in F if x[0]]
 # keep duplicate I-sites from F separate by treating each record as its own role, even across identical labels.
 n=len(F);sz=[f[0]for f in F]
 def cls(f):
  _,m,role,c,W,V=f
  return 0 if W==-2 else 1 if W==-1 else 3 if V==-1 else 2
 C=[cls(f)for f in F]
 def b(f,i):
  _,m,role,c,W,V=f
  return int(role=='C' and (c-i)%2==1)-(m>>i&1)
 bb=[[b(f,i)for i in cs] for f in F]
 def corneigh(f,i):
  _,m,role,c,W,V=f
  if role=='C':return int((c-i)%2==1)
  if role=='L':return int(i==c or i==(c+1)%4)
  return int(role=='v' and c==i)
 cn=[[corneigh(f,i) for i in cs]for f in F]
 def iso(f,i):
  _,m,role,c,w,v=f
  return (m>>i&1)and(role=='f' or role=='v' and c==i)
 def capval(s,t):
  k=0
  for i in cs:
   if iso(F[s],i) and bb[t][i]==-1:return 0
   if iso(F[t],i) and bb[s][i]==-1:return 0
  if not Q[C[s]][C[t]] or not Q[C[t]][C[s]]:return 0
  if F[s][2]=='C' and not cn[t][F[s][3]] or F[t][2]=='C' and not cn[s][F[t][3]]:return 0
  if sum(a*b for a,b in zip(cn[s],cn[t]))>1:return 0
  if s==t:return sz[s]*(sz[s]-1)//2
  return sz[s]*sz[t]
 obs={};tg=[]
 def row(k,v):obs[k]=len(tg);tg.append(v)
 for s,(ns,m,role,c,w,V) in enumerate(F):
  for j in cs:row((s,'quota',j),ns*Q[C[s]][j])
  for i in cs:row((s,'sig',i),ns*(-4-4*bb[s][i]))
  for j in cs:
   row((s,'nbr',j),ns*cn[s][j])
   row((s,'twostep',j),ns*(14 if role=='C'and c==j else 2-cn[s][j]))
 cols=[];rv=[];vv=[];bds=[];ED={}
 for s,t in combinations_with_replacement(range(n),2):
  ub=capval(s,t)
  if not ub:continue
  ED[s,t]=ED[t,s]=len(bds)
  for u,v in [(s,t),(t,s)]:
   rs=[(obs[u,'quota',C[v]],1)]
   rs.extend((obs[u,'sig',i],bb[v][i]) for i in cs if bb[v][i])
   if F[v][2]=='C':rs.append((obs[u,'nbr',F[v][3]],1))
   rs.extend((obs[u,'twostep',j],1)for j in cs if cn[v][j])
   rv.extend(i for i,z in rs);vv.extend(z for i,z in rs);cols.extend([len(bds)]*len(rs))
  bds.append((0,ub))
 A=coo_matrix((vv,(rv,cols)),shape=(len(tg),len(bds))).tocsc()
 if not coupled:
  from scipy.sparse import csr_matrix
  return A,tg,csr_matrix((0,len(bds))),[],bds
 # Couple the actual bicolored 66 rows to the eleven labeled independent sites, tracking the double-covered pair design.
 from scipy.sparse import hstack,vstack,csr_matrix
 ig=[s for s in range(n) if C[s]==0];assert len(ig)==11 and all(sz[s]==1 for s in ig)
 C0=[s for s in range(n)if F[s][2]=='C'];Z=[s for s in range(n)if C[s]>=2 and F[s][2]!='C']
 for a in C0:assert sz[a]==1
 N0={a:set(t for t in ig if cn[t][F[a][3]]) for a in C0}
 pr=dict(((s,t),2-sum(s in N0[a]and t in N0[a]for a in C0))for s,t in itertools.combinations(ig,2))
 nb=len(bds);R=[];T=[];nz=[];nd=[];Bbound=[]
 def newrow(k,v):R.append(k);T.append(v);return len(R)-1
 ri={};rr=[];jj=[];dd=[]
 for x in Z:
  ri['B',x]=newrow(('B',x),sz[x])
  for t in ig:
   ri['IB',t,x]=newrow(('IB',t,x),0)
   if (t,x)in ED:rr.append(ri['IB',t,x]);jj.append(ED[t,x]);dd.append(-1)
 for p in pr:ri['pair',*p]=newrow(('pair',*p),pr[p])
 UC=[];ucv=[];ucr=[];ucj=[];ucd=[];ui={}
 for t in itertools.combinations(ig,3):
  ui[t]=len(ucv);ucv.append(1-sum(N0[a]==set(t)for a in C0))
 for c in cs:
  for p in pr:
   ui['W',c,*p]=len(ucv);ucv.append(1-sum(set(p)<=N0[a] for a in C0 if cn[a][c]))
 for x in Z:
  siz,m,role,c,w,v=F[x];k=C[x]
  for S in itertools.combinations(ig,k):
   pairs=list(itertools.combinations(S,2))
   if any(pr[p]<=0 for p in pairs)or any((t,x)not in ED for t in S):continue
   if any(sum(i in N0[a]for i in S)+int(role=='v' and (c-F[a][3])%2==1)>2-cn[x][F[a][3]] for a in C0):continue
   # Each station x has exactly 4+4b_i(x)+#pos_i~x negative neighbors, including known corners and its chosen I-neighbors.
   if any(sum(bb[t][i]<0 for t in S)+sum(cn[x][F[a][3]] for a in C0 if bb[a][i]<0)>4+4*bb[x][i]+sum(cn[x][F[a][3]] for a in C0 if bb[a][i]>0) for i in cs):continue
   # The four leaves are individual I-sites. An ordinary tip meeting a leaf must be that leaf's forced single-color tip.
   if role=='v':
    hits=[F[t][3]for t in S if F[t][2]=='L']
    if len(hits)>1 or any(l in (c,(c-1)%4)for l in hits):continue
    if hits and not m>>next(i for i in cs if (c-i)%2 and hits[0]in(i,(i-1)%4))&1:continue
   j=nb+len(Bbound);Bbound.append((0,min(siz,1 if k==3 else 2)))
   ids=[ri['B',x]]+[ri['IB',t,x]for t in S]+[ri['pair',*p]for p in pairs]
   rr.extend(ids);jj.extend([j]*len(ids));dd.extend([1]*len(ids))
   ids=([ui[S]] if k==3 else [])+([ui['W',c,*p]for p in pairs] if role=='v' else [])
   ucr.extend(ids);ucj.extend([j]*len(ids));ucd.extend([1]*len(ids))
 NN=nb+len(Bbound)
 A=vstack([hstack([A,csr_matrix((A.shape[0],len(Bbound)))]),coo_matrix((dd,(rr,jj)),shape=(len(T),NN))],format='csc')
 Umat=coo_matrix((ucd,(ucr,ucj)),shape=(len(ucv),NN)).tocsc()
 tg=tg+T;bds=bds+Bbound
 return A,tg,Umat,ucv,bds
