"""Complete clique counts on four explicit F7 forms; stdlib, no orbit library."""
from itertools import product
def q(x):return sum((3 if i==3 else 1)*a*a for i,a in enumerate(x))%7
def dist(x,y):return q(tuple(a-b for a,b in zip(x,y)))
U=list(product(range(7),repeat=4))
def all_counts(W,ds,maxsize):
 nbr=[]
 for i,a in enumerate(W):nbr.append(sum(1<<j for j,b in enumerate(W)if i<j and dist(a,b)in ds))
 for i,a in enumerate(W):assert i not in (j for j in range(len(W))if nbr[i]>>j&1)
 cc=[0]*(maxsize+1)
 def rec(S,m):
  cc[m]+=1
  if m==maxsize or not S:return
  while S:
   b=S&-S;S^=b;rec(S&nbr[b.bit_length()-1],m+1)
 rec((1<<len(W))-1,0)
 return cc
for k in (3,4):
 V=[x for x in U if q(x)in(3,4)]
 w=next(v for v in V if q(v)==k)
 W=[v for v in V if dist(w,v)in(3,4)]
 cc=all_counts(W,(3,4),6);assert len(W)==210 and cc[5]>0 and cc[6]==0
 print('Fano norm',k,'candidates',len(W),'clique counts',cc)
for t,cap in [(4,6),(5,8)]:
 W=[x for x in U if q(x)==(1-t*t)%7];ds={2*(1-t)%7,2*(1+t)%7}
 cc=all_counts(W,ds,cap);assert len(W)==350 and cc[cap-1]>0 and cc[cap]==0
 print('026',t,'candidates',len(W),'clique counts',cc)
print('PASS: 8 actual equi-2 Fanos at most; at most 6 Y-only or 8 V-only actual splits, not achievability in a graph.')
