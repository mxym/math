#!/usr/bin/env python3
"""Exact finite verification; Python 3.10+, NumPy. No LP, MILP, optimization library or source graph is used."""
from pathlib import Path
from collections import Counter
from itertools import combinations,permutations,product
from functools import lru_cache
import sys,numpy as np,base64,json,zlib
r016=(53,77,83,106,154,166,169,212)
r014=tuple(sum(((i&j).bit_count()%2)<<(j-1)for j in range(1,8))for i in range(1,8))
@lru_cache(None)
def dautos(de):
 out=[];n=len(de);co=tuple(sum((de[i]>>j&1)<<i for i in range(n))for j in range(n))
 for pm in permutations(range(n)):
  ccc=[sum(((c>>pm[j])&1)<<j for j in range(n))for c in co]
  if set(ccc)==set(co):out.append(pm)
 return out
def deckmask16():
 rows=r016;de=[x<<8 for x in rows]+[sum((rows[r]>>j&1)<<r for r in range(8))for j in range(8)]
 pairs=[(i,j)for i,j in combinations(range(8),2)if (de[i]&de[j]).bit_count()==1];mns=[(i,j)for i,j in combinations(range(8,16),2)if (de[i]&de[j]).bit_count()==1]
 mm=[0]+[(1<<i)|(1<<j)for i,j in product(range(8),range(8,16))]
 for v,w in product(pairs,mns):
  mask=sum(1<<i for i in v+w)
  if max((de[i]&mask).bit_count()for i in v+w)<=1:mm.append(mask)
 sig=np.array([[(m>>j)&1 for j in range(16)]for m in mm],dtype=int);DM=np.array([[(m>>j)&1 for j in range(16)]for m in de],dtype=int)
 return mm,sig,DM

def b2macro():
 # true125 paired via one anticomplete S,F. Anchors S[0,1,2],F[0,1,2], B1,B2. pivots 0,0. B1=(1,1),B2=(2,2).
 n=8;A=np.zeros((n,n),dtype=int)
 def ed(i,j):A[i,j]=A[j,i]=1
 for base in (0,3):
  for i,j in combinations(range(3),2):ed(base+i,base+j)
 for j in [1,2]:ed(5+j,j);ed(5+j,3+j)
 y=np.array([1,0,0,0,-1,-1,1,1]);q=np.array([0,-1,-1,1,0,0,1,1])
 bins=Counter()
 def ad(list0,f,g,t=1):
  if t:bins[tuple(list0),f,g]+=t
 for i,j in product(range(3),repeat=2):ad([i,3+j],0,0,2-int(i==j!=0))
 for side in range(2):
  for i in range(3):
   root=3*(1-side)+i
   for ex in [6,7]:ad([root,ex],-side,-(1-side))
   sep=2*int(i!=0);ad([root],1-side,side,sep);ad([root],-side,-(1-side),4-sep)
 ad([6,7],-1,-1,2);ad([6],0,0,4);ad([7],0,0,4);ad([],0,0,29)
 rr=list(bins);B=np.array([[int(i in r[0])for i in range(8)]for r in rr],dtype=int);f=np.array([r[1]for r in rr]);g=np.array([r[2]for r in rr]);bn=np.array(list(bins.values()))
 assert bn.sum()==91 and np.all(B.T@(bn[:,None]*B)+A@A==12*np.eye(8,dtype=int)-A+2)
 return A,y,q,B,f,g,bn
b2dat=b2macro()
def sharedbboard():
 A,y,q,B,f,g,nn=b2dat
 bins=Counter()
 for bb,ff,gg,n in zip(B,f,g,nn):
  mask=sum(1<<j for j,b0 in enumerate(bb)if b0);tag=next((j for j in range(8)if mask==1<<j),-1)
  if tag in (1,2): # h- residual, neighbor of S (unmarked) and none B, h- candidate mark
   f2=-int(gg);g2=1-int(gg)
  elif tag in (4,5):
   f2=1-int(ff);g2=-int(ff)
  else:f2=ff;g2=gg
  bins[mask,(int(ff),int(gg),int(f2),int(g2))]+=int(n)
 return A,np.c_[y,q,y,q],bins
