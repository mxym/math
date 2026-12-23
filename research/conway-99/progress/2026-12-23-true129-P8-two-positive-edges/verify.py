import itertools as it, collections as co
p=9;full=(1<<p)-1;bs=lambda x:x.bit_count();comb=lambda k:[sum(1<<i for i in a)for a in it.combinations(range(p),k)]
L=comb(4);E=comb(3);pairs=comb(2);pairsIn={q:{z for z in pairs if z&q==z}for q in L+E}
A,B,C=15,113,402 # C=2+16+128+256=402
assert A|B|C==full and all(bs(a&b)==1 for a,b in it.combinations((A,B,C),2))
base=[A,B,C];stats=co.Counter();ends=co.Counter();ex={}
def rec(Q,used,twice,target):
 n=len(Q)
 if n==target:
  stats['int']+=1
  orbitSig=tuple(Q);intmap.add(orbitSig)
  if Q!=[15,113,402,172,325,90]:return
  for a in E:
   ca=pairsIn[a]
   if ca&twice or any(bs(a&v)> (1 if i<=1 else 2) for i,v in enumerate(Q)):continue
   if a&Q[0]&Q[1]:continue # common to the three consecutive sites would give edge(a1,positive) two common neighbours
   nx=twice|(ca&used)
   for b in E:
    cb=pairsIn[b]
    if cb&nx or any(bs(b&v)> (1 if len(Q)-1-i<=1 else 2)for i,v in enumerate(Q)) or bs(a&b)>2 or b&Q[-1]&Q[-2]:continue
    z=[a]+Q+[b];upper=[(2-(sum(1 for v in z if (pair&v)==pair)))for pair in pairs];assert min(upper)>=0
    deg=[sum(1 for v in z if v>>i&1)for i in range(p)]
    # For P of size 9, available positive/zero slots for each p: whole negative degree =6+d_P(p).
    # Max available e(P) elsewhere comes from pairs using at most one negative witness.
    poss=[q for q,c in zip(pairs,upper)if c>=1]
    if len(poss)<(target+2)-8:continue

    ends['endboards']+=1;pp0=[[i for i,pm in enumerate(z)if pm>>u&1]for u in range(p)]
    tar=len(z)-8  # lower bound on e_P from the tree, extra edges possible
    allowed=[v for v in poss if all(
     sum(int(z[kk]>>pp&1) for kk in (ii-1,ii+1)if kk in range(len(z)))+int((v&~(1<<pp))&zz!=0)<=2-(zz>>pp&1)
     for pp in range(p)if v>>pp&1 for ii,zz in enumerate(z))]
    if not any(e<=len(allowed)for e in(0,1,2)):continue
    for ene in(2,):
     if ene<tar:continue
     for es in it.combinations(allowed,ene):
      ng=[sum((v^(1<<u)) for v in es if v>>u&1)for u in range(p)]
      if any(bs(ng[u]&v)+sum(int(z[kk]>>u&1)for kk in(ii-1,ii+1)if kk in range(len(z)))>2-(v>>u&1)for u in range(p)for ii,v in enumerate(z)):continue
      if any(bs(ng[u]&ng[v])+len(set(pp0[u])&set(pp0[v]))>2-(ng[u]>>v&1)for u,v in it.combinations(range(p),2)):continue
      if any(ng[u]>>v&1 and ng[u]&ng[v] for u,v in it.combinations(range(p),2)):continue
      ends['valid base',ene]+=1
      canon=(tuple(z),tuple(es));rows.append(canon)
      if 'ctrl' not in ex:ex['ctrl']=canon
  return
 aa,bb=Q[-2:];absent=full&~(aa|bb)
 for i in range(p):
  if not (aa&~bb)>>i&1:continue
  for j in range(p):
   if not (bb&~aa)>>j&1:continue
   cc=absent|(1<<i)|(1<<j)
   assert bs(cc)==4
   if any(bs(cc&v)>2 for v in Q[:-2]) or pairsIn[cc]&twice:continue
   rec(Q+[cc],used|pairsIn[cc],twice|(used&pairsIn[cc]),target)
intmap=set()
for k in (6,):
 rows=[]
 stats.clear();ends.clear();ex.clear();u=set();t=set()
 for q in base:t|=u&pairsIn[q];u|=pairsIn[q]
 rec(base,u,t,k)
 print(k,stats,sum(ends.values()),len(ends),ends,ex,flush=True)




