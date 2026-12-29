import numpy as np,json,itertools as I,sys


from pathlib import Path
CATS=json.loads(Path('core18.json').read_text())
boards=[list(map(int,r.split())) for r in Path('boards.tsv').read_text().splitlines()]
def bits(m,n):return [i for i in range(n)if m>>i&1]
def core(v):
 t,a,b,ip,im,*ws=v;A=np.zeros((30,30),dtype=np.int16)
 for i,m in enumerate(CATS[t]):A[i,[x+9 for x in bits(m,9)]]=1
 for j,m in enumerate(ws):A[bits(m,18 if j<3 else 21),j+18]=1
 A+=A.T.copy()
 P=np.zeros((2,30),dtype=np.int16);P[0,bits(a,9)]=1;P[1,[x+9 for x in bits(b,9)]]=1;P[:,18:21]=1
 Y=P.copy();Y[0,[x+9 for x in bits(511^b,9)]]=-1;Y[1,bits(511^a,9)]=-1;Y[:,21:]=-1
 assert np.all(A@Y.T==-4*Y.T-2)
 return A,P,Y
def masks(i):
 A,P,Y=core(boards[i]);N=Y<0;K=P@A;sep=(K==2)&(Y==0);V=27*np.eye(30,dtype=np.int16)+1-9*A
 T=12*np.eye(30,dtype=np.int16)+2-A-A@A
 f1=np.where((P>0)&(K==1),1,0); # roots
 L=6+12*(Y==1)-8*Y-3*K-f1@A
 rem=L-((Y==0)*K)@A

 assert rem.min()>=0 and T.min()>=0
 t,a,b,ip,im=boards[i][:5];xx=[]
 for h in range(3):
  for u in I.combinations(range(9),h):
   for v in I.combinations(range(9,18),h):
    F=u+v; ai=sum(P[0,j]for j in u); bj=sum(P[1,j]for j in v)
    for nn in range(3):
     if ai+nn>2 or bj+nn>2 or 2+ai+bj+nn-h not in range(10):continue
     for ee in I.combinations(range(18,21),nn):
      if 18 in ee and h>1:continue
      k=np.array([nn+ai,nn+bj],dtype=int);nC=2+ai+bj+nn-h;jj=F+ee
      if len(jj) and np.any(T[np.ix_(jj,jj)]==0):continue
      if any(k[l] and any(sep[l,j]for j in jj)for l in range(2)):continue
      if any(k[l]==2 and any(f1[l,j]for j in jj)for l in range(2)):continue
      for zz in I.combinations(range(21,30),nC):
       touch=F+ee+zz
       if not np.all(T[np.ix_(touch,touch)]):continue
       # any nonpositive outside sees at most RHS total weighted neutral neighbors. Check named neighbors.
       if any(sum(int(K[j,l]) for l in touch if not Y[j,l])>6-3*k[j]-sum(f1[j,l]for l in touch) for j in range(2)):continue
       br=np.zeros(30,np.int8);br[list(touch)]=1
       cc=A@br
       if np.any(cc>2-br):continue
       xx.append(br)
 return A,P,Y,np.vstack(xx)

def idx(A,P,Y,S):
 n=len(A);k=P@A;rt=(P==1)&(k==1);rhs=12*np.eye(n,dtype=np.int16)+2-A-A@A;r=6+12*(Y==1)-8*Y-3*k-rt@A-((Y==0)*k)@A
 if np.min(rhs)<0 or np.min(r)<0:return [],None,None
 kx=S@P.T;Q=S@A;use=np.all(Q<=2-S,axis=1)
 for j in range(2):
  use &= ~((kx[:,j]>0)&((S@((k[j]==2)&(Y[j]==0)).astype(np.int16))>0))
  use &= (S@((Y[j]==0)*k[j])+3*kx[:,j]+S@rt[j].astype(np.int16)<=6)
 for i in range(n):
  for j in range(i+1):
   if rhs[i,j]==0:use &= (S[:,i]*S[:,j]==0)
 x=S[use];L=[];R=[];tags=[]
 def add(g,b,tag):
  L.append(g);R.append(int(b));tags.append(tag)
 add(np.ones(len(x),dtype=np.int8),99-n,None)
 for i in range(n):
  for j in range(i+1):
   if rhs[i,j]:add(x[:,i]*x[:,j],rhs[i,j],(i,j))
 for j in range(2):
  for i in range(n):
   col=x[:,i]*(x@P[j]);add(col,r[j,i],('k',j,i))
 return x,np.array(L,dtype=np.int8),np.array(R,dtype=np.int16)
