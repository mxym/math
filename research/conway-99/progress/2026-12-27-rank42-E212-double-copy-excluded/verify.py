from itertools import combinations
from itertools import product,combinations_with_replacement
from collections import Counter
from math import comb
from functools import cache
A0=[(1,8),(1,9),(1,10),(2,6),(2,8),(2,9),(2,10)]
def cutsquare(c,n):
 # Fold charge to -4..4 by adding d*1: new charge c-9d, norm n-22cd+99d².
 d=(c+4)//9;a=abs(c-9*d);N=n-22*c*d+99*d*d
 return N>=0 and (N==0 if a==0 and N==0 else N>=[22,23,28,33,46][a]) and N%2==a%2 and (a,N) not in {(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,22),(2,24),(2,26),(3,35),(3,37),(4,44)}
def inventories():
 for ty,k in A0:
  # norms=2+11+2k (one -1), 2+17+2k (two doubles).
  n=13+2*k if ty==1 else 19+2*k
  fix=[-1] if ty==1 else [-2,2];nr=11-len(fix)
  for aa,wt,tt in [(1,0,t) for t in range(3)]+[(0,3,0),(0,4,0),(0,4,1)]:
   if aa: ur=0;un=12-2*tt;rp=4;rn=3+2*tt
   else:ur=wt;un=wt+4-2*tt;rp=6-wt;rn=11-wt+2*tt
   for rs in product([-1,0,1],repeat=len(fix)):
    if aa and any(x==2 and y==-1 or x==-2 and y==1 for x,y in zip(fix,rs)):continue
    neg=rn-rs.count(-1);pos=rp-rs.count(1);zero=nr-neg-pos
    if min(neg,pos,zero)<0:continue
    for a,b,p,m in product(range(ur+1),range(ur+1),range(k+1),range(k+1)):
     pp=[a,ur-a-b,b];mm=[p,un-p-m,m];zz=[w-u-v for w,u,v in zip((k,24-2*k,k),pp,mm)]
     if min(*pp,*mm,*zz)<0:continue
     cats=[('A',0,aa,2)]+[('C',1,-1,tt),('C',1,0,2-tt)]
     for gv,pc,nc,zc in zip([-1,0,1],pp,mm,zz):
      cats.extend([('U',gv,1,pc),('U',gv,-1,nc),('U',gv,0,zc)])
     cats.extend([('R',gv,sg,1)for gv,sg in zip(fix,rs)])
     cats.extend([('R',1,-1,neg),('R',1,1,pos),('R',1,0,zero),('O',0,-1,2-tt),('O',0,0,58+tt)])
     cats=tuple(c for c in cats if c[-1])
     sg=sum(g*s*z for _,g,s,z in cats)
     assert sum(z for *_,z in cats)==99 and sum(g*g*z for _,g,s,z in cats)==n
     if (sg+2)%7:continue
     yield ty,k,aa,wt,tt,n,sg,cats

@cache
def forms(n,ss):
 return tuple((a,b,a*a*n+b*b*23+2*a*b*ss,b-a)
 for a,b in product(range(-2,3),repeat=2)if a>0 or a==0 and b>0)
@cache
def single(n,ss,gi,si):
 for a,b,N,c in forms(n,ss):
  if not cutsquare(c,N):return False
  for k in (-2,-1,1,2):
   if not cutsquare(c-k,N+23*k*k-2*k*(7*(a*gi+b*si)+2*c)):return False
 return True
@cache
def edge(n,ss,gi,si,gj,sj):
 mask=3
 for a,b,N,c in forms(n,ss):
  x=a*gi+b*si;y=a*gj+b*sj
  for k,l in ((1,1),(-1,-1),(1,-1),(-1,1)):
   v=N+46-2*k*(7*x+2*c)-2*l*(7*y+2*c)+4*k*l
   if mask&1 and not cutsquare(c-k-l,v):mask^=1
   if mask&2 and not cutsquare(c-k-l,v-14*k*l):mask^=2
   if not mask:return 0
 return mask
def basic(n,ss,cats):
 if not all(single(n,ss,g,s) for _,g,s,z in cats):return None
 M=[]
 for i,(_,gi,si,ni)in enumerate(cats):
  E=[(3 if j==i and ni<2 else edge(n,ss,gi,si,gj,sj))for j,(_,gj,sj,nj)in enumerate(cats)]
  if min(E)==0:return None
  M.append(E)
 return M

@cache
def comp(bounds,lo,hi):
 if not bounds:
  return ((),) if lo<=0<=hi else ()
 a,b=bounds[0]
 return tuple((k,)+r for k in range(a,min(b,hi)+1)for r in comp(bounds[1:],max(0,lo-k),hi-k))
