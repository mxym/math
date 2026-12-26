from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from collections import Counter
from itertools import combinations,combinations_with_replacement
import sys,json,numpy as np
pp=Path(sys.argv[3])/'verify.py';sp=spec_from_file_location('conway_e119_parent',pp);p=module_from_spec(sp);sp.loader.exec_module(p)
Physical=p.Physical;check=p.check;decode=p.decode

def check_tree(B,root,fn):
 D,mt=fn(B,meta=True);E,b,k,K=D;full=set(K);stats=Counter()
 def work(ix,cond,obj):
  if obj==0:assert set(K[ix])!=full;stats['empty']+=1;return
  if isinstance(obj,list):
   extra=[mt[t][-1][ix]for t,a in cond];mm=np.vstack([E[:k,ix],*extra,E[k:,ix]]);rhs=np.r_[b[:k],[a for t,a in cond],b[k:]].astype(np.int64);check((mm,rhs,k+len(cond),K[ix]),obj);stats['strict']+=1;return
  tt=tuple(obj['t']);yl,zl,total,ls,_=mt[tt];assert tt not in dict(cond) and set(obj['branches'])==set(map(str,ls));stats['split']+=1
  for a in ls:work(ix[(yl[ix]<=a)&(zl[ix]<=total-a)],cond+[(tt,a)],obj['branches'][str(a)])
 work(np.arange(len(K)),[],root);return dict(stats)

def check_ranges(B,tr,fn):
 (E,b,k,K),mt=fn(B,meta=True);L=[];n=len(set(K));stats=Counter()
 for t,(yl,zl,tot,ls,ys)in mt.items():L.append((np.searchsorted(ls,yl),np.searchsorted(ls,tot-zl,side='right')-1,ls,ys))
 assert len(L)==24 and len(b)==k+2+2*len(L)
 for j,(_,_,ls,ys)in enumerate(L):assert np.array_equal(E[k+2+2*j],ys) and np.array_equal(E[k+3+2*j],-ys) and b[k+2+2*j]==ls[0] and b[k+3+2*j]==-ls[-1]
 def rec(rg,node):
  mask=np.ones(len(K),bool);C=b.copy()
  for j,(aa,bb)in enumerate(rg):
   lo,hi,ls,ys=L[j];mask&=(lo<=bb)&(hi>=aa);C[k+2+2*j]=ls[aa];C[k+3+2*j]=-ls[bb]
  if node==0:assert len(set(K[mask]))<n;stats['empty']+=1;return
  if isinstance(node,list):check((E[:,mask],C,k,K[mask]),node);stats['strict']+=1;return
  j,cut=node['r'];aa,bb=rg[j];assert 0<=j<len(L) and aa<=cut<bb and len(node['x'])==2;stats['split']+=1
  for p,q in zip([(aa,cut),(cut+1,bb)],node['x']):
   h=list(rg);h[j]=p;rec(h,q)
 rec([(0,len(m[2])-1)for m in L],tr);return dict(stats)

