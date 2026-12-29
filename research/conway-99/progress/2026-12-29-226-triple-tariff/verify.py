from pathlib import Path
import json
from functools import reduce
from math import gcd
import numpy as np
from itertools import product,combinations_with_replacement
from math import comb
MODS=[(1,4,6),(1,5,5),(2,5,6)]
def build(case,add=False):
 a,r,s=case
 ns=[0,8-(r-a),8-(s-a),2-a,1,r-a,s-a,a];C=[i for i,j in enumerate(ns)if j];n=len(C)
 # signs in four tip zones as three-bit codes; identical count categories are not equated.
 V=[[0]*3+[1]*3+[2]*3+[3]]*2+[[0]*6+[4]*4]*2
 E=[(i,j)for i,j in combinations_with_replacement(C,2)if not(i&j)and(ns[i]*ns[j]>(i==j))]
 sp=[(v,j,k)for v,z in enumerate(V)for j,k in combinations_with_replacement(sorted(set(z)),2)if j!=k or z.count(j)>=2]
 X=[(i,v,l,h)for i in C for v,l,h in sp if not (i&(l|h))]
 Q=[('e',i,j)for i,j in E]+[('x',i,v,k,h) for i,v,k,h in X];Eidx={e:t for t,e in enumerate(E)};q=len(Q);Emax=len(E)
 zero=lambda:np.zeros(q,dtype='int64')
 def tips(v,i,bit):
  return [(t,int(bool(j&bit))+int(bool(k&bit)))for t,name in enumerate(Q)if len(name)==5 for _,m,w,j,k in [name]if m==i and w==v]
 def Ne(i,mask):
  L=zero()
  for t,(j,k)in enumerate(E):
   L[t]+=(i==j)*int(bool(mask(k)))+(i==k)*int(bool(mask(j)))
  return L
 eq=[];b=[];ineq=[];rhs=[]
 for i in C:
  for v,zone in enumerate(V):
   L=zero()
   for t,nm in enumerate(Q):
    if len(nm)==5 and nm[1:3]==(i,v):L[t]=1
   eq.append(L);b.append(ns[i])
  for bit in (1,2,4):
   L=Ne(i,lambda k:k&bit)
   for v in range(4):
    for t,w in tips(v,i,bit):L[t]+=w
   eq.append(L);b.append(4*ns[i] if not i&bit else 0)
  ineq.append(Ne(i,lambda k:True));rhs.append(6*ns[i])
 for v,j,k in sp:
  L=zero()
  for t,nm in enumerate(Q):
   if len(nm)==5 and nm[2:]==(v,j,k):L[t]=1
  xx=V[v].count(j);yy=V[v].count(k);ineq.append(L);rhs.append(comb(xx,2)if j==k else xx*yy)
 for v in (0,1):
  L=zero()
  for t,nm in enumerate(Q):
   if len(nm)==5 and nm[1:3]==(4,v):L[t]=nm[3:].count(3)
  eq.append(L);b.append(1)
  # The two common R have exactly one shared zero in this wing, so their pair labels differ.
  # Their total four contacts take all three common zeros in this wing (enforced later at station level).
 for k,(i,j)in enumerate(E):
  L=zero();L[k]=1;ineq.append(L);rhs.append(ns[i]*ns[j]if i!=j else comb(ns[i],2))
 # Positive semidefinite principal true inner Gram; old square/leaf and 3 fields.
 m=8+n;dg=np.r_[[1]*8,[ns[i]for i in C]];G=np.zeros((m+4,m+4),dtype='int64');Adj=np.zeros((m,m),dtype='int64')
 for i,j in product(range(2),range(2)):
  t=4+2*i+j;j+=2
  for v,w in ((i,j),(i,t),(j,t)):Adj[v,w]=Adj[w,v]=1
 G[:m,:m]=2*np.outer(dg,dg)+21*np.diag(dg)-7*Adj
 F=[[1,1,-1,-1,*[-1]*4,*[-int(bool(i&bit))for i in C]] if bit in(1,2)else [-1,-1,1,1,*[-1]*4,*[-int(bool(i&bit))for i in C]]for bit in(1,2,4)]
 G[m:m+3,:m]=(7*np.array(F)+4)*dg;G[:m,m:m+3]=G[m:m+3,:m].T
 G[m:m+3,m:m+3]=[[26,12,r],[12,26,s],[r,s,26]]
 G[-1,:m]=-11*dg;G[:m,-1]=-11*dg;G[-1,m:m+3]=-22;G[m:m+3,-1]=-22;G[-1,-1]=99
 if add:
  nn=len(G);M=np.zeros((nn+2,nn+2),dtype='int64');M[:nn,:nn]=G
  for v in (0,1):
   pre=2*dg.copy();pre[v]-=7;pre[8+C.index(4)]-=7
   vv=np.r_[pre,[-3,-3,4,-11]];M[nn+v,:nn]=vv;M[:nn,nn+v]=vv;M[nn+v,nn+v]=23
  M[nn,nn+1]=M[nn+1,nn]=-5;G=M
 return ns,C,V,E,Q,np.array(eq),np.array(b),list(ineq),list(rhs),G
