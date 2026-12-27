from itertools import product,combinations,permutations
def foursets(case):
 ends,L3,L4,FF=case
 assert all(ends[j^1]==0 for j in L3+L4)
 U=[j^1 for j in L3];pos=[next(x for x in k if ends[x]==1)for k in FF]
 assert len(set(U+pos))==4
 opts=[];a=[]
 for bits in product((0,1),repeat=4):
  local=tuple(sorted([x for b,x in zip(bits,U+pos)if not b]))
  if len(local)not in(1,2):continue
  choices=[(local,())]if len(local)==2 else [(tuple(sorted(local+(k,))),(j,))for j,k in enumerate(L4)]
  for slot,at in choices:
   if slot in FF or slot==L4 or slot[0]^1==slot[1]:continue
   a.append((bits,slot,at))
 for x,y in permutations(a,2):
  if sum(i!=j for i,j in zip(x[0],y[0]))!=2:continue
  if x[1]==y[1] or ((1 in x[2])!=(0 in y[2])):continue
  # The two distinct F4 have already exhausted their two common neighbors in X; common p-anchor C4 would be an additional ordinary common neighbor.
  if set(x[2])&set(y[2]):continue
  opts.append((x,y))
 return opts

from itertools import combinations,product
from collections import Counter
import numpy as np
from scipy.sparse import coo_matrix,vstack,csr_matrix

def motif(case,bs,hh,theta):
 sig,C3,C4,FF=case;U=[x^1 for x in C3];U4=[x^1 for x in C4];b=[next(j for j in ff if sig[j]==1)for ff in FF];r=[16,17];dv=[18,19];v=[20,21];z=15;p=14;f3=[23,24];f4=[25,26];C=C3+C4;F=tuple(f3+f4);N=27
 ei=next(j for j in range(2)if not bs[0][0][j]);er=1-ei;hb=next(j for j in range(2)if not bs[hh][0][j+2]);vb=1-hb
 if tuple(sorted((C3[er],b[hb])))in FF:return
 X=set(range(N))-set(C)-set(F);cS=[{p,U[j],r[j]}for j in range(2)]+[{p,U4[j],z,dv[j]}for j in range(2)];fS=[{z,v[j],b[j]}for j in range(2)]+[{U[ei],r[er],*(v[j]if bs[k][0][j+2]else b[j]for j in range(2))}for k in range(2)]
 parents={z:C4,r[er]:(C3[er],b[hb]),**dict(zip(f3,FF)),**dict(zip(f4,[w[1]for w in bs]))}
 def e(i,j):return(min(i,j),max(i,j))
 known={}
 def declare(i,j,w):
  ed=e(i,j);assert ed not in known or known[ed]==int(w),(ed,w,known.get(ed));known[ed]=int(w)
 for i in range(N):declare(i,i,0)
 for i in range(14):declare(p,i,1)
 for i in range(15,N):declare(p,i,0)
 for i,j in combinations(range(14),2):declare(i,j,(i^1)==j)
 for k,a in parents.items():
  for j in range(14):declare(k,j,j in a)
 for x,s0 in zip((*C,*F),cS+fS):
  for j in X:declare(x,j,j in s0)
 for a0,b0 in combinations(F,2):declare(a0,b0,0)
 sign=[(0 if j>=3 else j)for j in sig]+[-1,0,0,0,-1,-1,1,1,1,-1,-1,-1,-1]
 plus=[j for j,vv in enumerate(sign)if vv==1];minus=[j for j,vv in enumerate(sign)if vv==-1];q=sign.index(-1)
 for i,j in combinations(plus,2):declare(i,j,0)
 for i,j in combinations(minus,2):declare(i,j,{i,j}=={p,q})
 for j in range(2):
  declare(r[er],v[j],j==hb and theta);declare(U[ei],v[j],j==vb or not theta)
 declare(dv[hh],22,1)
 for j in range(2):declare(dv[hh],v[j],0)
 declare(dv[hh],z,1);declare(dv[1-hh],z,0)
 declare(v[0],z,1);declare(v[1],z,1);declare(22,z,0)
 Elist=[ed for ed in combinations(range(N),2)if ed not in known];idx={ed:j for j,ed in enumerate(Elist)};n=len(Elist);eq=[];ls=[]
 def row(terms,op,rhs):
  co=Counter()
  for ed,k in terms:
   if ed in known:rhs-=known[ed]*k
   else:co[idx[ed]]+=k
  (eq if op=='='else ls).append((co,rhs))
 for u in range(15,N):row([(e(u,i),1)for i in range(14)],'=',2)
 for i in range(N):
  if sign[i]==1:continue
  row([(e(i,j),1)for j in plus],('='if sign[i]==-1 else'<='),(3 if i in (p,q)else 2))
 def ac(X,Y,k):return[(e(i,j),k)for i in X for j in Y]
 for i in range(4):
  for j in range(i+1):
   row(ac(cS[i],cS[j],1)+ac(fS[i],fS[j],-1),'=',0)
   if i!=j:row(ac(cS[i],fS[j],1)+ac(cS[j],fS[i],-1),'=',0)
 for i,j in combinations(range(N),2):
  di=e(i,j);rhs=2-known.get(di,0);co=Counter()
  if di in idx:co[idx[di]]+=1
  for k in range(N):
   a=e(i,k);b0=e(j,k);va=known.get(a);vb0=known.get(b0)
   if va==0 or vb0==0:continue
   if va==vb0==1:rhs-=1;continue
   if va==1:co[idx[b0]]+=1;continue
   if vb0==1:co[idx[a]]+=1;continue
   co[n]+=1;ls.append((Counter({idx[a]:1,idx[b0]:1,n:-1}),1));n+=1
  ls.append((co,rhs))
 def conv(rows):
  ii=[];jj=[];vv=[]
  for i,(co,r0)in enumerate(rows):
   for k,a in co.items():
    if a:ii.append(i);jj.append(k);vv.append(a)
  return coo_matrix((np.asarray(vv,np.int32),(ii,jj)),shape=(len(rows),n),dtype=np.int32).tocsr(),np.array([q for _,q in rows],np.int32)
 E,l=conv(eq);L,d=conv(ls);return E,l,L,d,Elist
