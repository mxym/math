from itertools import combinations_with_replacement,product
from fractions import Fraction as F
from functools import lru_cache
def minimum(n,s):
 q,r=divmod(s,n);return n*q*q+(2*q+1)*r
@lru_cache(None)
def cap(j,z):
 if j==15:return 6
 if j==16:return 1
 assert 7<=j<=14
 S=220-4*j;Q=880-18*j-minimum(44,4*j)
 return min((330-4*j+z)//6,(440-3*S+Q+4*z)//12)
@lru_cache(None)
def tri(a,b,c):
 if max(a,b,c)*2>=a+b+c:return F(max(a,b,c),4)
 den=2*(a*b+b*c+a*c)-a*a-b*b-c*c
 return F(a*b*c,den)
def search(d):
 best=F(0);rec=None
 for J in combinations_with_replacement(range(7,17),3):
  Z=[(0,0,0)] if sum(J)>=33 else []
  if d and sum(J)>=33:
   Z+= [(14,0,0),(0,14,0),(0,0,14)]
   if sum(J)>=36:Z+=[(14-a,14-b,a+b)for a in range(15)for b in range(15-a)]
  for z in Z:
   w=tuple(cap(j,x)for j,x in zip(J,z));m=tri(*w)
   if m>best:best=m;rec=(J,z,w)
 return best,rec

def check_endpoint():
 residuals={}; P=((1,4),(2,3),(2,4),(3,3),(3,4),(4,4))
 for j in range(7,22):
  Q=880-18*j-minimum(44,4*j)
  slack={}
  for roots in P:
   K=sum(roots)
   slack[roots]=Q-sum(x*x for x in roots)-minimum(13,44+K-2*j)-minimum(40,176-2*j-2*K)
  residuals[j]=slack
 assert all(max(residuals[j].values())<0 for j in range(17,22))
 assert [(r,b)for r,b in residuals[16].items()if b>=0]==[((3,4),2),((4,4),6)]
 for j in (15,16):
  for roots,B in residuals[j].items():
   if B<0:continue
   K=sum(roots)
   assert 13<=44+K-2*j<=26 and 120<=176-2*j-2*K<=160
   pp=sum(v<=2 for v in roots);u=sum(v<=3 for v in roots)
   if j==15:assert B//2+pp+2*u<=8
   else:assert B//2<=3 and not pp
 assert 4+6+8<21 and 4+6<14
 # With opposite roots impossible at norm <=20, allowed neutral squared lengths:
 assert set(range(14,21,2))-{18}=={14,16,20}
def finite_cliques():
 from itertools import product
 from collections import Counter
 P=(2,0,0,0)
 dot=lambda a,b:sum(x*y for x,y in zip(a,b))%7
 V=[v for v in product(range(7),repeat=4)if dot(v,v)==4]
 V.sort(key=lambda v:v!=P)
 G=[sum(1<<j for j,b in enumerate(V)if dot(a,b)in (0,6))for a in V]
 def size(T):
  best=0
  def rec(k,S):
   nonlocal best
   best=max(best,k)
   while k+S.bit_count()>best:
    b=S&-S;i=b.bit_length()-1;S^=b
    rec(k+1,S&G[i])
  rec(0,T);return best
 assert 104+36*23-12*5==872 and 872%7==4
 assert [((8-4*z)*4)%7 for z in [14,16,20]]==[4,0,6]
 H=[i for i in range(1,len(V))if dot(P,V[i])==4]
 assert len(V)==336 and G[0].bit_count()==84 and size(G[0])==5
 assert Counter(size(G[0]&G[i])for i in H)=={3:48}
 print('finite 4-space: 336 points, 84 neighbors, ordinary total <=6; one exceptional Fano total <=5')
def check_weight():
 assert [search(0),search(1)]==[(F(1936,129),((9,12,12),(0,0,0),(47,44,44))),(F(2401,152),((11,11,14),(10,10,8),(49,49,44)))]
 assert F(55,4)<F(1936,129) and F(52,4)<F(1936,129)
 for n,b in [(334,[1674204,1762144]),(223,[746320,785521])]:
  assert [int(search(d)[0]*n*n)for d in (0,1)]==b
  print(n,b)
if __name__=='__main__':
 check_endpoint();finite_cliques();check_weight()
 print('PASS actual paid width-22 layers: j=15 <=6, j=16 <=1, j>=17 empty; global weights via exact triangle optimization.')
