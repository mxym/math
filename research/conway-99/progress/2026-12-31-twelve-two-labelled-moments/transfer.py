import numpy as np,collections,itertools,sys
def prof(t):
 # Over-cover the 231 survivors by using all 392 initial Euler graphs.
 dd=collections.Counter()
 for e,j,b,s,A in atlas.enum():
  for pos in itertools.combinations(range(12),t):
   mask=sum(1<<i for i in pos);ep=sum((A[i]&mask).bit_count() for i in pos)//2;aa=sum(A[i].bit_count()for i in pos)-2*ep;twok=4*t-12+e//2-aa
   if twok<0 or twok%2:continue
   k=twok//2;x2=76-3*t+2*t*t-14*k
   if x2<11*(8-t)or(t==2 and k) or(t==3 and k>2):continue
   dd[(e,ep,aa,k)]+=1
 return dd
def gram(t,F,N,G):
 W=F[:,4:8].sum(1)-F[:,:4].sum(1);O=abs(W)%2;S=sum(N*O*W);assert S==2*t-12 and sum(N*O)==12
 qs=np.r_[np.ones(4,int),np.full(4,2)];q=np.r_[qs,8-t,4];tw=F.T@(N*W);xx=tw-7*(F.T@(N*O*W))-2*qs*S;yy=7*(F.T@(N*O))+24*qs-tw;assert not np.any(xx%2)and not np.any(yy%2)
 A=np.zeros((10,10),dtype=int);A[:8,:8]=G;A[:8,8]=A[8,:8]=xx//2;A[:8,9]=A[9,:8]=yy//2
 return A,q
def complete(A,t,pi):
 e,ep,a,k=pi;em=e-a-ep;m=12-t;A=A.copy();x=76-3*t+2*t*t-14*k;y=148-6*t-7*e//2;cross=21*m+2*m*m-14*em-x-y;assert cross%2==0;A[8,8]=x;A[9,9]=y;A[8,9]=A[9,8]=cross//2;return A
