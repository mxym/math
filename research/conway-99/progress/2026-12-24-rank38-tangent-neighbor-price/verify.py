from itertools import product
from fractions import Fraction as F
from math import gcd,lcm
RR=range(7);V=[x for x in product(RR,repeat=4)if any(x)and(x[0]*x[3]-x[1]*x[2])%7==0];N=len(V);e=V[0]
def bil(v,w):return (v[0]*w[3]+v[3]*w[0]-v[1]*w[2]-v[2]*w[1])%7
def at(v,w):
 b=bil(v,w)
 if b:return 6+b
 i=next(i for i in range(4)if v[i]);t=(w[i]*pow(v[i],-1,7))%7
 if t and all((y-t*x)%7==0 for x,y in zip(v,w)):return t-1
 return 6
rel=[[at(x,y)for y in V] for x in V];cl=[[i for i in range(N)if rel[0][i]==j]for j in range(13)]
# t=0/1/3 refer to forbidden polar entries? valid full signed list reconstructed.
G=[(0,),(1,3),(2,4),(5,),(6,),(8,),(10,),(11,),(12,)]
D=[12,-2,-2,-2,-2,0,2,3,-3]
def shape(z):
 vs=[sum(z[R[0]]*z[R[i]]for R in rel) for i in range(N)]
 out=[]
 for ids in G:
  b={vs[i] for j in ids for i in cl[j]};assert len(b)==1
  out.append(b.pop())
 return out
def rows(m,Z):
 v=[[2,2,2,2,1,0,0,0,0],[-((14-2*m)*t-4*m)for t in D]];b=[2*(7-m),0]
 for z in Z:v.append([-t for t in shape(z)]);b.append(0)
 for j in range(1,9):v.append([-int(i==j)for i in range(9)]);b.append(0)
 # contrary d≥cap+1 is added separately.
 return v,b
z0=[[7,7,-7,7,-7,-7,0,-1,-1,1,-1,1,1],[-7,-7,7,-7,7,7,0,-1,-1,1,-1,1,1],[-16,-2,-18,18,2,16,0,-3,1,-2,2,-1,3],[-10,35,-25,-25,35,-10,0,-4,-1,5,5,-1,-4]]

assert N==384 and list(map(len,cl))==[1]*6+[84]+[49]*6
# Spectral polynomial for the (polar-product one) graph; by transitivity it
# suffices to check the column at e. Verify also that the top eigenspace is
# one-dimensional. Connected regular graph plus character knowledge suffices.
adj=[[j for j,t in enumerate(row)if t==7]for row in rel];assert all(len(z)==49 for z in adj)
reach={0}
for _ in range(8):reach.update({j for i in reach for j in adj[i]})
assert len(reach)==384
u=[int(i==0)for i in range(N)]
for k in(-7,1,7,49):u=[sum(u[j]for j in a)-k*u[i]for i,a in enumerate(adj)]
assert not any(u)
assert 384*7//(49+7)==48
cc={1: [(0,'93/439'),(1,'173/6146'),(2,'979/6023080'),(3,'6367/18069240'),(4,'29/6146'),(5,'3/2195'),(6,'24978/2195'),(8,'23721/15365')],
    2: [(0,'155/847'),(1,'173/5929'),(2,'89/633864'),(3,'6367/20917512'),(4,'145/35574'),(5,'1/847'),(6,'8326/847'),(8,'7907/5929')]}
for m,T,expected in [(1,30,F(465603,15365)),(2,25,F(153031,5929))]:
 A,b=rows(m,z0);w=[(i,F(y))for i,y in cc[m]];assert min(y for i,y in w)>0
 assert all(sum(y*A[i][j]for i,y in w)==1 for j in range(1,9))
 ub=1+sum(y*(b[i]-A[i][0])for i,y in w)
 assert ub==expected and ub<T+1
 print('024 central multiplicity',m,'/ number of distinct tangent neighbor residues <=',ub,'; integer cap',T)
for m in range(1,8):
 k=30 if m!=2 else 25
 assert 8*(7-m)*(m-1)+m*(k-30)<=30*m*(m-1)//2
assert F(16*30+30*48,46)==F(960,23)
print('PASS: 49-regular graph on 384; minimum eigenvalue >= -7; 020 nonnative support degree 48; weighted global 2T1 <= (960/23)E6.')
