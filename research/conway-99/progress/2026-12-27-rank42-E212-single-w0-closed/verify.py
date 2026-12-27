from pathlib import Path
from collections import Counter
import numpy as np
import sys,json,base64,zlib
loc=Path(sys.argv[5]);ns={};exec((loc/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],ns)
m,phy35,dec,make35=[ns[x]for x in ('m','phy35','dec','make35')]
def lastboard(B,rr):
 E,b,K,d,ne=rr;V=np.array([[0,0]]+[[a,c]for a,c,l in B],dtype=np.int64);N=np.array([0]+[l for a,c,l in B]);n=len(V);Q=E[n:n+n-1].astype(np.int64);H=(K>0);eps=np.array([0,8,2,10,4,12,6])[np.sum(V*V,axis=1)%7]
 D2=V@V.T;lb=-(eps[:,None]+eps)//2;sig=lb+(D2-lb)%7;tau=(lb-4)+(D2-lb+4)%7
 ls=np.sum(sig[K,1:].T*Q,axis=0)*H;el=np.sum(((sig[K,1:]-tau[K,1:])//7).T*Q,axis=0);p=np.maximum(0,(ls+4*eps[K])//7)*H
 plus=[(i,j)for i in range(1,n)for j in range(i+1,n)if np.sum((V[i]+V[j])**2)%7==1 and sig[i,j]-tau[i,j]==7]
 assert all(4*int(v@v)%7!=1 for v in V)
 idx=[];tags=[];w=[];ng=len(plus)
 # O remote, C, p; H remote, U C-paired, U H-paired nonnegative, then marked negative orientations.
 for tag in range(6+2*ng):
  if tag in (0,1):mask=(~H);q=d-4+tag
  elif tag==2:mask=(~H)&(d==8);q=np.ones(len(K),dtype=int)
  else:
   mask=H.copy();q=d-7+(tag>=4)
   mask&=(d<=7) & (p<=(tag>=6)) & (el>=p)
   if tag==4:mask&=(d<=6)
   if tag==5:mask&=(d>=1)
   if tag>=6:
    i,j=plus[(tag-6)//2];f,h=(i,j)if tag%2==0 else (j,i)
    mask&=(K==f)&(Q[h-1]>0)
  mask&=(np.abs(q)<=2)
  jj=np.flatnonzero(mask);idx.extend(jj);tags.extend([tag]*len(jj));w.extend(q[jj])
 ids=np.array(idx,dtype=int);tag=np.array(tags);w=np.array(w,dtype=np.int64);B0=E[:,ids];kk=K[ids];D=d[ids];Q=Q[:,ids];dh=(kk>0)*D
 root=tag==2;U=(tag>=4);paired=(tag>=5);negative=tag>=6
 F=list(B0[:ne]);rhs=list(b[:ne])
 for bit,ct in [(root,1),(tag==1,6),(tag==4,4),(paired,4)]:F.append(bit);rhs.append(ct)
 for i in range(ng):F.append((tag==6+2*i).astype(int)-(tag==7+2*i).astype(int));rhs.append(0)
 for j in range(1,n):F.append((U&(kk==j)).astype(int)-root*Q[j-1]);rhs.append(0)
 F.extend([dh,w*w]);rhs.extend([232,28]);neq=len(F);F.extend(B0[ne:]);rhs.extend(b[ne:])
 F.extend([-(abs(w)==2).astype(int),negative,-ls[ids]+7*negative,dh*dh,-dh*dh]);rhs.extend([-1,2,848,1546,-1596])
 for j in range(1,n):F.append(-(Q[j-1]*U+2*(U&(kk==j))-(paired&(kk==j)).astype(int)));rhs.append(-2*N[j])
 p2=(kk==0)&(D==2);num0=len(F);cap=[]
 for i in range(1,n):
  j0=np.flatnonzero(np.all(V==(-V[i])%7,axis=1))
  if not len(j0) or j0[0]<i:continue
  j=j0[0];v=p2&(Q[i-1]==1);F.extend([-v.astype(int),((kk==i)&(Q[j-1]>0)).astype(int)-v,((kk==j)&(Q[i-1]>0)).astype(int)-v]);rhs.extend([-min(N[i],N[j]),0,0]);cap.append(min(N[i],N[j]))
 nc=len(cap);n0=len(F);A=np.array(F,dtype=np.int64);rhs=np.array(rhs,dtype=np.int64)
 Z=np.zeros((n0,nc),dtype=np.int64)
 for i in range(nc):Z[num0+3*i+1,i]=Z[num0+3*i+2,i]=1
 A=np.vstack((np.hstack((A,Z)),np.r_[np.zeros(len(ids),dtype=np.int64),-np.ones(nc,dtype=np.int64)]));rhs=np.r_[rhs,-6]
 return A,rhs,neq,ids,nc
def check(A,b,ne,y):
 v=np.zeros(len(b),dtype=np.int64);seen=set()
 for i,z in y:
  assert type(i)==int and 0<=i<len(v)and i not in seen and type(z)==int
  v[i]=z;seen.add(i)
 assert np.min(v[ne:],initial=0)>=0 and max(abs(int(q))for q in v)*len(v)*max(int(abs(A).max()),int(abs(b).max()))<2**62
 assert np.max(v@A)<=0 and v@b>0
 return v

def run(boards,pre,prnew):
 assert len(boards)==2046
 old={};seen=set()
 for chunk in pre['second']:
  for k,(kind,v)in dec(chunk).items():
   assert k not in seen;seen.add(k)
   if kind=='physical35':old[k]=v
 assert len(old)==123
 six={1748,1875,1961,1970,1973,2027};keep=set(six);stat=Counter();gaps=[];cols=0;cold=[]
 for s,y in sorted(old.items()):
  B=boards[int(s)];*rr,mt=m.augmented(B);E,b,K,d,ne=phy35(B,rr,115)
  v=check(E,b,ne,y);loss=8*int(v[-5])+28*int(v[-4])+4*int(v[-1]);margin=int(v@b)-loss
  if margin>0:
   stat['old']+=1;gaps.append(margin)
  else:keep.add(int(s))
 assert len(keep)==15 and keep==set(map(int,prnew))
 for i in sorted(keep):
  B=boards[i];*rr,mt=m.augmented(B);E,b,ne,ids,nc=lastboard(B,rr)
  v=check(E,b,ne,dec(prnew[str(i)]));gaps.append(int(v@b));cols+=len(ids)+nc;stat['root']+=1
  cold.append((i,len(ids)+nc,int(v@b)))
 print('direct roots (board,columns,strict RHS)',cold)
 print(stat,'new columns',cols,'minimum strict RHS',min(gaps))
 assert stat==dict(old=114,root=15)
 print('PASS all w=0 excluded in the true E=C=212 single-anchor sectors; nonzero w remains')

if __name__=='__main__':run(make35(),json.loads((Path(sys.argv[4])/'prices.json').read_text()),json.loads((Path(__file__).parent/'prices.json').read_text()))
