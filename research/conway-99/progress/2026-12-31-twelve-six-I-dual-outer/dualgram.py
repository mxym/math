import numpy as np
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ,Matrix
def exactqr(A,qq,ss,ee):
 # q-neutral Gram scaled by 9, inner product of a new station-center column divided by 7.
 G0=9*A-11*np.outer(qq,qq); M=DomainMatrix.from_Matrix(Matrix(G0));_,p=M.rref();p=list(p)
 H=M.extract(p,p); inv,dd=H.inv_den();dd=int(dd);N=np.array(inv.to_Matrix().tolist(),dtype=object)
 if dd<0:dd=-dd;N=-N
 # Check PSD by inertia over rational independent submatrix (LDL, all positive diagonal).
 gh=G0[np.ix_(p,p)];last=1
 for j in range(1,len(p)+1):
  h=DomainMatrix.from_Matrix(Matrix(gh[:j,:j])).det()
  if int(h)<=0:return None
 # (9*7 f +7*q)/7 =9 f+q. station norm 196/49 =4.
 vals=9*ss+qq; null=[]
 if len(p)<len(qq):
  GU=G0[np.ix_(p,np.arange(len(qq)))].astype(object);nl=N@GU;null=[(j,nl[:,j])for j in range(len(qq))if j not in p]
 for j,t in null:
  ok=vals[:,p].astype(object)@t==vals[:,j].astype(object)*dd;ee&=ok
 # Every monomial exact with fixed chunk size. Small vectors allow no int64 overflow.
 V=vals[:,p].astype('int64');assert abs(V).max()<100 and len(p)<64
 scale=1<<19;sign=np.sign(N);s=np.abs(N);hit=np.zeros(len(V),dtype=object);power=1
 while np.any(s):
  part=np.array((s%scale)*sign,dtype=np.int64); sh=np.sum((V@part)*V,axis=1);hit+=sh.astype(object)*power;power*=scale;s//=scale
 return ee&(hit<=4*dd)
def filter(A,S,wh,n,F,wf,v,u,uo,U,U2):
 qq=np.r_[np.ones(26,int),np.full(5,2)];g=np.zeros((31,31),int);g[:26,:26]=21*np.eye(26,dtype=int)-7*A+2
 g[:26,26:]=7*np.c_[S[:,4:8],U]+4;g[26:,:26]=g[:26,26:].T
 G=F[:,4:8].T@(n[:,None]*F[:,4:8]);g[26:30,26:30]=G
 sig=wf+2*(wf==-2);g[26:30,30]=F[:,4:8].T@(n*(wf-7*sig))//2;g[30,26:30]=g[26:30,30];g[30,30]=U2
 ss=np.c_[-v,F[u,4:8],uo];ans=exactqr(g,qq,ss,np.ones(len(ss),bool));return np.zeros(len(ss),bool) if ans is None else ans
