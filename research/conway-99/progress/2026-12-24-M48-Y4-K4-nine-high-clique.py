"""Exact rational replay of the two projection values and clique count."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, lcm
pairs=list(combinations(range(4),2))
def occ(b,k):return b>>k&1


def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(A,x):return [dot(r,x)for r in A]
def inv(M):
 n=len(M);A=[[F(t)for t in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  d=A[i][i];assert d>0;A[i]=[v/d for v in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    t=A[j][i];A[j]=[q-t*v for q,v in zip(A[j],A[i])]
 return [z[n:]for z in A]
def gram(e):
 T=[set(range(4))]+[set(range(4))-{j}for j in range(4)for t in range(3)]+[set(x)for x in pairs]
 A=[[0]*25 for i in range(25)]
 def put(i,j,x):A[i][j]=A[j][i]=x
 for j,h in enumerate([-9,1,2,2,2,2]+[1]*19):put(0,j,-11*h)
 put(1,1,37)
 for j in range(4):
  put(1,2+j,-10)
  for k in range(j,4):put(2+j,2+k,22 if j==k else 8)
 for i,t in enumerate(T):
  put(1,6+i,9 if i<13 else 2)
  for j in range(4):put(2+j,6+i,4-7*(j in t))
  for j in range(i,len(T)):
   if i==j:v=23
   elif t&T[j]:v=2
   else:
    U=t if 0 in t else T[j];v=2-7*occ(e,next(x for x in U if x)-1)
   put(i+6,j+6,v)
 return A

def indicator(i,a):
 m={0}|{1+3*i+k for k in range(3) if k !=a}|{13+j for j,t in enumerate(pairs) if i not in t}
 return [-22,4,*[1 if j==i else 8 for j in range(4)],*[4-7*(k in m) for k in range(19)]]
G=inv(gram(0))
def prod(v,w): return dot(v,mv(G,w))
u=indicator(0,0)
for a,expected in ((0,F(-686,9)),(1,F(-980,27))):
 w=indicator(0,a)
 D=(22-prod(u,u))*(22-prod(w,w))-(8-prod(u,w))**2
 assert D==expected,(D,expected)
 print('AA',a,D)
# Average the S_2 and S_3 unit memberships within their three real seats.
from itertools import product
v=[-22,4,8,8,1,1,4,*[4-F(7*(j>=2),3) for j in range(4) for _ in range(3)],-3,4,4,4,4,4]
assert prod(v,v)==F(407,36)
# Changing integer loads (1,1,1)->(3,0,0) has exact orthogonal cost 14.
delta=[F(0)]*25;delta[7+3*2:7+3*3]=[-14,7,7]
assert prod(v,delta)==0 and prod(delta,delta)==14
print('three same small pair:',9*prod(v,v),'+',prod(delta,delta),'>',114)
def edge(n):return max(0,ceil(F(161*n*n-630*n,420)))
assert (edge(4), edge(8), edge(13),edge(20))==(1,13,46,124)
pop=[]
for n1,n2,n4 in product(range(9),range(19),range(2)):
 if n1>=7 and n2>16 or n1>=5 and n4 or n1==6 and n2==18:continue
 pop.append((44-n1-n2-n4,n1,n2,n4))
print('minimum all-large and attainment',sorted(z for z in pop if z[0]==min(t[0] for t in pop)));assert min(z[0]for z in pop)==20
# Quantitative clique recurrence: integer degree DP for E(n) and j=3..5.
from functools import cache
@cache
def L(j,n):
 if n<j:return 0
 if j==1:return n
 if j==2:return edge(n)
 target=2*edge(n);B=[0]+[float('inf')]*target
 for _ in range(n):
  C=[float('inf')]*(target+1)
  for t in range(target+1):
   if B[t]==float('inf'):continue
   for d in range(n):
    p=min(target,t+d);C[p]=min(C[p],B[t]+L(j-1,d))
  B=C
 raw=(B[target]+j-1)//j
 return max(raw,int(j==3 and n>=8 or j==4 and n>=13 or j==5 and n>=20))
print('20 hosts: edges/triangles/4-cliques/5-cliques',*[L(j,20) for j in range(2,6)])