canon=(15,113,402,172,325,90)
orb=set()
for a,b,c in it.product((0,1),repeat=3):
 pi=list(range(9))
 for i,j,tv in ((2,3,a),(5,6,b),(7,8,c)):
  if tv:pi[i],pi[j]=pi[j],pi[i]
 orb.add(tuple(sum(1<<pi[k] for k in range(9)if (q>>k)&1) for q in canon))
assert len(orb)==8 and orb==intmap
import numpy as np
m=8;n=p+m;rn=99-n
nr=co.Counter();surv=[];B0=np.r_[np.ones(p,dtype='i8'),-np.ones(m,dtype='i8')];F0=9*B0+1
for st in range(0,len(rows),300):
 rr=rows[st:st+300];GG=np.zeros((len(rr),n,n),dtype='i8')
 ii=np.arange(m-1);GG[:,p+ii,p+1+ii]=1
 for k0,(path,es)in enumerate(rr):
  GG[k0,:p,p:]=np.array([(np.array(path,dtype='i8')>>i)&1 for i in range(p)],dtype='i8')
  for qj in es:
   x0,y0=[i for i in range(p)if qj>>i&1];GG[k0,x0,y0]=1
 GG+=GG.transpose((0,2,1)).copy()
 Q=27*np.eye(n,dtype='i8')+1-9*GG
 Z=2250*Q-63*F0[:,None]*F0[None,:]
 V,U=np.linalg.eigh(Z);u=np.rint(10000*U[:,:,0]).astype('i8')
 check=np.sum(u*(u[:,None,:]@Z).squeeze(1),axis=1)
 plus=44*np.eye(n,dtype='i8')+11*GG-2
 Vp,Up=np.linalg.eigh(plus);up=np.rint(10000*Up[:,:,0]).astype('i8');check2=np.sum(up*(up[:,None,:]@plus).squeeze(1),axis=1)
 D=12*np.eye(n,dtype='i8')+2-GG-GG@GG;na=14-GG.sum(2);nb=-4*B0-2-GG@B0
 W=np.zeros((len(rr),n+2,n+2),dtype='i8');W[:,:n,:n]=D;W[:,:n,n]=na;W[:,n,:n]=na;W[:,:n,n+1]=nb;W[:,n+1,:n]=nb;W[:,n,n]=rn;W[:,n,n+1]=W[:,n+1,n]=-(20-m);W[:,n+1,n+1]=20-m
 Vd,Ud=np.linalg.eigh(W);ud=np.rint(10000*Ud[:,:,0]).astype('i8');check3=np.sum(ud*(ud[:,None,:]@W).squeeze(1),axis=1)
 for k0,(path,es) in enumerate(rr):
  reason='m44' if check[k0]<0 else 'p54' if check2[k0]<0 else 'exPSD' if check3[k0]<0 else 'live'
  nr[len(es),reason]+=1
  if reason=='live':surv.append((path,es))
print('PROJECTION',nr,'surv sample',surv[:1],flush=True)

