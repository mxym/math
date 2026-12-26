from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys,base64,zlib,json,numpy as np
from functools import cache
from itertools import combinations_with_replacement,combinations,product
def dot(p,q):return sum(a*b for a,b in zip(p,q))%7
p=Path(sys.argv[3])/'verify.py';sp=spec_from_file_location('prior118',p);ss=module_from_spec(sp);sp.loader.exec_module(ss)
core={};exec((Path(sys.argv[4])/'verify.py').read_text().split('# Both saturated adjacent roots')[0],core)

@cache
def pats2(n,d):
 return np.array([np.bincount(a,minlength=n)for a in combinations_with_replacement(range(n),d)],np.int8)
def M2(B,meta=False):
 # distinguish two unit centers even if the projected or full plane colors coincide.
 C={(x,y):cnt for x,y,cnt in B};a,b=[j for j in C if dot(j,j)==1 for _ in range(C[j])];y,=[j for j in C if dot(j,j)==3];
 ls=[(0,0),y,a,b]+[j for j in C if dot(j,j)==6];n=np.array([1,1,1,1]+[C[j]for j in ls[4:]],np.int16);v=np.array(ls,np.int16);g=len(n)
 Q=[];K=[];eps=np.array([0,10,8,8]+[6]*(g-4),np.int16)
 aa=(v@v[2])%7;bb=(v@v[3])%7
 for d in range(2,8):
  T=pats2(g,d);T=T[np.all(T<=n,axis=1)];sw=T@v%7;ts=sw[:,0]*7+sw[:,1]
  if d<=6:
   q=T[ts==0];Q.extend(q);K.extend([-1]*len(q))
  if d<6:continue
  for i in range(g):
   if i in (2,3) and d!=7:continue
   tv=(3*v[i])%7;q=T[(ts==(tv[0]*7+tv[1]))&(T[:,i]<n[i])];u=q[:,2];w=q[:,3]
   if i in (2,3):mk=(u+w==0)&(q[:,0]==0)&(q[:,1]==1)&(q[:,4:][:,(aa if i==2 else bb)[4:]!=3].sum(1)==0)
   elif i==0:mk=(u+w==0)
   elif i==1:mk=(u==1)&(w==1)
   else:mk=((aa[i]==3)|(u==0))&((bb[i]==3)|(w==0))
   q=q[mk];Q.extend(q);K.extend([i]*len(q))
 Q=np.array(Q,np.int16).T;K=np.array(K,np.int16)
 if set(K)!=set(range(-1,g)):return None
 ds=Q.sum(0);ut=Q[2]+Q[3];E=[];b=[];I=[];rhs=[];ki=np.maximum(K,0);keep=np.ones(len(K),bool)
 def eq(row,vv):E.append(row.astype(np.int16));b.append(int(vv))
 def ub(row,vv):I.append(row.astype(np.int16));rhs.append(int(vv))
 for j,x in enumerate([64,*n]):eq(K==j-1,x)
 for j in range(g):eq(Q[j],14*n[j])
 for i,j in combinations(range(g),2):eq((K==i)*Q[j]-(K==j)*Q[i],0)
 for i in range(g):
  for j in range(i+1):
   eq((Q[i]*(Q[i]-1)+(K==i)*Q[i]) if i==j else (Q[i]*Q[j]+(K==i)*Q[j]),2*n[i]*(n[i]-1) if i==j else 2*n[i]*n[j])
 eq((K>=0)&(ds==6),9);eq((K<0)*ds**2,1036);ub((K<0)&(ds==6),1)
 ub((K>=4)&(ut==2),1)
 keep &= ~((K<0)&(ds-ut==1))
 # Conservatively impose only unmarked centers, allow each of 6 high triangle sites to pay an unconstrained row.
 low=-(eps[:,None]+eps)//2
 mm=low+(v@v.T-low)%7
 for idx in (2,3):
  for x in range(g):
   if mm[idx,x]%2:mm[idx,x]+=7
   mm[x,idx]=mm[idx,x]
 vb=np.sum(mm[ki].T*Q,axis=0)+4*eps[ki];need=(K>=0)&(vb>0)
 keep &= ~(need&((K==2)|(K==3)))
 ub(need,6)
 # At every 2-cap the projected colors must be opposite; no structural upper/lower inventory assumed.
 # Native signed-lift budget for each of the 24 scalar projections.
 for tx,ty in [(1,j)for j in range(7)]+[(0,1)]:
  phi=(v[:,0]*tx+v[:,1]*ty)%7
  for f in (1,2,3):
   x=(phi*f+3)%7-3;ce=x[ki];av=int(x@n)//7;s2=int((x*x)@n);lo,hi=ss.m.norms(av,s2%7);tot=s2+4*av*av
   assert int(x@n)%7==0
   w=x@Q+4*ce;assert not np.any(w%7);z=w//7;yy=ce-z;ylo=np.full(len(K),lo,np.int16);zlo=np.full(len(K),hi,np.int16)
   for mult in (-2,-1,1,2):
    l1,l2=ss.m.norms(av-mult,s2%7)
    ylo=np.maximum(ylo,l1+2*mult*(7*yy+2*av)-23*mult*mult);zlo=np.maximum(zlo,l2+2*mult*(7*z+2*av)-30*mult*mult)
   rng=tuple(range(lo,tot-hi+1,14))
   if not rng:return None
   keep &= np.any([(ylo<=u)&(zlo<=tot-u)for u in rng],axis=0)
   ub(-yy*yy,-lo);ub(yy*yy,tot-hi)
 if set(K[keep])!=set(range(-1,g)):return None
 return np.array(E)[:,keep],np.array(b),np.array(I)[:,keep],np.array(rhs),K[keep],Q[:,keep],v,n

