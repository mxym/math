import sys,itertools as I,numpy as np
from collections import Counter,defaultdict
from scipy.sparse import coo_matrix,csr_matrix,eye,hstack
import json
from farprofiles2164 import R,X,Y,B,Q,S,C,h,T,tt,n
YY=[600,638,378,98,60,583,488,554,241,207,148,482];AD=[578,1153,1288,2116,416,2576,137,82,532,289,2054,1064];total=(1<<12)-1;yy=X[YY];RR=np.array([[int(a>>j&1)for j in range(12)]for a in AD],dtype=int);assert np.array_equal(RR,RR.T)
def make():
 q=Q-yy.T@yy;np.fill_diagonal(q,10-yy.sum(axis=0));fc=S[YY]-RR@yy;cn=2-RR-yy@yy.T-RR@RR;np.fill_diagonal(cn,0);assert q.min()>=0 and fc.min()>=0 and cn.min()>=0
 def z(t):return int(t in(17,24))-int(t in(22,28))
 E=defaultdict(list);b={};U=defaultdict(list);d={};cap=[];words=[]
 def eq(k,j,x,y):
  E[k].append((j,x));b[k]=y
 def ub(k,j,x,y):
  U[k].append((j,x));d[k]=y
 oldpos=(np.isin(h,[3,6])).astype(int);used={tuple(ss):sum(all(yy[l,s]for s in ss)for l in range(12))for ss in I.combinations(range(24),3)}
 for w,(t,*wi) in enumerate(R):
  if t in(19,21):continue
  if any(q[a,b]<=0 for a,b in I.combinations(wi,2))or any(used[tuple(ab)]for ab in I.combinations(wi,3)):continue
  ov=yy@X[w];allow=[i for i in range(12)if C[w,YY[i]]and all(fc[i,u]>0 for u in wi)]
  for k in range(min(8,len(allow))+1):
   for ns in I.combinations(allow,k):
    if sum(1 if i<6 else -1 for i in ns)!=z(t):continue
    apos=sum(oldpos[i]for i in wi)+sum(i<6 for i in ns)
    if not 1<=apos<=2:continue
    if any(cn[i,j]==0 for i,j in I.combinations(ns,2)):continue
    if ns:
     ix=list(ns);m=np.zeros(12,int);m[ix]=1
     if any(ov+RR@m+m>2)or any(yy[ix].sum(axis=0)>S[w]):continue
    j=len(cap);cap.append(1);words.append((w,ns));ub(('w',w),j,1,1)
    eq(('type',t),j,1,int(tt[t])); 
    for a,na in I.combinations(wi,2):eq(('p',a,na),j,1,int(q[a,na]))
    for ab in I.combinations(wi,3):ub(('tri',*ab),j,1,1-used[ab])
    for a in wi:eq(('ts',a,t),j,1,0)
    for a in ns:
     eq(('fdeg',a),j,1,int(8-RR[a].sum()));eq(('fsgn',a),j,z(t),1 if a<6 else -1)
     for u in wi:eq(('f',a,u),j,1,int(fc[a,u]))
    for a,aa in I.combinations(ns,2):ub(('fc',a,aa),j,1,int(cn[a,aa]))
 nw=len(cap);pre=Counter()
 for a in range(24):
  ocur=Counter(Y[w]for w in YY if X[w,a])
  for p in B[a]:
   if any(p[t]<v for t,v in ocur.items()):continue
   j=len(cap);cap.append(1);eq(('profile',a),j,1,1)
   for t in T:
    if p[t]!=ocur[t]:eq(('ts',a,t),j,-int(p[t]-ocur[t]),0)
 # Add required rows even when a positive demand has no witness.
 for a,u in I.product(range(12),range(24)):
  k=('f',a,u);E[k];b[k]=int(fc[a,u])
 for a,j in I.combinations(range(24),2):k=('p',a,j);E[k];b[k]=int(q[a,j])
 for t in T:
  if t not in (19,21):k=('type',t);E[k];b[k]=int(tt[t])
 def mat(tab,rr):
  key=list(tab);xs=[(k,j,x)for k,i in enumerate(key)for j,x in tab[i]];ii,jj,xx=zip(*xs);return coo_matrix((xx,(ii,jj)),shape=(len(key),len(cap)),dtype=int).tocsr(),np.array([rr[i]for i in key],dtype=int),key
 e,b,ek=mat(E,b);u,d,uk=mat(U,d);return e,b,ek,u,d,uk,nw,np.array(cap,dtype=int),words

if __name__=='__main__':
 E,b,ek,U,d,uk,nw,cap,words=make()
 l,v=json.load(open('exact.json'));assert len(l)==len(b) and len(v)==len(d) and max(v)<=0
 def paired(mat,co,out):
  mat=mat.tocoo()
  for i,j,x in zip(mat.row,mat.col,mat.data):out[int(j)]+=int(x)*int(co[int(i)])
 coeff=[0]*len(cap);paired(E,l,coeff);paired(U,v,coeff)
 diff=sum(int(x)*int(y)for x,y in zip(b,l))+sum(int(x)*int(y)for x,y in zip(d,v))-sum(int(u)*max(0,k)for u,k in zip(cap,coeff))
 assert (nw,len(cap),len(b),len(d),diff)==(950,992,735,1414,489058)
 print('Joint chart rejected by exact signed integer gap:',diff)
