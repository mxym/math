"""Exact symbolic check of the fixed native-028 positive-angle budget. Standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
def conv(p,q,N):
 return [sum(p[j]*q[i-j]for j in range(i+1)if i-j<len(q)and j<len(p)) for i in range(N+1)]
@lru_cache(None)
def invrows(w):
 a,r=divmod(w,3);N=2*a;B=[]
 theta=[sum(1 for i in range(-10,11)for j in range(-10,11)if i*i+i*j+2*j*j==n)for n in range(N+1)]
 for k in range(N+1):
  j=a-k;p=[1]
  for _ in range(r):p=conv(p,theta,N)
  for i in range(1,N+1):
   e=3*a+4*j+(3*a-4*j if i%7==0 else 0)
   # generalized (1-q^i)^e
   x=[0]*(N+1);v=1
   for t in range(N//i+1):x[t*i]=v;v=v*(t-e)//(t+1)
   p=conv(p,x,N)
  B.append([0]*k+p[:N-k+1])
 rr=[]
 for i in range(N+1):
  vv=[0]*(N+1);vv[i]=1
  for j in range(i):
   for k in range(j+1):vv[k]-=B[j][i]*rr[j][k]
  rr.append(vv)
 return rr

def comb(seq):
 out=defaultdict(F)
 for mult,poly in seq:
  for k,v in poly.items():out[k]+=F(mult)*v
 return {k:v for k,v in out.items()if v}
def var(x):return {x:F(1)}
def subst(P,k,Q):
 return comb([(1,{x:v for x,v in P.items()if x!=k}),(P.get(k,0),Q)])
def power(n,dual,h):
 # Observe actual x in K' or unscaled y in 7K'^*. Signed j is positive, no absolute-value factor hidden.
 m=14*n if dual else 2*n;t='Y' if dual else 'X';N=var(('y' if dual else 'a')+str(n))
 z={j:var(f'{t}{n},{j}')for j in [1,2]}
 if dual:
  if n==2:z[4]=var('unit')
  elif n==3:z[3]=var('Y2,1')
  else:raise ValueError
 elif n==7:z.pop(2)
 Q2=comb([(2*j**2,v)for j,v in z.items()]);Q4=comb([(2*j**4,v)for j,v in z.items()])
 if h==1:return comb([(1,Q2),(-F(m,77),N)])
 return comb([(1,Q4),(-F(m,14),Q2),(F(m*m,2254),N)])
def row(h):
 w=22+2*h;R=invrows(w);nset=[7,8,10,11,12,13];sgn=(-1)**((22+w//3-w%3)//2)
 # i=13 at infinity versus j=3 at the Fricke cusp; scale-homogeneity from Y to Y/sqrt7.
 fac=sgn*F(7)**(-8+2*(13-w//3)-h)
 assert fac==(-7 if h==1 else 1)
 assert [R[13][n]for n in nset]==([4018,1512,160,42,8,1]if h==1 else [574,252,40,14,4,1])
 assert R[3][2]==(48 if h==1 else 44) and R[3][3]==1
 return comb([(R[13][n],power(n,False,h)) for n in nset]+[(-fac*R[3][n],power(n,True,h))for n in (2,3)])
def main():
 R=comb([(F(6,56),row(1)),(F(7,56),row(2))])
 # Previously proved scalar relations, also checked by the same product expansion.
 a7,a8,a10,B,C=map(var,['a7','a8','a10','a11','a12']);y=var('y2');one=var('unit')
 r=invrows(22)
 assert [r[13][i]for i in (0,7,8,10,11,12,13)]==[-329,-7,2,-7,-2,-1,1]
 assert [r[12][i]for i in (0,7,8,10,11,12)]==[1988,35,25,8,3,1]
 assert [r[11][i]for i in (0,7,8,10,11)]==[218365,406,125,7,1]
 R=subst(R,'a13',comb([(113176,one),(7,a7),(-2,a8),(7,a10),(2,B),(1,C)]))
 R=subst(R,'y3',comb([(206192,one),(406,a7),(125,a8),(7,a10),(1,B),(-39,y)]))
 R=subst(R,'a12',comb([(49,y),(46424,one),(-35,a7),(-25,a8),(-8,a10),(-3,B)]))
 expect={'X13,2':3,'X12,1':1,'X12,2':16,'X11,1':7,'X11,2':70,'X10,1':30,'X10,2':240,'X8,1':315,'X8,2':2016,'X7,1':861,'Y2,1':83,'Y2,2':200,'Y3,1':2,'Y3,2':5,'unit':-112096,'a7':-273,'a8':-90,'a10':-6,'a11':-1,'y2':-2}
 assert R==expect,(R,expect)
 print('weight-22 scalar, weight-24 quadratic and weight-26 quartic rows, signed-angle translation and complete positive budget: OK')
if __name__=='__main__':main()