def joint(rec,fast=False):
 ty,k,aa,wt,tt,n,sg,cats=rec; AL=basic(n,sg,cats)
 if not AL:return None
 K=len(cats);gs=[g for t,g,s,z in cats];sigs=[s for t,g,s,z in cats];sizes=[z for t,g,s,z in cats]
 groups={s:[i for i,l in enumerate(cats)if l[0]==s] for s in 'ACURO'}
 # Omitting the grouped last O0 color from the two-step / handshake equalities is safe.
 C,U,R,O=[groups[q]for q in 'CURO']; G=C+U+R; N=[i for i,(t,g,s,z) in enumerate(cats) if t in ('C','O') and s==-1]
 on=next((i for i in O if sigs[i]==-1),None);o=O[-1];assert sigs[o]==gs[o]==0
 phi=[]
 # Mirror the small ordinary neighborhoods by the genuine mutual involution.
 # Center types on the ordinary set only: 3-state or 4-state (g,s).
 OR=C+O
 perm={i:next(j for j in OR if gs[j]==-sigs[i] and sigs[j]==-gs[i])for i in OR}
 dur=[]
 for idx,(t,gv,sv,nn)in enumerate(cats):
  bo=[(sizes[j]-(j==idx) if not AL[idx][j]&1 else 0, (sizes[j]-(j==idx)) if AL[idx][j]&2 else 0) for j in range(K)]
  if any(x>y for x,y in bo):return None
  anchor=int(t=='U')+2*(t=='C')
  if not bo[0][0]<=anchor<=bo[0][1]:return None
  totalc=(2,) if t=='A' else (0,) if t=='C' else (0,1)
  # For each R site the number of p/q-exclusive U neighbors follows from shared-neighbor counts.
  start=len(phi);jointcol=[]
  for dc in totalc:
   du=12 if t=='A' else 2 if t=='C' else 3-2*dc if t=='U' else 4-2*dc
   for uc in comp(tuple(bo[i] for i in C),dc,dc):
    for uu in comp(tuple(bo[i]for i in U),du,du):
     up=anchor*(aa==1)+sum(q for i,q in zip(C+U,uc+uu)if sigs[i]==1)
     un=sum(q for i,q in zip(C+U,uc+uu)if sigs[i]==-1)
     target=2-4*gv-sum(q*gs[i]for i,q in zip(C+U,uc+uu))
     if up>(0 if sv==1 else 3 if sv==-1 else 2) or un>(6 if sv==1 else 1 if sv==-1 else 4):continue
     # At an anchor the exclusive transfer sum is zero in each shore.
     if t=='A' and sum(q*gs[i] for i,q in zip(U,uu))!=0:continue
     himax=0 if t=='A' else min(11,14-anchor-dc-du)
     for ur in comp(tuple(bo[i]for i in R),0,himax):
      if sum(q*gs[i]for i,q in zip(R,ur))!=target:continue
      pos=up+sum(q for i,q in zip(R,ur)if sigs[i]==1)
      if (sv==1 and pos!=0)or(sv==-1 and pos not in (2,3))or(sv==0 and pos>2):continue
      neg=pos+4*sv+2 # sum positive - sum negative=-4sv-2
      required=neg-un-sum(q for i,q in zip(R,ur)if sigs[i]==-1)
      if on is None and required!=0:continue
      if on is not None and not bo[on][0]<=required<=bo[on][1]:continue
      vo=14-(anchor+dc+du+sum(ur)+required)
      if not bo[o][0]<=vo<=bo[o][1]:continue
      q=[0]*K;q[0]=anchor;q[o]=vo
      if on is not None:q[on]=required
      for i,h in zip(G,uc+uu+ur):q[i]=h
      if t in 'CO' and sum(q[i]for i in N)>1:continue
      jointcol.append((idx,tuple(q)))
  if not jointcol:return None
  phi.extend(jointcol)
 # Eliminate any ordinary row whose required mirror ordinal fingerprint is unavailable, but keep equality of counts for LP too.
 def finger(a,q):return (a,tuple(q[i]for i in OR))
 def mirror(a,r):return (perm[a],tuple(r[OR.index(perm[i])]for i in OR))
 keys={finger(a,q)for a,q in phi if a in OR}
 phi=[(a,q) for a,q in phi if a not in OR or mirror(*finger(a,q)) in keys]
 if len(set(a for a,q in phi))<K:return None
 return phi,cats,OR,perm
def refine(obj):
 if not obj:return None
 import numpy as np
 rows,cats,OR,perm=obj; K=len(cats);sizes=np.array([x[-1] for x in cats],dtype=np.int64)
 phi=[np.array([q for b,q in rows if b==a],dtype=np.int64) for a in range(K)]
 csize=np.eye(K,dtype=np.int64)
 # First refine reciprocal incidence and exact two-step per vertex, with neighbor types conditioned on meeting the center class.
 for it in range(30):
  if any(p.shape[0]==0 for p in phi):return None
  lens=[len(p) for p in phi]
  mn=np.array([p.min(0) for p in phi]);mx=np.array([p.max(0) for p in phi]);
  upd=[]
  for a,p in enumerate(phi):
   lo=sizes*mn[:,a]-(sizes[a]-1)*mx[a];hi=sizes*mx[:,a]-(sizes[a]-1)*mn[a]
   ok=np.all((p>=lo)&(p<=hi),axis=1)
   amin=[];amax=[]
   for b,L in enumerate(phi):
    H=L[L[:,a]>0];amin.append(H.min(0)if len(H)else[0]*K);amax.append(H.max(0)if len(H)else[0]*K)
   low=p@np.array(amin);high=p@np.array(amax);target=12*csize[a]+2*sizes-p
   ok&=np.all((low<=target)&(high>=target),axis=1)
   upd.append(p[ok])
  phi=upd
  if any(not len(p)for p in phi):return None
  # Mirror the small ordinary-neighbor histograms.
  ordkeys={a:{tuple(x[OR])for x in phi[a]}for a in OR}
  rev=[OR.index(perm[i])for i in OR]
  for a in OR:phi[a]=phi[a][[tuple(q[OR][rev]) in ordkeys[perm[a]]for q in phi[a]]]
  if [len(p)for p in phi]==lens:break
 if any(not len(p)for p in phi):return None
 return phi,cats,OR,perm
