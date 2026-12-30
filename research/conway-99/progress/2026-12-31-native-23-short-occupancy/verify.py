from math import comb
from itertools import combinations as C
from functools import lru_cache
def K(n,i,w):return sum((-1)**a*comb(w,a)*comb(n-w,i-a)for a in range(max(0,i+w-n),min(w,i)+1))
def partitions(n,k):
 if not k:
  if not n:yield ()
  return
 for m in range(n//k+1):
  for r in partitions(n-k*m,k-1):yield r+(m,)
def enumerators(n,d,a):
 M=2**(n-d);W=[0,8]+list(range(12,n+1,2));mat=[[K(n,i,w)for w in W]for i in range(n+1)]
 for active in range(1,n+1):
  b=(M//2*active-12*(M-1)+4*a)//2
  if b<0:continue
  for p in partitions(b,len(W)-3):
   row=[1,a,M-1-a-sum(p),*p]
   dual=[sum(x*y for x,y in zip(t,row))for t in mat]
   if all(x>=0 and not x%M for x in dual):yield (active,row,[v//M for v in dual])

from fractions import Fraction as F
from math import ceil
def pol(n,coef):
 return {w:sum(c*K(n,i,w)for i,c in enumerate(coef))for w in [0,6,8]+list(range(12,n+1,2))}
def short(n,M,coef):
 co=[F(x)for x in coef.split()];assert min(co)>=0
 Q=pol(n,co);assert Q[8]==1 and max(v for w,v in Q.items()if w>=12)<=0
 return [ceil(M*co[0]-Q[0]-h*Q[6])for h in range(4)]
assert short(23,256,'323/1280 103/1280 23/1280 3/1280')==[54,52,50,48]
assert short(23,128,'467/1920 53/640 31/1920 1/640')==[23,21,18,16]
assert short(23,64,'11/56 11/112 1/112')==[8,7,5,3]
co=[0,F(27,53),F(17,106),F(3,106)];Q=pol(17,co)
assert all(Q[w]-F(2688,53)*(w==0)<=-1 for w in [0,8,12,14,16])
assert 32*(1+8)>2**8 and 16*15<31*8
assert [ceil(F(max(0,45-3*t-21)+max(0,45-3*t-42),3))for t in range(4)]==[9,7,6,5]
surv=[]
for m,sz in [(23,3),(24,7),(25,15)]:
 E=list(enumerators(23,16,m));assert len(E)==sz
 for active,r,dual in E:
  t=r[3]+r[5]+r[7]
  if t and t<32:continue
  if r[6]>=2:continue
  surv.append((m,active,r))
 print('PASS weight-eight',m,'raw enumerators',sz)
assert surv==[(25,23,[1,25,91,0,10,0,1,0])]
print('PASS rank<=17 h<=1 and at least 8/7 eights; rank<=16 no six, at least 25; rank<=15 at least 54.')

