import sys,json,base64,zlib
from collections import Counter
from pathlib import Path
import numpy as np
# Import established graph/radial matrices, never their m=0 result as an axiom for the new face.
loc=Path(sys.argv[5]);ns={};exec((loc/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],ns)
phy35,dec,m,make35,getmom=[ns[x]for x in ('phy35','dec','m','make35','getmom')]
def anchorboard(B,rr,npairs=1,tdp=7,ec=None,tc=None):
 # Nonnegative-multiplier convention E n >= b; first ne rows are exact.
 E,b,K,d,ne=rr;V=np.array([[0,0]]+[[a,c]for a,c,l in B],dtype=np.int64);N=np.array([0]+[l for a,c,l in B]);n=len(V);Q=E[n:n+n-1].astype(np.int64);H=(K>0)
 eps=np.array([0,8,2,10,4,12,6])[np.sum(V*V,axis=1)%7]
 D2=V@V.T;lb=-(eps[:,None]+eps)//2;sig=lb+(D2-lb)%7;tau=(lb-4)+(D2-lb+4)%7
 ls=np.sum(sig[K,1:].T*Q,axis=0);el=np.sum(((sig[K,1:]-tau[K,1:])//7).T*Q,axis=0)
 p=np.maximum(0,(ls+4*eps[K])//7)*H;dh=H*d;ls=ls*H
 plus=[(i,j)for i in range(1,n)for j in range(i+1,n)if np.sum((V[i]+V[j])**2)%7==1 and sig[i,j]-tau[i,j]==7]
 # If p's negative pair contains two same-plane labels, norm(2phi)=4norm(phi)=1 would give norm2, absent in H.
 assert all((4*int(v@v))%7!=1 for v in V)
 C=[0,-6,2,10,4,12,6];mx=0
 from itertools import combinations_with_replacement
 for ids in combinations_with_replacement(range(1,n),3):
  if any(N[i]<c for i,c in Counter(ids).items()):continue
  i,j,k=ids;v=V[i]+V[j]+V[k];mx=max(mx,int(sig[i,j]+sig[j,k]+sig[k,i]+(eps[i]+eps[j]+eps[k]-C[int(v@v)%7])//2))
 ids=[];tags=[];ng=len(plus);U=[]
 for mark in range(ng*3+2):
  if not mark:mask=np.ones(len(K),dtype=bool);lev=0;gg=-1;ttag=-1
  elif mark==ng*3+1:
   mask=H.copy();lev=0;gg=-1;ttag=3
  else:
   gg=(mark-1)//3;ttag=(mark-1)%3;i,j=plus[gg];lev=int(ttag<2)
   if ttag==0:mask=(K==i)&(Q[j-1]>0)
   elif ttag==1:mask=(K==j)&(Q[i-1]>0)
   else:mask=(~H)&((d==7)|(d==8))&(Q[i-1]>0)&(Q[j-1]>0)
  tt=np.maximum.reduce([np.zeros(len(K),dtype=int),dh-7,(p-lev+1)//2])*H
  if ttag==3:tt=np.maximum(tt,dh-6)
  lim=4 if tc is None else tc
  mask &= ((~H)|((el>=p)&(2*tt<=dh-lev)&(tt<=lim)))
  jj=np.flatnonzero(mask);ids.extend(jj);tags.extend([mark]*len(jj));U.extend(tt[jj])
 idx=np.array(ids,dtype=int);tag=np.array(tags);tt=np.array(U);H=H[idx];ls=ls[idx];dh=dh[idx];kk=K[idx];D=d[idx];qq=Q[:,idx];baseE=E[:,idx]
 F=list(baseE[:ne]);rhs=list(b[:ne])
 for i in range(ng):
  a=3*i+1;f=(tag==a).astype(np.int64);g=(tag==a+1).astype(np.int64);root=(tag==a+2).astype(np.int64)
  F.extend([f-root,g-root]);rhs.extend([0,0])
 istag=(tag>0)&(tag<=3*ng);root=istag&((tag-1)%3==2)
 endpoint=istag&~root;U0=tag==3*ng+1;isU=U0|endpoint
 F.append(root);rhs.append(1)
 for j in range(1,n):
  F.append((isU&(kk==j)).astype(int)-root*qq[j-1]);rhs.append(0)

 neq=len(F);F.extend(baseE[ne:]);rhs.extend(b[ne:])
 if ec is None:
  F.extend([dh,-dh,3*dh-2*tt,mx*dh-ls,2*dh-tt,4*mx*dh-3*ls,dh**2-13*dh,8*dh-dh**2,6*dh-dh**2,dh**2]);rhs.extend([232,-238,690,848+230*mx-14,464,2544+928*mx-42,-1470,260,-208,1520])
 else:
  mi,ma={116:(1546,1596),117:(1572,1612),118:(1598,1624),119:(1624,1636)}[ec]
  F.extend([dh,-dh,-tt,-ls,dh**2,-dh**2]);rhs.extend([2*ec,-2*ec,-3*tc,848-2*mx*tc-14,mi,-ma])
 for j in range(1,n):
  F.append(-(qq[j-1]*isU+2*(isU&(kk==j))-(endpoint&(kk==j)).astype(int)));rhs.append(-2*N[j])
 F.append(-dh*isU);rhs.append(-56)
 p2=(kk==0)&(D==2); num0=len(F);capa=[]
 for i in range(1,n):
  op=(-V[i])%7;jj=np.flatnonzero(np.all(V==op,axis=1))
  if len(jj)==0 or jj[0]<i:continue
  j=jj[0];cap=p2&(qq[i-1]==1);F.extend([-cap.astype(int),((kk==i)&(qq[j-1]>0)).astype(int)-cap,((kk==j)&(qq[i-1]>0)).astype(int)-cap]);rhs.extend([-min(N[i],N[j]),0,0]);capa.append(min(N[i],N[j]))
 nc=len(capa);cnt=len(F)
 A=np.array(F,dtype=np.int64);b1=np.array(rhs,dtype=np.int64);nz=A.shape[1]
 Z=np.zeros((cnt,nc),dtype=np.int64)
 for i,cz in enumerate(capa):Z[num0+3*i+1,i]=Z[num0+3*i+2,i]=1
 A=np.vstack([np.hstack((A,Z)),np.r_[np.zeros(nz,dtype=np.int64),-np.ones(nc,dtype=np.int64)]])
 b1=np.r_[b1,-7]
 return A,b1,neq,idx,nc
def check(A,b,ne,y):
 v=np.zeros(len(b),dtype=np.int64);seen=set()
 for i,z in y:
  assert type(i)==int and 0<=i<len(v)and i not in seen and type(z)==int
  v[i]=z;seen.add(i)
 assert np.min(v[ne:],initial=0)>=0 and max(abs(int(q))for q in v)*len(v)*max(int(abs(A).max()),int(abs(b).max()))<2**62
 assert np.max(v@A)<=0 and v@b>0
 return v

def run(boards,mom,pre,new):
 assert len(boards)==2046
 buckets={}
 for i in pre['second']:
  for k,(cl,price) in dec(i).items():
   assert k not in buckets
   if cl=='physical35':buckets[k]=price
 assert len(buckets)==123
 gaps=[];stats=Counter();ncols=0
 for s,y in sorted(buckets.items()):
  B=boards[int(s)];*rr,mt=m.augmented(B);E,b,K,d,ne=phy35(B,rr,115)
  # The E columns do not depend on kappa. The no-discount RHS is relaxed before pricing.
  v=check(E,b,ne,y);loss=4*int(v[-5])+14*int(v[-4])+2*int(v[-1]);margin=int(v@b)-loss
  assert margin>0;gaps.append(margin);stats['robust']+=1
 rem={1748,1875,1961,1970,1973,2027};assert set(map(int,buckets)).isdisjoint(rem)
 assert set(map(int,new['root']))==rem-{1748,1970}
 assert set(map(int,new['direct']))==set(map(int,new['trees']))=={1748,1970}
 for ix in sorted(rem):
  s=str(ix);B=boards[ix];*rr,mt=m.augmented(B)
  if s in new['root']:
   E,b,ne,ids,nc=anchorboard(B,rr);v=check(E,b,ne,dec(new['root'][s]))
   gaps.append(int(v@b));ncols+=len(ids)+nc;stats['direct_board']+=1;continue
  DD=dec(new['direct'][s]);count=0
  for (e,t),ms in sorted(mom.items()):
   if e-t<=114 or (e-t==115 and (e,t)!=(119,4)):continue
   assert (min(ms),max(ms))=={116:(1546,1596),117:(1572,1612),118:(1598,1624),119:(1624,1636)}[e]
   count+=1;E,b,ne,ids,nc=anchorboard(B,rr,ec=e,tc=t);N=len(ids);K=rr[2][ids];key=f'{e},{t}'
   if key in DD:
    v=check(E,b,ne,DD[key]);gaps.append(int(v@b));ncols+=N+nc;stats['direct_cell']+=1;continue
   assert (e,t)==(117,1);tree=dec(new['trees'][s]);seen=set();stats['tree']+=1
   def walk(q,cond):
    nonlocal ncols
    sk=repr(cond);assert sk not in seen and sk in tree;seen.add(sk);leaf=tree[sk]
    if leaf==0:assert set(K[q])!=set(K);stats['empty']+=1;return
    if isinstance(leaf,list):
     J=np.r_[q,np.arange(N,N+nc)];ad=[np.r_[mt[h][4][ids[q]],np.zeros(nc,dtype=np.int64)] for h,v in cond]
     A=np.vstack([E[:ne,J],*ad,E[ne:,J]]);bb=np.r_[b[:ne],[v for h,v in cond],b[ne:]].astype(np.int64)
     w=check(A,bb,ne+len(cond),leaf);gaps.append(int(w@bb));ncols+=len(J);stats['strict_leaf']+=1;return
    h=tuple(leaf['t']);assert h in mt and h not in dict(cond);L,H,tot,vs,_=mt[h];stats['branch']+=1
    for val in vs:walk(q[(L[ids[q]]<=val)&(H[ids[q]]<=tot-val)],cond+[(h,val)])
   walk(np.arange(N),[]);assert seen==set(tree)
  assert count==11 and len(DD)==10
 print(stats,'newly priced columns',ncols,'minimum strict RHS',min(gaps),flush=True)
 assert stats==dict(robust=123,direct_board=4,direct_cell=20,tree=2,branch=5,strict_leaf=13,empty=1)
 print('PASS w=0 requires at least two H-H pairs in N(p); not full w=0 or E212')

if __name__=='__main__':
 run(make35(),getmom(),json.loads((Path(sys.argv[4])/'prices.json').read_text()),json.loads((Path(__file__).parent/'prices.json').read_text()))
