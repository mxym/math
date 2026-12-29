from boards import *
def go(es,E,b,c):
 n=len(E);pair=list(itertools.combinations(range(n),2));u=np.array([i for i,j in pair]);v=np.array([j for i,j in pair])
 ac=np.maximum(0,2-E-E@E)
 XX=(np.arange(1<<17,dtype=np.int64)[:,None]>>np.arange(17))&1
 X=XX.copy()
 X=X[X.sum(1)<=14];X=X[X[:,:4].sum(1)<=1]
 for i,j in pair:
  if ac[i,j]==0:X=X[(X[:,i]*X[:,j])==0]
 # all external sites accessible only by adjacency to board; if connected to any corner, belongs to its ten-set
 for i in range(n):
  X=X[(X@E[i]<=2-X[:,i])]
 zone=X[:,:4].argmax(1);zone[X[:,:4].sum(1)==0]=4
 # slots in Vp/Vq/Vh/Vz/W. Fields no positive left.
 cat=[];rows=[]; costs=[]
 labels=[]
 gp=[(z,B,C)for z in range(5)for B,C in itertools.product((0,1),repeat=2)if
 (z<2 and (B or C))or(z==2 and B==0)or(z==3 and C==0)or(z==4 and not(B and C))]
 pop={(z,B,C):n0 for z,B,C,n0 in
 [(z,i,j,3 if i*j else 2)for z in (0,1)for i,j in [(1,1),(0,1),(1,0)]]+
 [(2,0,1,4),(2,0,0,6),(3,1,0,4),(3,0,0,6),(4,1,0,2),(4,0,1,2),(4,0,0,47)]}
 A=1*((b==-1)&(c==0));B=1*((c==-1)&(b==0));R=1*((b==-1)&(c==-1))
 for j,(z,fb,fc)in enumerate(gp):
  xx=X[zone==z]
  if fb or fc:xx=xx[xx[:,8:11].sum(1)==0]
  if z in (2,3)and not(fb or fc):xx=xx[xx[:,8:11].sum(1)==1]
  if z==4 and(fb or fc):xx=xx[xx[:,4:8].sum(1)==0]
  if fb and fc:xx=xx[(xx[:,4:8].sum(1))==0]
  dp=int(z<2);ba=4-4*fb+dp;ca=4-4*fc+dp
  xx=xx[(xx@(b==-1)<=ba)&(xx@(c==-1)<=ca)]
  for k in range(5):
   da=k;db=k+4*(fb-fc)
   if fb==1 and fc==0 and k!=0:continue
   if fb==0 and fc==1 and k!=4:continue
   if fb==fc and k>3:continue
   if fb==fc==1 and k>2:continue
   xk=xx[(xx@A<=da)&(xx@B<=db)&(xx@R<=ba-da)&(xx@R<=ca-db)]
   if not len(xk):continue
   sta=xk.astype(int)
   xt=sta*int(fb==1 and fc==0); pr=sta[:,u]*sta[:,v]
   xxr=np.tile(np.eye(len(gp),dtype=int)[j],(len(sta),1))
   # A^2 1_A=(12I-E+2J)1_A: k_M=E A + sum_{ext in A} col
   # desired sum ext k_j incidence + (I+E) k_M =22+12A
   AA=k*sta+xt@(np.eye(n,dtype=int)+E)
   # scalar sum k =154 ; R*k includes known R-site k contributions via xt
   one=np.ones((len(sta),1),int)
   m=np.column_stack([xxr,sta,pr,sta*(-fb),sta*(-fc),AA, k*one+xt.sum(1)[:,None],k*(fb*fc)*one+(xt@R)[:,None],xt])
   labels.extend((j,k,tuple(v))for v in sta);rows.extend(m);costs.extend([0 if fb!=fc else (k-1+fb)*(k-2+fb)//2]*len(m))
 v0=E@A;tar0=np.concatenate([[pop[t]for t in gp],14-E.sum(1),ac[u,v],-4-4*b-E@b,-4-4*c-E@c,22+12*A-(np.eye(n,dtype=int)+E)@v0,[154-v0.sum(),6-R@v0]])
 # add only known k equality rows; new convex cost at six special tips
 kbase=np.array([3,3,0,4,1,1,1,1,0,0,0],int)
 M=np.array(rows,dtype=int).T
 known=np.arange(11);tar=np.concatenate([tar0,kbase-v0[:11],-v0[11:]])
 nvar=M.shape[1]; ts=range(4); nn=6*len(ts)
 M2=np.zeros((len(tar),nn),dtype=int);MC=np.zeros((6,nn),dtype=int);cost2=[]
 for i,j in itertools.product(range(6),ts):
  M2[-6+i,i*4+j]=-j; MC[i,i*4+j]=1;cost2.append((j-1)*(j-2)//2)
 M=np.block([[M,M2],[np.zeros((6,nvar),int),MC]])
 tar=np.r_[tar,np.ones(6,int)];costs=np.r_[costs,cost2]
 # no known contribution at p,q (k=3), shared leaves (k=1), common T(k=0)
 from labels import setup
 return setup(es,M,tar,costs,labels,gp,pop,E,b,c)