from pathlib import Path
import sys,zlib,base64,json
assert nr[2,'m44']==3284 and nr[2,'live']==100 and ends['valid base',2]==3384
eonly=2;start=0;numtrial=100;CERT=json.loads(Path(sys.argv[1]).read_text());assert len(CERT)==32
allH=np.array([[(i>>j)&1 for j in range(n)]for i in range(1<<n)],dtype='i1');Pnum=allH[:,:p].sum(1);Nnum=allH[:,p:].sum(1)
eligz0=(Pnum<=4)&(Nnum<=Pnum+2)
eligneg0=(Nnum==0)&(Pnum>=2)&(Pnum<=2+min(2,eonly))
H0=allH[eligz0|eligneg0];pc0=Pnum[eligz0|eligneg0];nc0=Nnum[eligz0|eligneg0];ez=eligz0[eligz0|eligneg0];en=eligneg0[eligz0|eligneg0]
phase=co.Counter()
tri0=np.array(list(it.combinations(range(n),3)),dtype=int);ii00,jj00=np.tril_indices(n)
for st,(path,es)in enumerate([a for a in surv if len(a[1])==eonly][start:start+numtrial],start):
 G=np.zeros((n,n),'i2');G[:p,p:]=np.array([(np.array(path,dtype='i8')>>i)&1 for i in range(p)],dtype='i2')
 G[p+np.arange(m-1),p+1+np.arange(m-1)]=1
 for em in es:
  x,y=[i for i in range(p)if em>>i&1];G[x,y]=1
 G+=G.T.copy()
 D=12*np.eye(n,dtype='i2')+2-G-G@G
 F=9*B0+1;Q=27*np.eye(n,dtype='i8')+1-9*G;M=2250*Q-63*F[:,None]*F
 ev,U=np.linalg.eigh(M);iv=(U/np.maximum(1.e-7,ev))@U.T
 ok=np.all(H0@G+H0<=2,axis=1)
 zeroPair=np.flatnonzero(D[ii00,jj00]==0);ok&=(H0[:,ii00[zeroPair]]*H0[:,jj00[zeroPair]]).sum(1)==0
 idz=np.flatnonzero(ok&ez);idn=np.flatnonzero(ok&en)
 def checkpsd(ix,sg):
  A=H0[ix].astype('i8');Fz=9*sg+1
  b=2250*(1-9*A)-63*F[None,:]*Fz;dd=2250*28-63*Fz**2
  zz=-(b@iv);sc=10000/np.maximum(1,np.max(abs(zz),1));v=np.rint(sc[:,None]*zz).astype('i8');k=np.rint(sc).astype('i8')
  return ((v*(v@M)).sum(1)+2*k*(v*b).sum(1)+dd*k*k)>=0
 idz=idz[checkpsd(idz,0)];idn=idn[checkpsd(idn,-1)]
 ii=np.r_[idz,idn];sg=np.r_[np.zeros(len(idz),dtype='i8'),-np.ones(len(idn),dtype='i8')];h=H0[ii];isneg=sg==-1
 # positive/mixed pair demand from exact common-neighbor counts; outside mass plus field-eigen degree.
 mat=np.column_stack((np.ones(len(h)),isneg,h[:,ii00]*h[:,jj00],h*isneg[:,None])).astype('i2');target=np.r_[n and 99-n,20-m,D[ii00,jj00],G@((B0==1).astype('i2'))+4*B0+2-G@((B0==-1).astype('i2'))].astype('i2')
 low=np.argwhere(np.tril(D, -1)==0);oldmask=co.Counter()
 # At most one host vertex other than the old ones can cover any given triple. For a triple already covered, no outside.
 tu=np.column_stack([h[:,i]*h[:,j]*h[:,k]for i,j,k in tri0]);tb=1-np.array([sum(G[:,i]*G[:,j]*G[:,k])for i,j,k in tri0])
 assert tb.min()>=0
 # Exact counts conditioned on the tiny two-extra-edge forest, or conservatively any mixture satisfying the same equality.
 # All binary paired/triple patterns have literal multiplicity upper bound.
 # Tighten per-column independent inclusive intervals by each equality/upper row.
 ncol=len(ii);lb=np.zeros(ncol,dtype='i4');ub0=np.where(h.sum(1)>=3,1,np.where(h.sum(1)>=2,2,82)).astype('i4')
 # Add a zero-only count equation too; no objective heuristic enters this reduction.
 mat=np.c_[mat,~isneg].astype('i2');target=np.r_[target,70].astype('i4')
 ixr,ixc=np.nonzero(mat.T);iyr,iyc=np.nonzero(tu.T);reason=''
 for loop in range(22):
  lx=np.bincount(ixr,weights=lb[ixc],minlength=len(target)).astype('i4');ux=np.bincount(ixr,weights=ub0[ixc],minlength=len(target)).astype('i4')
  ly=np.bincount(iyr,weights=lb[iyc],minlength=len(tb)).astype('i4')
  if (lx>target).any() or (ux<target).any() or (ly>tb).any():reason='integer';break
  oldlo=lb.copy();oldup=ub0.copy()
  np.minimum.at(ub0,ixc,target[ixr]-lx[ixr]+oldlo[ixc]);np.minimum.at(ub0,iyc,tb[iyr]-ly[iyr]+oldlo[iyc])
  np.maximum.at(lb,ixc,target[ixr]-ux[ixr]+oldup[ixc])
  if (lb>ub0).any():reason='integer';break
  if np.array_equal(ub0,oldup) and np.array_equal(lb,oldlo):break
 if reason:
  phase[reason]+=1;print('ZLP',eonly,st,len(idz),len(idn),reason,flush=True);continue


 assert str(st)in CERT
 word,expect=CERT[str(st)];v=np.frombuffer(zlib.decompress(base64.b64decode(word)),dtype='<i4').astype('i8')
 la,paid=v[:len(target)],v[len(target):];assert len(paid)==len(tb)and paid.min()>=0
 col=mat@la-tu@paid
 margin=int(la@target-paid@tb)-int(np.maximum(col,0)@ub0+np.minimum(col,0)@lb)
 assert margin==expect and margin>0
 phase['exact']+=1;print('ZCERT',st,margin)
assert phase=={'integer':68,'exact':32};print('PASS',dict(phase))
