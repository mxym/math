"""Exact exhaustive finite relations at actual half-distance at least 19."""
from itertools import product,combinations
from math import comb
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def C(k,n):q,r=divmod(n,k);return(k-r)*q*q+r*(q+1)**2
def part(n,k):
 if n==0:yield ()
 for j in range(1,min(n,k)+1):
  for r in part(n-j,j):yield(j,)+r
def run():
 squares={i*i%7 for i in range(7)}
 # G_k = -2I+3J. At 6 columns the nonsquare determinant rules out an exact 19 clique.
 det=lambda k:(pow(-2,k-1,7)*(-2+3*k))%7
 assert det(6)==6 and det(6)not in squares and det(4)*det(5)!=0
 Z=[x[::-1] for x in product(range(7),repeat=6) if dot(x,x)==1];assert len(Z)==16856
 A=[Z[t]for t in (0,12,43,57,3643)]
 assert all(dot(x,y)==(1 if x==y else 3)for x in A for y in A)
 for k in (4,5):
  c=[sum((3-dot(x,u))%7 for u in A[:k])for x in Z];one=[x for i,x in enumerate(Z)if c[i]==1]
  if k==4:
   triples=[t for t in combinations(one,3) if all(dot(x,y)==3 for x,y in combinations(t,2))]; key=lambda x:tuple(dot(x,u) for u in A[:k]); assert len(one)==32 and len(triples)==96 and all(len({key(x)for x in t})<3 for t in triples)
  else:
   assert len(one)==5 and all(dot(x,y)==5 for x,y in combinations(one,2))
   low=one+[x for i,x in enumerate(Z) if c[i]==2];assert len(low)==30
   D=[[dot(x,y)for y in low]for x in low]
   # A second max-five group of total cross cost 9 must have 1 cheap and 4 cost-two columns.
   Bs=[(j,)+t for j in range(5)for t in combinations(range(5,30),4)if all(D[u][v]==3 for u,v in combinations((j,)+t,2))]
   assert len(Bs)==35
   assert min(sum((3-D[u][v])%7 for u in l for v in r)for l in Bs for r in Bs)==10
 t={1:[0,1],2:[0,1,2],3:[0,1,2,3],4:[0,1,2,4,6],5:[0,1,3,5,7,9]}
 m=28;ec=(11*m*m+19*m-min(2*m*m+C(2,c)+C(24,16*m-2*c)+C(71,8*m+c)for c in range(2*m+1)))//2
 assert ec==110
 pp=list(part(m,5)); count0=0;lo=10**9;hit=[]
 for p in pp:
  cost=sum(t[k][j]for i,k in enumerate(p)for j in p[i+1:]);s=p.count(1);h=p.count(5)
  gain=min(h*(s-u)+comb(u,2)for u in range(s+1))
  # A minimum-cost 9 relation between max-five groups is triangle-free.
  g5=comb(h,2)-(h*h//4)
  if cost+gain<=ec:hit.append(p)
  lo=min(lo,cost+gain+g5)
 assert sorted(hit)==[(5,5,5,4,4,2,2,1),(5,5,5,5,4,2,1,1)] and lo==111 and lo>ec
 c=5;assert 3*c*c+2*C(12,8*c)+C(72,7*c)>11*c*c+19*c
 U=(27*4158+4*693)//6;assert U==19173
 print('PASS sphere',len(Z),'cost-one populations 32/5; 35 extremal 5-blocks; 28-field partitions',len(pp),'excess lower/upper',lo,ec,'matching residue cap',U)
if __name__=='__main__':run()
