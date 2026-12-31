import numpy as np
def gram(obj):
 k,A,wh,F,n,sp,pool=obj;wf=F[:,4:8].sum(1)-F[:,:4].sum(1);W=wf[wh];U=A[:,4:].sum(1)-3*(W==-2)-3*W-4;S=F[wh];sig=wf+2*(wf==-2);q=np.r_[np.ones(26,int),np.full(5,2)];g=np.zeros((31,31),int);g[:26,:26]=21*np.eye(26,dtype=int)-7*A+2
 g[:26,26:]=7*np.c_[S[:,4:8],U]+4;g[26:,:26]=g[:26,26:].T;g[26:30,26:30]=F[:,4:8].T@(n[:,None]*F[:,4:8]);g[26:30,30]=g[30,26:30]=F[:,4:8].T@(n*(wf-7*sig))//2;g[30,30]=130-14*k;return 9*g-11*np.outer(q,q)