def emboneB2(item,lim=3,numeric=False):
 s=8;A,y,bins=sharedbboard();de=r014 if s==7 else r016;rlist=[q for q,n in bins.items()for _ in range(n)if q[1][0]>q[1][2]];clist=[q for q,n in bins.items()for _ in range(n)if q[1][0]<q[1][2]];index=lambda lst,el:sorted(set(lst)).index(el)
 assert len(rlist)==len(clist)==s
 def rb(aa):return sum((int(v)<<i)for i,v in enumerate(aa))
 coreA=[rb(row)for row in A];co=tuple(sum((de[i]>>j&1)<<i for i in range(s))for j in range(s))
 def options(items,rows,sym):
  ass=[];se=set();sis=list(sorted(set(items)))
  ids=tuple(sis.index(x)for x in items);M=tuple(x[0]for x in sis);D=[[((m&n).bit_count())for n in M]for m in M];N=[[2-(a&b).bit_count()for b in rows]for a in rows]
  for pm in permutations(ids):
   if pm in se:continue
   if sym:
    for aa in sym:se.add(tuple(pm[j]for j in aa))
   else:se.add(pm)
   if any(D[pm[i]][pm[j]]>N[i][j]for i,j in combinations(range(s),2)):continue
   ass.append(tuple(sis[k]for k in pm))
  return ass
 l=options(rlist,de,dautos(de));r=options(clist,co,[]);good=[]
 def pattern(vv):return np.array([[int(m>>j&1)for j in range(8)]for m,ys in vv]); 
 if not l or not r:return len(l),len(r),0,[]
 DB=np.array([[t>>k&1 for k in range(s)]for t in de]);rrB=np.stack([pattern(o)for o in r]);rrF=np.array([[a[1]for a in o]for o in r]);rm=np.array([[a[0]for a in o]for o in r]);crossne=DB@rrB;rmCore=rrB@A;maxN=2-DB
 for pp in l:
  LB=pattern(pp);LF=np.array([a[1]for a in pp]);LBcore=LB@A;LBnr=DB.T@LB
  ok=(((rrB@LB.T).transpose(0,2,1)<=maxN).all(axis=(1,2)))&((crossne+LBcore<=2-LB).all(axis=(1,2)))&((rmCore+LBnr<=2-rrB).all(axis=(1,2)))
  jjj=np.where(ok)[0]
  if jjj.size:
   # check induced known positive/negative space
   pp0=LB@(y>0).astype(int);pn0=LB@(y<0).astype(int);cc0=rrB[jjj]@(y>0).astype(int);cn0=rrB[jjj]@(y<0).astype(int)
   f=rrF[jjj];lp=pp0+DB@(f>0);lc=pn0+DB@(f<0);rp=cc0+DB.T@(LF>0);rc=cn0+DB.T@(LF<0)
   ok2=((lp<=np.where(LF==1,1,np.where(LF==-1,4,14))).all(axis=(1,2)))&((lc<=np.where(LF==-1,2,14)).all(axis=(1,2)))&((rp<=np.where(f==1,1,np.where(f==-1,4,14))).all(axis=(1,2)))&((rc<=np.where(f==-1,2,14)).all(axis=(1,2)))
   for j in jjj[ok2]:
    good.append((pp,r[j]))
    if lim and len(good)>=lim:return len(l),len(r),len(good),good
 return len(l),len(r),len(good),good

