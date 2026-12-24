"""Exact two-point prices for distinct-residue real 020 and 024 splits."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import floor,ceil
def dot(x,y):return (sum(a*b for a,b in zip(x[:4],y))+3*x[4]*y[4])%7
def opp(x):return tuple((-a)%7 for a in x)
def rel(x,y):return 7 if x==y else 8 if x==opp(y)else dot(x,y)
def run(Q):
 T,M,L=(13,1,F(1,3))if Q==20 else(12,2,F(1,2))
 Z=[v for v in product(range(7),repeat=5)if dot(v,v)==T%7];x=Z[0];a=[rel(x,y)for y in Z]
 di=Counter(a);assert [di[j]for j in range(9)]==([336,384,336,336,336,336,384,1,1]if Q==20 else[336,336,384,336,336,384,336,1,1])
 reps=[Z[a.index(j)]for j in range(9)];rs=[[rel(y,v)for v in Z]for y in reps]
 dims=[[7,8]]+([[1,6],[2,5],[3,4],[4,3]]if Q==20 else[[0],[2,5],[3,4]])
 tang=[0]+[di[d[0]]if d[0]==M else 0 for d in dims[1:]];num=[F(sum(di[k]for k in ids),2)for ids in dims]
 co=[t+L*n for t,n in zip(tang,num)]
 cuts=([([250,-531,250,250,250,250,-531,-6000,-6000],F(17027,86247711746592)),([104,-125,427,-354,-354,427,-125,6000,6000],F(534235,14986304523344)),([4,-1,-2,1,1,-2,-1,48,48],F(104351588315,67438370355048))]if Q==20 else[([604,-354,125,-73,-73,125,-354,-6000,-6000],F(3,89706064)),([4,1,-1,-2,-2,-1,1,48,48],F(10588,16819887))])
 for z,c in cuts:
  ker=[sum(z[i]*z[j]for i,j in zip(a,bs))for bs in rs]
  co=[v+c*sum(di[j]*ker[j]for j in ids)for v,ids in zip(co,dims)]
 if Q==24:
  c=F(329381,457684);co=[v+c*((30 if i==0 else 0)-tang[i])for i,v in enumerate(co)]
 assert co[1:]==[0]*(len(co)-1)
 b=floor(co[0]**2/(8*L));print('axis',Q,'price',co[0],'maximum boxes',b)
 return b
r=run(20);q=run(24)
print('caps',r,q)
assert (r,q)==(1591,886)
p=F(82348,2160231);C=F(843941271446,71287623);e=F(11867800,213862869)
lo=ceil(C/(p-e/24));g20,g24=2*ceil(F(lo,r)),2*ceil(F(lo,q))
n=ceil(F(113176+7*g20+g24,16));n+=n%2
assert (lo,g20,g24,n)==(330614,416,748,7304)
print('PASS: pure nonnative face forces G020>=416, G024>=748, G018>=7304.')
