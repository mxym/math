"""Exact 49-site positive and parabolic continuation check. Python 3.10+, NumPy."""
import numpy as np
from itertools import combinations
def bits(w):
 while w:
  b=w&-w;yield b.bit_length()-1;w-=b
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def intmat(adj,scale,diag,unit):
 return [[diag*(i==j)+scale*(adj[i]>>j&1)+unit for j in range(len(adj))] for i in range(len(adj))]
def p7(A):
 t=[[x%7 for x in r] for r in A];p=[];d=1;n=len(A)
 for j in range(len(t[0])):
  k=len(p);rs=[i for i in range(k,n) if t[i][j]]
  if not rs:continue
  i=rs[0];t[i],t[k]=t[k],t[i];d=d*(1 if i==k else -1)*t[k][j]%7
  z=pow(t[k][j],-1,7);t[k]=[a*z%7 for a in t[k]]
  for i in range(n):
   if i!=k and t[i][j]:z=t[i][j];t[i]=[(a-z*b)%7 for a,b in zip(t[i],t[k])]
  p.append(j)
  if len(p)==n:break
 return p,d,t
def submatrix(A,p):return [[A[i][j] for j in p] for i in p]
def gramrank(A):
 p,_,_=p7(A);_,disc,_=p7(submatrix(A,p));return len(p),disc
def dots(v,n):return [(v>>i)&1 for i in range(n)]
def budgets(adj):
 n=len(adj)
 return [[(14 if i==j else 2)-(adj[i]>>j&1)-(adj[i]&adj[j]).bit_count() for j in range(n)] for i in range(n)]
def eligible(adj):
 n=len(adj);return all(not(adj[i]>>i&1) and all((adj[i]>>j&1)==(adj[j]>>i&1) for j in range(i)) for i in range(n)) and min(min(r) for r in budgets(adj))>=0

def psd_profile(t):
 # Fraction-free symmetric Schur elimination; a zero diagonal of a PSD
 # remainder forces a zero row. Every negative and such nonzero row is a NO.
 A=[r.copy() for r in t];piv=[];den=1;n=len(A)
 for i in range(n):
  h=A[i][i]
  if h<0:return None
  if h==0:
   if any(A[i][j] for j in range(i+1,n)):return None
   continue
  piv.append(i)
  for j in range(i+1,n):
   for l in range(j,n):
    z=h*A[j][l]-A[j][i]*A[i][l];assert z%den==0
    A[j][l]=A[l][j]=z//den
  den=h
 return piv

def matrix(a):return np.array([dots(v,len(a)) for v in a],np.int16)
def build(ar):
 assert len(ar)==3 and all(sorted(m)==list(range(12)) for m in ar)
 a=[0]*39
 def edge(i,j):
  assert i!=j and not a[i]>>j&1
  a[i]|=1<<j;a[j]|=1<<i
 for i,j in combinations(range(3),2):edge(i,j)
 for h,m in enumerate(ar):
  for i,z in enumerate(m):
   edge(h,3+12*h+i)
   if not i%2:edge(3+12*h+i,4+12*h+i)
   edge(3+12*h+i,3+12*((h+1)%3)+z)
 return a

def augment(adj,vs,es):
 n=len(adj);t=adj.copy()+list(vs)
 for j,v in enumerate(vs):
  for i in bits(v):t[i]|=1<<(n+j)
 for (i,j),e in zip(combinations(range(len(vs)),2),es):
  if e:t[n+i]|=1<<(n+j);t[n+j]|=1<<(n+i)
 return t

