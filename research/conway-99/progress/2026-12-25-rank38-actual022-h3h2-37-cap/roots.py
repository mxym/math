from geometry import *
from functools import lru_cache
# 0..3 pqxt 4 y fixed other hat; p-deck,q-deck,far indexed group 0=M,1=U,2=C,3=O
I=range(17);eye=np.eye(17,dtype=int)
pa=np.array(list(combinations(I,2))).T;uv=np.array(list(combinations_with_replacement(I,2))).T;equal=(uv[0]==uv[1]).astype(int)
def level(i,d):
 d=np.array(d);u=eye[i];j,k=pa;v,w=uv
 return np.r_[u,u[j]*d[k]-u[k]*d[j],d[v]*(d[w]-equal)+u[v]*d[w]]
@lru_cache(None)
def choices(n):
 return tuple(v for v in product(range(n+1),repeat=4) if sum(v)==n)
def sizes(case):
 s,ap,aq,cp,cq=case
 P=[2*ap,2*cp,7-ap-cp,4-ap-cp];Q=[2*aq,2*cq,8-aq-cq,4-aq-cq]
 return [1]*5+P+Q+[z-a-b for z,a,b in zip([22,2*s,21-s,51-s],P,Q)]
def rows(c,m,dy,a,b):
 y=c==4;p,q,x,t=bits(m);cl=6 if y else 4+(c-5)%4
 D=getd(cl,m,a,b)
 C=[D[4],D[5],D[6]-dy,D[7]]
 if min(C)<0:return
 if y:P=Q=1
 else:
  P=2-p-x-dy-t;Q=2-q-x-dy
 for pp,qq in product(choices(P) if P>=0 else [],choices(Q) if Q>=0 else []):
  f=[z-u-v for z,u,v in zip(C,pp,qq)]
  if min(f)>=0:yield D[:4]+[dy]+list(pp)+list(qq)+f
@lru_cache(None)
def allrows():
 L=[]; cs=[]
 for a,b in product(range(3),range(4)):
  for dd in rows(4,3,0,a,b):
   L.append(level(4,dd));cs.append((4,dd))
 for c in range(5,17):
  gr=(c-5)//4;cl=4+(c-5)%4
  for m in deck:
   p,q,x,t=bits(m)
   if (p,q)!=[(1,0),(0,1),(0,0)][gr]:continue
   if (x or t) and cl in (5,6):continue
   for a,b,dy in product(range(1 if cl==4 else 4),range(1 if cl==5 else 4),range(2)):
    if cl in (5,6) and a>=3 or cl==7 and x and a>=3 or (x and dy):continue
    for dd in rows(c,m,dy,a,b):
     L.append(level(c,dd));cs.append((c,dd))
 return np.array(L).T,cs
def setup(case,k):
 n=sizes(case);s,ap,aq,cp,cq=case;A,cc=allrows()
 nz=[i for i,(c,d) in enumerate(cc) if n[c] and all(d[j]<=n[j]-(j==c) for j in I)]
 sp=A[:,nz]
 y=np.r_[n,[0]*len(pa[0]),[2*n[i]*(n[j]-(i==j)) for i,j in uv.T]]
 for i,(a,b) in enumerate([(ap,cp),(aq,cq),(3,0),(2,0)]):
  d=getd(i,adj[i],a,b); dy=int(i<2);M=[d[4],d[5],d[6]-dy,d[7]]
  if i==0:pp=n[5:9];qq=[0]*4
  elif i==1:pp=[0]*4;qq=n[9:13]
  elif i==2:pp=[0]*4;qq=[1,0,0,0]
  else:pp=[0]*4;qq=[k,0,0,1-k]
  vals=d[:4]+[dy]+pp+qq+[z-u-v for z,u,v in zip(M,pp,qq)]
  assert min(vals)>=0,(case,i,vals)
  y-=level(i,vals)
 return sp,y