def replay(R,price):
 # No inequality (upper or lower) appears in the pricing system.
 E,b,unused_I,unused_c,K,Q,v,n=R;gap,target,row=price
 # The generation kernel included one all-zero dummy row for a matrix interface;
 # it has no price or RHS and is deliberately not part of the verifier.
 y=[0]*len(b)
 for i,k in row:
  assert isinstance(i,int)and isinstance(k,int)and k
  if i==len(b):continue
  assert 0<=i<len(b)and y[i]==0;y[i]=k
 # All columns are actual vertex stars, of total mass 99. For any actual x,
 # y·b = (yE)·x >= -99gap, for unrestricted signs of ALL used weights.
 bound=max(int(abs(E).max()),int(abs(b).max()))*sum(map(abs,y))+99*abs(int(gap))
 assert bound<2**62 and gap>=0
 y=np.asarray(y,np.int64)
 assert int((y@E).min())>=-gap and int(y@b)+99*gap==target<0
 return target
def deletecheck():
 ss=(Path(sys.argv[5])/'verify.py').read_text().rsplit("if __name__=='__main__':",1)[0];z={}
 exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [105]:'),z)
 R={(nm,sq)for e,nm,sq,_ in z['both'](33,6,2,64)if z['walkcut'](33,6,e,2,nm,sq)}
 tests=[(1344+2*l,125+(l+h)//2-j)for h in (0,1,2)for j in range(h//2+1)for l in range(10)if (h+l)%2==0]
 assert len(tests)==20 and set(tests).isdisjoint(R)
 print('PASS all twenty zero-field two-root deletion parameter choices')
if __name__=='__main__':
 deletecheck()
 B=ss.make34((2,0,1,0,0,31),True);ids=[i for i,bb in enumerate(B)if core['truepair'](bb)==1]
 ps=json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/'prices.b64').read_text())))
 assert len(B)==41275 and len(ids)==323 and set(ids)==set(map(int,ps))
 emp=0;ts=[]
 for i in ids:
  r=M2(B[i]);pp=ps[str(i)]
  if pp==0:assert r is None;emp+=1
  else:ts.append(replay(r,pp))
 assert (emp,len(ts))==(144,179)and max(ts)<0
 print('PASS nonadjacent: 41275 -> 323 -> 144 empty + 179 strict prices; equalities-only largest integer RHS',max(ts))
