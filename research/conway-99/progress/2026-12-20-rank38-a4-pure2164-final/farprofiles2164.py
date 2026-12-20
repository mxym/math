import itertools as I,numpy as np,sys
from collections import Counter,defaultdict
N=24
def read():
 pp=iter(map(int,open('global4-2164.in').read().split()));n=next(pp);Q=np.array([[next(pp)for _ in range(N)]for _ in range(N)]);tt=np.array([next(pp)for i in range(30)]);R=[[next(pp)for _ in range(5)]for _ in range(n)];B=[[Counter(next(pp)for k in range(10))for _ in range(next(pp))]for i in range(24)];A=np.array([[next(pp)for _ in range(N)]for _ in range(N)]);return n,Q,tt,R,B,A
n,Q,tt,R,B,A=read()
T=[i for i,v in enumerate(tt) if v];V=range(24)
h=np.array([1,6,2,5,3,2,4,5,5,2,3,4,2,6,5,1,4,3,2,5,5,1,2,6],dtype=int)
tj={t:a for a,t in enumerate(T)};Y=np.array([t for t,*_ in R]);X=np.array([[int(v in w) for v in V] for t,*w in R],dtype=np.int8);S=2-X-X@A;S=S.astype(np.int8);d=S@(np.eye(7,dtype=np.int8)[h]);ix=X@X.T;C=(ix<2)&((X@(S==0).T)==0)&(((S==0)@X.T)==0);assert not np.diag(C).any()