def setup(case,add):
 ns,C,V,E,Q,A,b,R,h,G=build(case,add)
 Vset=[sorted(set(wing))for wing in V];tags=['o']+[('c',i)for i in C]+[(v,j)for v in range(4)for j in Vset[v]];n=np.array([32]+[ns[i]for i in C]+[V[v].count(j)for v in range(4)for j in Vset[v]])
 hit=lambda i: np.array([int(bool(i&(1<<k)))for k in range(3)],int)
 num=np.zeros((3,len(tags),len(Q)+1),dtype='int64');num[:,0,-1]=60
 for k,q in enumerate(Q):
  if q[0]=='e':
   _,i,j=q
   for l,r in ((i,j),(j,i)):
    num[:,tags.index(('c',l)),k]+=hit(r)
    num[:,0,k]-=hit(r)
  else:
   _,i,v,l,h_=q
   for j in (l,h_):num[:,tags.index((v,j)),k]+=hit(i)
 N=np.zeros((3,3,len(Q)+1),dtype='int64');N[:,:,-1]=12*sum(ns[i]*np.outer(hit(i),hit(i)) for i in C)+200
 for k,(i,j)in enumerate(E):
  v=np.outer(hit(i),hit(j));N[:,:,k]-=v+v.T
 codes=np.array([q for q in product(range(-2,3),repeat=3)if next((i for i in q if i),-1)>0 and reduce(gcd,q,0)==1])
 F=np.einsum('ak,klz->alz',codes,num);T=np.einsum('ak,akz->az',codes,np.einsum('ak,klz->alz',codes,N))
 return (ns,C,V,E,Q,A,b,R,h,G),n,codes,F,T

def row(cut,model):
 (ns,C,V,E,Q,A,b,R,h,G),n,codes,F,T=model
 ty,v=cut
 if ty=='p':
  a=list(map(int,v));r=np.zeros(len(Q),dtype='int64')
  for k,(i,j)in enumerate(E):r[k]=14*a[8+C.index(i)]*a[8+C.index(j)]
  return r,np.array(a)@G@a
 code,levels=v;co=np.array(levels);fn=(2*co+1)@F[code]-T[code]
 return fn[:-1],(co*(co+1))@n-fn[-1]

def verify():
 d=json.loads((Path(__file__).parent/'prices.json').read_text())
 keys=[(r,s,a) for a in (1,2) for r in range(7)for s in range(r,7) if r+s==9+a]
 assert sorted(keys)==[(4,6,1),(5,5,1),(5,6,2)]
 assert [i[0]for i in d]==[[1,4,6],[2,5,6],[1,5,5]]
 for ca,extra,cert in d:
  assert extra==(ca==[1,5,5])
  mod=setup(ca,extra);(ns,C,V,E,Q,A,b,R,h,G),n,codes,F,T=mod
  ub=[ns[i]*ns[j]if i!=j else comb(ns[i],2)for i,j in E]+[ns[q[1]]for q in Q[len(E):]]
  co=[0]*len(Q);rhs=0
  for c,w in cert['weights']:
   assert type(w) is int and w!=0
   ty,v=c
   if ty=='eq':assert 0<=v<len(b);rr,bb=A[v],b[v]
   else:
    assert w>0
    if ty=='base':assert 0<=v<len(h);rr,bb=R[v],h[v]
    else:
     assert ty in ('m','p')
     if ty=='p':assert len(v)==len(G)and max(map(abs,v))<100000
     else:assert len(v)==2 and 0<=v[0]<len(codes)and len(v[1])==len(n)and max(map(abs,v[1]))<100
     rr,bb=row(c,mod)
   rhs+=w*int(bb)
   for i in np.flatnonzero(rr):co[i]+=w*int(rr[i])
  gap=-rhs+sum(min(0,w)*u for w,u in zip(co,ub))
  assert gap==cert['gap']>0
  print('PASS',ca,'added compulsory adjacency',extra,'prices',len(cert['weights']),'columns',len(Q),'strict gap',gap)
if __name__=='__main__':verify()