def matrix(obj):
 import numpy as np
 from math import gcd
 P,cats,OR,perm=obj;K=len(cats);J=K-1;siz=np.array([x[-1] for x in cats],dtype=np.int64)
 ac=np.concatenate([[j]*len(x) for j,x in enumerate(P)]).astype(np.int64)
 Q=np.concatenate(P);ranges=np.arange(K); ctr=(ac[:,None]==ranges[None,:]).T
 L=list(ctr)+list(Q[:,:J].T);rhs=list(siz)+list(14*siz[:J]); pair=list(combinations(range(J),2))
 for i,j in pair:
  L.append(ctr[i]*Q[:,j]-ctr[j]*Q[:,i]);rhs.append(0)
 for i in range(J):
  L.append(Q[:,i]*(Q[:,i]-1)+ctr[i]*Q[:,i]);rhs.append(2*siz[i]*(siz[i]-1))
 for i,j in pair:
  L.append(Q[:,i]*Q[:,j]+ctr[i]*Q[:,j]);rhs.append(2*siz[i]*siz[j])
 # Profiles on the ordinary induced graph are invariant under f.
 key=sorted({(a,tuple(p[OR]))for a in OR for p in P[a]})
 for a,z in key:
  y=tuple(z[OR.index(perm[i])] for i in OR);b=perm[a]
  if (a,z)>=(b,y):continue
  L.append((ctr[a]&np.all(Q[:,OR]==z,axis=1)).astype(np.int64)-(ctr[b]&np.all(Q[:,OR]==y,axis=1)).astype(np.int64));rhs.append(0)
 m=len(rhs)
 C=[j for j,(t,*_) in enumerate(cats) if t=='C'];R=[j for j,(t,*_) in enumerate(cats) if t=='R']
 dc=Q[:,C].sum(1);dr=Q[:,R].sum(1)
 isR=np.isin(ac,R);isU=np.array([cats[x][0]=='U' for x in ac])
 ee=isR*(dr-4*dc); ex=isR*np.maximum(0,dr-3-2*dc)+isU*np.maximum(0,dr-4-dc)
 L.extend((-ee,ee,2*ex-3*ee,isU*ex-ee));rhs.extend([-20,42,-60,-20])
 F=np.array(L,dtype=np.int64);rhs=np.array(rhs,dtype=np.int64)
 return F,rhs,m

def run(proofs):
 import base64,zlib,json,sys,numpy as np
 pool=dict(json.loads(zlib.decompress(base64.b64decode(proofs))))
 counts=Counter();ncols=0;strict=None;level=Counter()
 # Optional three arguments: 0-based start, exclusive stop, or no arguments for everything.
 window=list(map(int,sys.argv[1:]));assert len(window) in (0,2)
 for i,rec in enumerate(inventories()):
  if window and not window[0]<=i<window[1]:continue
  obj=refine(joint(rec))
  if obj is None:
   assert not pool.get(i);counts['empty']+=1;continue
  assert i in pool
  F,rhs,m=matrix(obj); yy=pool[i];assert yy is not None and len(yy)==len(rhs) and all(type(x)==int for x in yy)
  assert all(y<=0 for y in yy[m:])
  # Bound every int64 inner product before taking it, including the target.
  assert len(rhs)*max(map(abs,yy))*max(abs(F).max().item(),abs(rhs).max().item())<2**62
  Y=np.array(yy,dtype=np.int64)
  assert (Y@F).max()<=0 and Y@rhs>0
  counts['strict']+=1;level[rec[0],rec[1],rec[2]]+=1
  ncols+=F.shape[1];cost=int(Y@rhs); strict=cost if strict is None else min(strict,cost)
 print('checked',dict(counts),'individual row columns in priced inventories',ncols,'minimum strict RHS',strict,flush=True)
 if not window:
  assert sum(counts.values())==5642 and counts['strict']==len(pool)
  print('PASS: all seven transferred histograms at the actual E212 double anchors excluded; both singleton-copy classes remain open.')

if __name__=='__main__':
 from pathlib import Path
 here=Path(__file__).resolve().parent
 run(''.join((here/('prices.%d.b64'%k)).read_text().strip() for k in (0,1)))