def one16raw(it,emb,mode=0):
 A,Y,bins=sharedbboard();p,r=emb;vv=p+r;L=np.array([[(m>>j)&1 for j in range(8)]for m,q in vv],dtype=int);F=np.array([q for m,q in vv],dtype=int);B0=[((m,q),n)for (m,q),n in bins.items()if q[0]==q[2]]
 B=np.array([[(m>>j)&1 for j in range(8)]for (m,q),n in B0],dtype=int);Z=np.array([q for (m,q),n in B0],dtype=int);nn=np.array([n for (m,q),n in B0],dtype=int)
 deg=10-L.sum(axis=1);cr=2-L-L@A-DECK@L;pd=2-DECK-DECK@DECK.T-L@L.T
 gi,gj=np.triu_indices(16,1);yp=-4*F-2-L@Y-DECK@F
 if np.min(cr)<0 or np.min(pd[gi,gj])<0:return 'negative',None
 l0=DMASK@L;em=np.all(l0[None,:,:]+(B+B@A)[:,None,:]<=2,axis=2)
 em&=np.all((DMASK@DECK+DMASK)[None,:,:]+(B@L.T)[:,None,:]<=2,axis=2)
 em&=np.all((DMASK@(F>0).astype(int))[None,:,:]+(B@(Y>0).astype(int))[:,None,:]<=np.where(Z==1,1,np.where(Z==-1,4,14))[:,None,:],axis=2)
 em&=np.all((DMASK@(F<0).astype(int))[None,:,:]+(B@(Y<0).astype(int))[:,None,:]<=np.where(Z==-1,2,14)[:,None,:],axis=2)
 em&=((B@(cr==0).T.astype(int))@DMASK.T==0)
 dcol=DMASK[:,gi]*DMASK[:,gj];em&=(dcol@(pd[gi,gj]==0).astype(int)==0)[None,:]
 if em.sum(axis=1).min()==0:return 'zero bin',None
 e0=em.astype(int);may=(e0@DMASK>0).astype(int);must=((e0@(1-DMASK))==0).astype(int)
 if np.any(nn@may<deg)or np.any(nn@must>deg):return 'degree',None
 if np.any((nn[:,None]*may).T@B<cr)or np.any((nn[:,None]*must).T@B>cr):return 'crhits',None
 may2=(e0@dcol>0).astype(int);must2=(e0@(1-dcol)==0).astype(int)
 if np.any(nn@may2<pd[gi,gj])or np.any(nn@must2>pd[gi,gj]):return 'pdhits',None
 if mode==0:return 'survive',None
 return 'board',(B,Z,nn,deg,cr,pd,yp,em)

def Kmaskone(emb):
 _,raw=one16raw(None,emb,1);B,Z,nn,deg,cr,pd,yf,em=raw;K=next(j for j in range(len(B))if Z[j,0]==Z[j,1]==-1)
 F=np.array([v for m,v in emb[0]+emb[1]],dtype=int)
 elig=[i for i in np.where(em[K])[0]if not (DMASK[i]@F).any()]
 return [(i,j)for i in elig for j in elig if j>=i and not(dmasks[i]&dmasks[j])]
def complete016(raw):
 B,Z,nn,deg,cr,pd,yp,em=raw
 remP=[(i,j)for i,j in combinations(range(8),2)if pd[i,j]>0];remM=[(i,j)for i,j in combinations(range(8,16),2)if pd[i,j]>0]
 assert len(remP)==len(remM)==4 and all(pd[i,j]==1 for i,j in remP+remM)
 out=[]
 for pp in permutations(remM):
  mm=[];ok=True
  for t,u in zip(remP,pp):
   m=sum(1<<j for j in t+u)
   if m not in dmasks:ok=False;break
   j=dmasks.index(m)
   if not em[:,j].any():ok=False;break
   mm.append(j)
  if ok:
   sr=em.copy();sr[:,65:]=False;sr[:,mm]=em[:,mm]
   out.append((mm,(B,Z,nn,deg,cr,pd,yp,sr)))
 return out
