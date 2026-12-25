from geometry import *
# p q x t nearX+ - O nearT+ - O far+ - U C O
I=list(range(15)); pairs=list(combinations(I,2));uv=list(combinations_with_replacement(I,2));eye=np.eye(15,dtype=int)
pi,pj=np.array(pairs).T; ui,uj=np.array(uv).T;eq=(ui==uj).astype(int)
roles=[0,1,2,3,4,4,7,4,4,7,4,4,5,6,7];signs=[0]*4+[1,-1,0,1,-1,0,1,-1,0,0,0]
def row(i,D):
 d=np.asarray(D);u=eye[i]
 return np.r_[u,u[pi]*d[pj]-u[pj]*d[pi],d[ui]*(d[uj]-eq)+u[ui]*d[uj]]
def tri(u):
 for a in range(u+1):
  for b in range(u+1-a):yield (a,b,u-a-b)
@lru_cache(None)
def signed(s):
 n=[1]*4+[3,3,5,2,2,8,6,6,2*s,22-s,38-s];c=[]
 for v in range(4,15):
  r=roles[v];sg=signs[v]
  for m in deck:
   p,q,x,t=bits(m)
   if not (x==int(v in (4,5,6)) and t==int(v in (7,8,9))):continue
   if p+q==2 and r!=6:continue
   for a,b in product(range(1 if r==4 else 5),range(1 if r==5 else 2*s//5+1)):
    if r in (5,6) and a>=3 or r==7 and (a>=4 or x and a>=3):continue
    d=getd(r,m,a,b);X=2-x-t-p-q;T=2-t-x-p
    if min(d)<0 or min(X,T)<0:continue
    fp=4*(sg==-1) if sg else a; fn=4*(sg==1) if sg else a
    for xcnt,tcnt in product(tri(X),tri(T)):
     xx,xm,xo=xcnt;tt,tm,to=tcnt
     dd=d[:4]+list(xcnt)+list(tcnt)+[fp-xx-tt,fn-xm-tm,d[5],d[6],d[7]-xo-to]
     if min(dd)<0 or any(dd[i]>n[i]-(i==v) for i in I):continue
     c.append(row(v,dd))
 return np.array(c).T
def rhs_(case,z,k):
 s,ap,aq,cp,cq=case;n=[1]*4+[3,3,5,2,2,8,6,6,2*s,22-s,38-s]
 rr=np.r_[n,[0]*len(pairs),[2*n[i]*(n[j]-(i==j)) for i,j in uv]]
 rows=[]
 def one(sig):return [int(sig==1),int(sig==-1),int(sig==0)]
 for i,(a,b) in enumerate([(ap,cp),(aq,cq),(3,0),(2,0)]):
  d=getd(i,adj[i],a,b)
  vals=[[0]*6,one(z)+one(k),[3,3,5,0,0,0],[0,0,0,2,2,8]][i]
  xx,xm,xo,tt,tm,to=vals
  dd=d[:4]+vals+[a-xx-tt,a-xm-tm,d[5],d[6],d[7]-xo-to]
  if min(dd)<0:return None
  rows.append(row(i,dd))
 return rr-sum(rows)