w=[[0,0,2,2,4,4],[0,1,3,4,2,5],[0,5,4,1,2,2],[0,2,2,5,5,0],[0,3,4,5,3,1],[0,2,5,3,0,4],[0,4,5,2,1,2],[0,4,3,0,5,3],[0,3,1,3,4,5],[0,5,0,4,3,3]];mate=[1,0,7,4,3,8,9,2,5,6]
def site(i,c):return 3+12*(c//2)+2*i+c%2
def port(v):return next(2*(i-1)+c for i,c in enumerate(v) if i and c<2)
a=build([list(range(12))]*3)
words=[sum(1<<site(i,c) for i,c in enumerate(row)) for row in w]
H49=augment(a,words,[int(mate[port(w[i])]==port(w[j])) for i,j in combinations(range(10),2)])

from itertools import product
from collections import Counter
import sys,json
ROW=np.array([t for t in product(range(6),repeat=6) if all(sum(x//2==c for x in t)==2 for c in range(3))],dtype=np.int16)
irow={tuple(q):i for i,q in enumerate(ROW.tolist())};STAR=np.flatnonzero(ROW[:,0]==0);Y=np.flatnonzero(ROW[:,0]!=0);starindex={int(v):i for i,v in enumerate(STAR)};ER=ROW[Y]
SROW=ROW[STAR];NM=np.array([[site(i,int(c)) for i,c in enumerate(t)] for t in ROW]);V0=np.zeros((len(ROW),39),dtype=np.int16);V0[np.arange(len(ROW))[:,None],NM]=1
HH=matrix(a).astype(np.int16);M=V0@HH+V0;assert np.max(M)<=2
S=SROW//2;sg=1-2*(SROW%2);D=sg@sg.T;E=np.zeros_like(D);T=E.copy()
for i in range(6):
 eq=S[:,None,i]==S[None,:,i];E+=eq;T+=eq*sg[:,None,i]*sg[None,:,i]
def mats(rows,es):
 n=len(rows);r=np.ix_(rows,rows);ei=np.eye(n,dtype=np.int64);E0,D0,T0=E[r],D[r],T[r];return ((3*ei-es+1+D0+E0+2*T0)%7,180*ei-60*es+25-3*D0-10*E0-6*T0,160*ei+40*es+2+2*D0-5*E0-10*T0)
def ip(a):
 n=len(a);tt=[[int(z)%7 for z in row]+[int(i==j) for j in range(n)] for i,row in enumerate(a)]
 for j in range(n):
  i=next(i for i in range(j,n) if tt[i][j]);tt[j],tt[i]=tt[i],tt[j];q=pow(tt[j][j],-1,7);tt[j]=[x*q%7 for x in tt[j]]
  for i in range(n):
   if i!=j:
    q=tt[i][j];tt[i]=[(x-q*y)%7 for x,y in zip(tt[i],tt[j])]
 return np.array([r[n:] for r in tt],dtype=np.int64)
# full physical pair check for two centre-neighbours: shared sites; the
# unique in-star mate may contribute an old-far common neighbour.
V=V0[STAR];same=V@V.T;bad=(V@(M[STAR]==2).T)>0
OK0=same<=2;OK1=(same<=1)&~bad&~bad.T
nb=V0[Y]@HH[:,3]
pof=np.array([port(r.tolist()) for r in SROW],dtype=np.int16)
cand=[np.flatnonzero(pof==i) for i in range(10)];lim=np.array([[1,1,2,2,2,2]]*5)
def allmates(ix):
 fixed=[-1]*10;seen=set(ix)
 for i in ix:
  j=mate[i]
  if j in seen:fixed[i]=j
 def rec(vac,d):
  if not vac:yield d;return
  i=vac[0]
  for j in vac[1:]:
   if i in seen and j in seen:continue
   q=d[:];q[i]=j;q[j]=i
   yield from rec([t for t in vac if t not in(i,j)],q)
 yield from rec([i for i in range(10) if fixed[i]<0],fixed)
def farcap(rows,es,P):
 R=mats(rows,es)[0];U=ip(R[np.ix_(P,P)]);other=[i for i in range(10) if i not in P];K12=12*np.eye(39,dtype=int)+2-HH-HH@HH
 VV=V[rows];K12-=VV.T@VV
 B=ROW[Y]//2;sig=1-2*(ROW[Y]%2)
 raw=np.zeros((len(Y),10),dtype=np.int64)
 for j,w0 in enumerate(SROW[rows]):
  eq=B==w0//2;si=1-2*(w0%2);raw[:,j]=1+(sig*si).sum(1)+eq.sum(1)+2*(eq*sig*si).sum(1)
 meet=V0[Y]@VV.T;touch=V0[Y]@(K12==0);ok1=((touch*V0[Y]).sum(1)==0)
 Hstar=np.block([[HH,VV.T],[VV,es]]);Kstar=12*np.eye(49,dtype=np.int16)+2-Hstar-Hstar@Hstar
 possible=np.zeros(len(Y),dtype=bool);profiles=0
 for k in (1,2):
  for sub in combinations(range(10),k):
   x=np.zeros(10,dtype=int);x[list(sub)]=1
   good=(nb+k==2)&ok1&((meet+(x@es)+x)<=2).all(1)
   # all remaining old-pair and far-old requirements
   allowed=((M[Y]+x@VV)<=2).all(1)&((Kstar[39:,39:][np.ix_(sub,sub)]==0).sum()==0)
   fresh=V0[Y]@(Kstar[:39,39:][:,sub]==0)
   good&=allowed&(fresh==0).all(1)
   ids=np.flatnonzero(good);g=raw[ids]-x;v=g[:,P]@U%7
   good2=((v*g[:,P]).sum(1)%7==0)&((v@R[np.ix_(P,other)]-g[:,other])%7==0).all(1);ii=ids[good2];possible[ii]=True;profiles+=len(ii)
 pairs=V0[Y[possible]].T@V0[Y[possible]];K12[np.tril_indices(39)]=0
 badpair=[(i,j) for i in range(3,39) for j in range(i+1,39) if (i-3)%12//2!=(j-3)%12//2 and pairs[i,j]<K12[i,j]]
 return int(possible.sum()),profiles,len(badpair)
def go(keep,stop=0):
 byport={port(q):starindex[irow[tuple(q)]] for q in w};sel0=[port(w[i]) for i in keep];cnt=Counter();hist=Counter();left=[]
 def rec(ll,rows,cc,mt):
  nonlocal cnt
  n=len(ll);cnt['depth'+str(n)]+=1
  es=np.array([[int(mt[i]==j) for j in ll] for i in ll],dtype=np.int16);r,rm,rp=mats(rows,es);P,d,_=p7(r.tolist());rk=len(P)
  if rk>7 or rk==7 and p7(submatrix(r.tolist(),P))[1] not in(1,2,4):cnt['finite'+str(n)]+=1;return
  if psd_profile(rm.tolist()) is None or psd_profile(rp.tolist()) is None:cnt['real'+str(n)]+=1;return
  if n==10:
   assert (cc==lim).all()
   if rk<7:cnt['terminal_lowrank']+=1;left.append((ll,rows,mt));return
   words,prof,bad=farcap(rows,es,P);hist[words,prof,bad]+=1
   if words<50:cnt['capacity']+=1;return
   if bad:cnt['missing']+=1;return
   cnt['survived']+=1;left.append((ll,rows,mt));return
  menus=[]
  for l in range(10):
   if l in ll:continue
   ids=cand[l];ok=np.ones(len(ids),dtype=bool)
   for j,ix in enumerate(ll):ok&=(OK1 if mt[l]==ix else OK0)[ids,rows[j]]
   for t in range(5):ok&=cc[t,SROW[ids,t+1]]<lim[t,SROW[ids,t+1]]
   menus.append((int(ok.sum()),l,ids[ok]))
  z,l,ids=min(menus,key=lambda q:(q[0],q[1]))
  if not z:cnt['no-physical'+str(n)]+=1;return
  for i0 in ids:
   i=int(i0);cs=cc.copy();cs[np.arange(5),SROW[i,1:]]+=1;rec(ll+[l],rows+[i],cs,mt)
 rr=[byport[g] for g in sel0];cc=np.array([[sum(SROW[x,t+1]==c for x in rr) for c in range(6)] for t in range(5)],dtype=int)
 for mt in allmates(sel0):cnt['match']+=1;rec(sel0,rr,cc,mt)
 print('PREFIX',keep,'stats',json.dumps(cnt,sort_keys=True),'exact star histogram',sorted((a,b,c,m) for (a,b,c),m in hist.items()),'left',len(left),flush=True)
 return cnt,hist,left

from collections import defaultdict
from itertools import combinations
import json,sys
def dispatch(ws,mt):
 ports=pof[ws];es=np.array([[int(mt[i]==j) for j in ports] for i in ports],dtype=np.int16)
 VV=V[ws];D=np.block([[HH,VV.T],[VV,es]]).astype(np.int64);M=3*np.eye(49,dtype=np.int64)-D+4;P,_,_=p7(M.tolist());rk=len(P);det=p7(submatrix(M.tolist(),P))[1];O=[i for i in range(49) if i not in P];U=ip(M[np.ix_(P,P)]);K=12*np.eye(49,dtype=np.int64)+2-D-D@D
 delta0=set();goodzero=set();rays=defaultdict(set)
 def ray(t):
  t=np.array(t,dtype=np.int64)%7;z=np.flatnonzero(t);return () if not len(z) else tuple(map(int,t*pow(int(t[z[0]]),-1,7)%7))
 dim=38-rk
 assert dim in(1,2,3,4)
 sq={0,1,2,4};wi=dim//2 if dim%2 or (pow((-1)**(dim//2)*det%7,3,7)==1) else dim//2-1
 # wi is Witt index of full residual. For a nonzero radical of dimension1,
 # orthogonal-to-it reduces to a (dim-2)-space with square class -1/det.
 dig=np.zeros((len(Y),49),dtype=np.int64);dig[:,:39]=V0[Y]
 for n in (1,2):
  for sub in combinations(range(39,49),n):
   x=dig.copy();x[:,sub]=1;ok=(n+nb==2)&((x@D+x)<=2).all(1)&((x*(x@(K==0))).sum(1)==0);ii=np.flatnonzero(ok);z=4-x[ii];c=z[:,P]@U%7;tt=(z[:,O]-c@M[np.ix_(P,O)])%7;dd=(-((c*z[:,P]).sum(1)))%7
   for h,t,u in zip(ii,tt,dd):
    q=ray(t);u=int(u);h=int(h)
    if q:
     if wi:rays[q].add(h)
     continue
    if dim==1 and u*det%7 not in sq:continue
    delta0.add(h)
    if dim==2 and u!=0:continue
    if dim==3 and -u*det%7 not in sq:continue
    goodzero.add(h)
 corr=K[:39,:39];qrow=[(i,j) for i in range(3,39) for j in range(i+1,39) if (i-3)%12//2!=(j-3)%12//2 and corr[i,j]>0]
 def test(words):
  if len(words)<50:return (len(words),-1)
  v=V0[Y[list(words)]];xy=v.T@v
  return len(words),sum(xy[i,j]<corr[i,j] for i,j in qrow)
 stats=Counter();live=[]
 def trial(W,kind,d):
  n,nm=test(W);stats[kind]+=1
  if n>=50 and nm==0:live.append((kind,d,n))
 trial(delta0,'zero',None)
 for v,ys in rays.items():trial(goodzero|ys,'line',v)
 if wi==2:
  # union of all profiles projecting to a fixed 2-plane. t=0 relaxed to
  # all such words (safe upper bound). If selected t have rank<=1, the
  # earlier line with its WITT-1 zero branch allows all t=0 already at dim4.
  done=set();rr=list(rays)
  for i,v in enumerate(rr):
   for w in rr[i+1:]:
    nz=tuple(sorted({v,w}|{ray(np.array(v)+a*np.array(w)) for a in range(1,7)}))
    if nz in done:continue
    done.add(nz);W=delta0.copy()
    for u in nz:W.update(rays.get(u,()))
    trial(W,'plane',nz)
 return {'rank':rk,'disc':det,'witt':wi,'fronts':dict(stats),'zero':len(delta0),'isotropic_orthogonal':len(goodzero),'live':len(live)},live
if __name__=='__main__':
 o=json.loads(sys.argv[1]);print(dispatch(o['rows'],o['match'])[0])