def matched(B):
 D=Physical(B)
 if len(D)==1:return D
 E,b,k,K=D;sz=E.shape[1];n=len(B)+1;Q=E[n+1:2*n+1,:].T;ix=np.where(K==-1)[0];N=[2]+[a[2]for a in B];spair=[(i,j)for i in range(n)for j in range(i,n)];M=[];midx=[]
 for qid in ix:
  q=Q[qid];h=tuple(j for j in range(n)for _ in range(q[j]));assert len(h)==4
  opt={()};
  for a0,a1 in combinations(range(4),2):
   rest=[v for v in range(4)if v not in(a0,a1)];p=tuple(sorted((h[a0],h[a1])));p2=tuple(sorted(h[v]for v in rest));opt.add((p,));opt.add(tuple(sorted((p,p2))))
  for mat in sorted(opt):M.append(mat);midx.append(qid)
 tr=[x for x in combinations_with_replacement(range(n),3)if all(N[j]>=x.count(j)for j in x)];lm=len(M);lt=len(tr);nn=sz+lm+lt;X=[];Y=[]
 def ap(a,ms,ts):return np.r_[a,np.array(ms,np.int16),np.array(ts,np.int16)]
 for v in ix:X.append(ap(-(np.arange(sz)==v).astype(np.int16),np.array(midx)==v,[0]*lt));Y.append(0)
 for i,j in spair:
  cnt=[t.count(i)*t.count(j)if i!=j else t.count(i)*(t.count(i)-1) for t in tr];nfac=1+(i==j);X.append(ap((K==i)*Q[:,j],[-nfac*x.count((i,j))for x in M],[-v for v in cnt]));Y.append(0)
 # Split B-triangles tau into actual S triangles and those through the single anchor y: a y-triangle always contains a zero label.
 no0=tuple(0 not in t for t in tr);jz=[i for i,t in enumerate(tr)if not no0[i]];nz=len(jz);NN=nn+nz
 def padmat(A):return np.column_stack([A,np.zeros((A.shape[0],nz),np.int16)])
 def col(a,mu,tri,eta):return np.r_[a,np.array(mu,np.int16),np.array(tri,np.int16),np.array(eta,np.int16)]
 zeros=[0]*lm;zeroS=np.zeros(sz,np.int16);Yneg=[];Cneg=[]
 def addlin(st,tt,yy,rhs):Yneg.append(col(st,zeros,tt,yy));Cneg.append(rhs)
 # eta counts y-triangles by B color triple. No more than 3 centered at y, all other triangles lie in S and number <=4.
 for j,hj in enumerate(jz):addlin(zeroS,[int(i==hj)for i in range(lt)],[-int(i==j)for i in range(nz)],0)
 addlin(zeroS,[0]*lt,[-1]*nz,-3);addlin(zeroS,[-1]*lt,[1]*nz,-4)
 V=np.array([[0,0]]+[[x,y]for x,y,n in B]);ep=np.array([[0,8,2,10,4,12,6][int(x@x%7)]for x in V]);low=-(ep[:,None]+ep)//2;sig=low+(V@V.T-low)%7;ta=low-4+(V@V.T-low+4)%7;elig=((sig-ta)//7);tar=[0,-6,2,10,4,12,6];save=[]
 for i,j,l in tr:
  z=V[i]+V[j]+V[l];save.append(sig[i,j]+sig[j,l]+sig[l,i]+(ep[i]+ep[j]+ep[l]-tar[z@z%7])//2)
 ll=np.sum(sig[np.maximum(K,0)]*Q,axis=1)*(K>=0);addlin(-ll,[2*s for s in save],[-2*save[j]for j in jz],848)
 for i in range(n):
  disc=[sum(int(elig[i,t[w]])for h in range(3)if t[h]==i for w in range(3)if h!=w)for t in tr]
  addlin(-(K==i).astype(np.int16)*ll,[7*z for z in disc],[-7*disc[j]for j in jz],4*ep[i]*N[i]);p=np.maximum(0,(ll+4*ep[i])//7);tkt=-(K==i).astype(np.int16)*((p+1)//2)
  fees=[t.count(i)for t in tr];addlin(tkt,fees,[-fees[j]for j in jz],0)
 AA=np.column_stack([E,np.zeros((len(b),lm+lt+nz),np.int16)]);I=padmat(np.array(X));F=np.vstack([AA[:k],I,AA[k:],Yneg]);c=np.r_[b[:k],Y,b[k:],Cneg].astype(np.int64);k1=k+len(X);nn=F.shape[1]

 return F,c,k1,K

def main(R):
 bb=p.make34(p.r.vec(0,34,212)[3],True);assert len(bb)==45031
 print('37789',check_tree(bb[37789],decode(R['37789']),Physical));print('42745',check_ranges(bb[42745],decode(R['42745']),Physical));D=matched(bb[43829]);z=decode(R['43829']);check(D,z);F,b,k,_=D;w=np.zeros(len(b),np.int64)
 for i,a in z:w[i]=a
 print('43829 matched quadruples/physical triangle price',F.shape,'nonzero',len(z),'RHS',int(w@b),'largest column',int(max(w@F)))
 print('PASS all three remaining true signed boards of E=C212,u34,m1,r7,e119 strictly excluded')
if __name__=='__main__':main(json.loads((Path(__file__).parent/'prices.json').read_text()))
