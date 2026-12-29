from itertools import combinations
from fractions import Fraction as F
from collections import Counter
R=[[int((j-i)%7 not in(0,1,3))for j in range(7)]for i in range(7)]
o=[1]*7
dp=lambda a,b:sum(i*j for i,j in zip(a,b))
def plus(*aa):return [sum(t)for t in zip(*aa)]
def mul(a,q):return [q*x for x in a]
def mat(A,b):return list(map(lambda row:dp(row,b),A))
def tr(A):return list(zip(*A))
def ind(n,ids):return [int(i in ids) for i in range(n)]
def coef(a,b,k):
 u=sum(a)+sum(b)
 return F(2*u,7),mul(plus(mul(a,3),mat(R,b)),F(-1,7)),mul(plus(mul(b,3),mat(tr(R),a)),F(-1,7)),mul(k,F(-1,3))
def lap(c,x,y,z):
 return (13*c+2*(sum(x)+sum(y)+sum(z)),plus(mul(x,3),mul(mat(R,y),-1)),plus(mul(y,3),mul(mat(tr(R),x),-1)),mul(z,3))
def at(y,i,j,nds):
 c,a,b,k=y;return c+a[i]+b[j]+sum(k[t] for t in nds)
def check(a,b,k,aa,bb,kk,j):
 h=dp(a,aa)+dp(b,bb);v=dp(k,kk);d=dp(a,mat(R,bb))+dp(aa,mat(R,b));p,m,pp,mm=map(sum,(a,b,aa,bb));u=p+m;uu=pp+mm
 c,x,y,z=coef(aa,bb,kk)
 ma=plus([4]*(7),mul(a,-4),mul(mat(R,b),-1));mb=plus([4]*7,mul(b,-4),mul(mat(tr(R),a),-1));mk=plus([4]*15,mul(k,-4))
 value=j-h-v-(c*(28-4*u)+dp(x,ma)+dp(y,mb)+dp(z,mk))
 formula=j-8-3*h-F(7*v,3)-d+F(8*u*uu-2*(p*pp+m*mm),7)
 assert value==formula
 return formula
def main():
 norms=[F(80,7),F(12),F(40,7),F(48,7),F(12,7),F(24,7),0]
 states=[]
 for (p,m),norm in zip([(0,2),(1,1),(0,3),(1,2),(0,4),(1,3),(0,7)],norms):
  a,b=next((ind(7,A),ind(7,B))for A in combinations(range(7),p)for B in combinations(range(7),m)if not sum(R[i][j]for i in A for j in B));k=ind(15,range(3*(p+m)-6))
  assert check(a,b,k,a,b,k,22)==norm
  z=lap(*coef(a,b,k))
  for i in range(7):
   for j in range(7):
    for T in ((0,1,2),(4,7,12),(7,12,14)):
     assert at(z,i,j,T)==4-a[i]-b[j]-sum(k[v]for v in T)
  states.append((a,b,k));states.append((ind(7,[(7-i)%7 for i in range(7) if b[i]]),ind(7,[(7-i)%7 for i in range(7) if a[i]]),k[::-1]))
 for A in states:
  for B in states:assert check(*A,*B,8)==check(*B,*A,8)
 H=Counter()
 for U in combinations(range(7),4):
  t=mat(tr(R),ind(7,U));H[tuple(sorted(t))]+=1
  if min(t)==1:
   j=t.index(1);assert sum(2-R[i][j]for i in range(7)if i not in U)==3
 assert H=={(1,2,2,2,3,3,3):28,(2,2,2,2,2,2,4):7}
 assert [v for v in range(7)if any(abs(j-F(44,7)-F(7*v,3))<=F(12,7) for j in range(12))]==[0,1,2]
 assert max(l for l in range(100)if 36*l*l<=15*(2*l*l+4*l))==10
 print('PASS full normalized projection,', len(states)**2,'polarization checks, seven radii incl. endpoint, 28+7 roots, count',2*(28+70))
if __name__=='__main__':main()
