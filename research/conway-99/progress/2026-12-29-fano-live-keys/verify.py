from itertools import combinations,product
from math import comb
from functools import lru_cache
def D(x,y):return (sum((u-v)**2 for u,v in zip(x[:3],y[:3]))+3*(x[3]-y[3])**2)%7
def C(n,s):
 assert n>0 and s>=0
 a,b=divmod(s,n);return n*comb(a,2)+a*b
def p(n,k):
 if n==0: yield ();return
 for i in range(1,min(n,k)+1):
  for q in p(n-i,i):yield (i,)+q
def score(a,b):
 assert a>=b
 return 41*b+1 if a==4 else (0,9,20,31,42,52)[a]*b
def hi(n,t):
 def val(q):
  return sum(11*comb(k,2) for k in q)+sum(score(a,b)for a,b in combinations(q,2))-q.count(5)*max(0,n-5*t)
 return max((val(q),q)for q in p(n,5))
def lo03(n):return 3*comb(n,2)+C(15,3*n)+3*C(5,3*n)+3*C(6,2*n)+C(7,n)
def lo13(n,m):
 v=[]
 for b in range(min(6,12-2*m)*n+1):
  for c in range(min(m*n,6*n-b)+1):
   a=6*n-b-c;s=12*n-b-2*c
   if 0<=a<=(m+3)*n and 0<=s<=12*n:
    v.append(4*comb(n,2)+C(m+3,a)+C(12-2*m,b)+C(m,c)+C(12,s)+C(24,b+2*c))
 return min(v)
def run():
 v=list(product(range(7),repeat=4));w=(8,11,7,3,6,9,5);assert tuple(max(j for j in range(12) if j!=10 and (-2*(j-1))%7==q)for q in range(7))==w
 P=[(0,)*4]
 for k,h in enumerate((9,20,31,42,52),1):
  assert all(D(a,b)==1 for a,b in combinations(P,2));scores={}
  for x in v:
   j=tuple(D(x,y)for y in P)
   if all(q==1 for q in j):continue
   s=sum(w[q]for q in j);scores.setdefault(s,[]).append(x)
  assert max(scores)==h
  if k==4:
   assert len(scores[h])==4 and {D(x,y)for x,y in combinations(scores[h],2)}=={2}
  if k==5:
   assert set(scores[h])==set(P)and h-1 not in scores
   assert not any(all(D(x,y)==1 for y in P)for x in v)
  print('clique',k,'strong max',h,'number of maximizers',len(scores[h]))
  if k<5:P.append(next(x for x in v if all(D(x,y)==1 for y in P)))
 assert lo03(4)==51>8*comb(4,2)
 assert lo13(5,1)==90>8*comb(5,2) and lo13(5,2)==89>8*comb(5,2)
 assert lo03(17)==1429>hi(17,3)[0]
 assert lo13(17,1)==1440>hi(17,4)[0]
 assert lo13(20,2)==2006>hi(20,4)[0]
 print('03,13M1,13M2',[(lo03(17),hi(17,3)),(lo13(17,1),hi(17,4)),(lo13(20,2),hi(20,4))])
 assert lo03(23)==2700>2699==11*comb(23,2)-2*C(5,23)
 assert lo13(21,1)==2249>2242==11*comb(21,2)-2*C(5,21)
 assert lo13(25,2)==3201>3200==11*comb(25,2)-2*C(5,25)
 print('PASS')
if __name__=='__main__':run()