def build(em,ki,kj,high=None,fast=0):
 A,Y,bins=sharedbboard();p,r=em;vv=p+r;L=np.array([[(m>>j)&1 for j in range(8)]for m,q in vv],dtype=int);F=np.array([q for m,q in vv],dtype=int)
 Kroot=np.zeros((2,8),dtype=int);Kroot[:,6:]=1;KM=DMASK[[ki,kj]];D=np.block([[A,L.T,Kroot.T],[L,DECK,KM.T],[Kroot,KM,np.zeros((2,2),dtype=int)]]);Z=np.r_[Y,F,-np.ones((2,4),dtype=int)];d=14-D.sum(axis=1);gi,gj=np.triu_indices(len(D),1);pd=2-D-D@D.T
 if min(pd[gi,gj])<0 or min(d)<0:return 'frame',None
 # residual partition h- unselected are first 125 negatives, h+ unselected second 125 negatives, remainder zero.
 cls=2+4*Z[:,:2]+D@Z[:,:2];dc=np.c_[cls,d-cls.sum(axis=1)]
 if np.any(dc<0):return 'framesig',None
 rows=[(m,q,n)for (m,q),n in bins.items()if q[0]==q[2]and q[:2]!=(-1,-1)];nn=np.array([n for m,q,n in rows]);eq=[];vets=[]
 maskset=np.tile(DMASK,(3,1));karr=np.repeat(np.array([[0,0],[1,0],[0,1]]),len(DMASK),axis=0)
 maskZ=np.concatenate([np.array([mi<65 or high is None or mi in high for mi in range(len(DMASK))])]*3)
 for i,(bm,z,n)in enumerate(rows):
  ob=np.array([int(bm>>j&1)for j in range(8)]);zd=np.array(z);a=np.c_[np.tile(ob,(len(maskset),1)),maskset,karr];tem=a@D
  keep=maskZ&((tem+a<=2).all(axis=1))&(np.einsum('ij,ij->i',a@((pd==0)&~np.eye(len(pd),dtype=bool)).astype(int),a)==0) # pd diagonal negative rather than zero
  # already frame common pairs with negative diag can be ignored; only full pairs need residual >0
  if zd[0]<0 or zd[1]<0:keep&=(karr.sum(axis=1)==0)
  tclass=2+4*zd[:2]+a@Z[:,:2];rems=14-a.sum(axis=1);flag=np.c_[tclass,rems-tclass.sum(axis=1)]
  keep&=(flag>=0).all(axis=1)
  # positive-to-negative counts: because the outside contains no positives they are exact now.
  totp=a@(Z>0).astype(int);keep&=((totp<=np.where(zd==-1,4,14)).all(axis=1))
  if not keep.any():return 'empty',i
  vets.append((a[keep],flag[keep],(0 if z[0]==-1 else 1 if z[1]==-1 else 2)))
 sizes=[len(a)for a,_,_ in vets];ar=np.vstack([a for a,_,_ in vets]);ii=np.repeat(np.arange(len(nn)),sizes);vc=np.repeat(np.array([x[-1]for x in vets]),sizes);fc=np.vstack([v for a,v,t in vets]);occ=(ar[:,gi]*ar[:,gj]);mays=np.array([np.max(a,0)for a,v,t in vets]);must=np.array([np.min(a,0)for a,v,t in vets])
 if np.any(nn@mays<d)or np.any(nn@must>d):return 'count',None
 for t in range(3):
  ids=np.array([r[-1]==t for r in vets]);maybe=nn[ids]@mays[ids];sure=nn[ids]@must[ids]
  if np.any(maybe<dc[:,t])or np.any(sure>dc[:,t]):return 'cstock',None
 ots=np.cumsum([0]+sizes);pmax=sum(nn[k]*occ[ots[k]:ots[k+1]].max(axis=0)for k in range(len(nn)))
 if np.any(pmax<pd[gi,gj]):return 'pstock',None
 if fast:return 'maybe',None
 # full bounded pair/moment program (discard identically zero target coordinates)
 basis=[np.eye(len(nn),dtype=int)[ii],ar,(ar[:,:,None]*np.eye(3,dtype=int)[vc,None,:]).reshape(len(ii),-1),occ[:,pd[gi,gj]>0]];bbr=[nn,d,dc.ravel(),pd[gi,gj][pd[gi,gj]>0]]
 # frame vs each residual class squared-adjacency identities; terms over frame = D@dc.
 targets=2*np.array([sum(n for n,(_,_,cl)in zip(nn,vets)if cl==t)for t in range(3)])[None,:]-dc-D@dc
 basis.append((ar[:,:,None]*fc[:,None,:]).reshape(len(ii),-1));bbr.append(targets.ravel())
 # each ordered class pair satisfies the full A^2 equation by direct two-walk counting.
 sizes3=np.array([sum(n for n,(_,_,cl)in zip(nn,vets)if cl==t)for t in range(3)])
 for t in range(3):
  for u in range(t,3):
   basis.append((fc[:,t]*fc[:,u]+(vc==t)*fc[:,u])[:,None]);bbr.append(np.array([2*sizes3[t]*sizes3[u]+12*int(t==u)*sizes3[t]-dc[:,t]@dc[:,u]]))
 return 'board',(np.hstack(basis).T,np.concatenate(bbr),ii,ar,vc,fc,D,nn)
def vec(v,n):
 assert type(v) is list and len(v)==n and all(type(t)is int and abs(t)<10**7 for t in v)
 return np.asarray(v,dtype=np.int64)
def stock(board,price):
 a,b,ii,ar,vc,fc,D,nn=board
 p=vec(price,len(b));assert np.max(np.abs(a))<200 and np.max(np.abs(b))<20000 and np.max(abs(p))<10**7 and len(p)<1000
 assert not p[:len(nn)].any()
 val=a.T@p;lo=np.full(len(nn),10**14,dtype=np.int64);np.minimum.at(lo,ii,val);assert max(abs(lo))<10**12
 out=int(b@p-nn@lo);assert out<0;return out
def last(board,receipt):
 a,b,ii,ar,vc,fc,D,nn=board;n=len(ii);d=ar.shape[1];idx=np.arange(n)
 bad=receipt['inact'];assert len(set(bad))==len(bad) and all(0<=k<n for k in bad)
 excluded=np.zeros(n,dtype=int);excluded[bad]=1;sc=receipt['sc'];assert type(sc)is int and 0<sc<=10**7
 p=vec(receipt['p'],len(b));assert np.all(a.T@p>=sc*excluded) and b@p<sc
 # sum of the x_j over the enumerated outsider set is a nonnegative integer strictly less than one.
 act=idx[excluded==0]
 # Integral rooted neighborhood extension: local receipts here need no triple-set multiplier.
 V=np.c_[ar,np.eye(3,dtype=int)[vc]]
 for deb in receipt['local']:
  for key,(px,z) in deb.items():
   u=int(key);assert u in act and not z
   target=np.r_[2-ar[u]-ar[u]@D,fc[u]];assert min(target)>=0
   caps=nn[ii[act]].copy();caps[ar[act].sum(1)>=3]=1;caps-=act==u
   assert min(caps)>=0
   caps[(ar[act]@ar[u]>=2)|(V[act]@(target==0).astype(int)>0)]=0
   p=vec(px,len(target));assert p@target>caps@np.maximum(0,V[act]@p)
  act=act[~np.isin(act,[int(k)for k in deb])]
 assert list(act)==receipt['remaining']
 p=vec(receipt['tail'],len(b));assert np.min(a[:,act].T@p)>=0 and b@p<0
 return len(bad),sum(len(r)for r in receipt['local']),int(b@p)
def main(rec=None,verbose=True):
 global dmasks,DMASK,DECK
 if rec is None:
  f=Path(__file__).resolve().parent
  rec=json.loads(zlib.decompress(base64.b64decode(b''.join((f/f'prices-{k}.b64').read_bytes().strip()for k in range(8)))))
 dmasks,DMASK,DECK=deckmask16();assert len(dmasks)==113 and len(dautos(r016))==8
 pp,qq,cnt,emb=emboneB2(None,0);assert (pp,qq,cnt)==(6,48,48)
 census=Counter();used=set();highused=set();faceused=set();ext=[];worst=-10**14
 for j,em in enumerate(emb):
  _,raw=one16raw(None,em,1);assert raw is not None
  for ki,kj in Kmaskone(em):
   name=f'{j},{ki},{kj}';tag,B=build(em,ki,kj)
   if tag!='board':census[tag]+=1;continue
   census['board']+=1
   if name in rec['reg']:
    worst=max(worst,stock(B,rec['reg'][name]));used.add(name);continue
   assert name in rec['faces']
   for hi,_ in complete016(raw):
    if (ki>=65 and ki not in hi)or(kj>=65 and kj not in hi):continue
    htag,board=build(em,ki,kj,hi);assert htag=='board'
    nm=name+':'+','.join(map(str,hi))
    if nm in rec['hi']:
     worst=max(worst,stock(board,rec['hi'][nm]));highused.add(nm)
    else:
     assert hi==[75,85,95,102] and name not in faceused
     ext.append(last(board,rec['faces'][name]));faceused.add(name)
  if verbose and j%8==7:print('checked oriented 016 embeddings',j+1,'/',cnt,dict(census),flush=True)
 assert census=={'board':580,'framesig':21472,'pstock':12}
 assert used==set(rec['reg']) and len(used)==576 and highused==set(rec['hi']) and len(highused)==4
 assert faceused==set(rec['faces']) and len(faceused)==4
 assert sorted(x[1]for x in ext)==[32,32,42,42];assert worst<0
 print('PASS all 48 embeddings and',sum(census.values()),'admissible dark pairs;',576,'ordinary strict prices;',4,'additional oriented matching prices; last four integer face/neighborhood certificates',ext,'weakest initial margin',-worst)
 print('PASS at most one genuine 125 pair per common positive pair for b=2; per specified representation <=72. No ban on b=0 or b=1.')
if __name__=='__main__':main()
