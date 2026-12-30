from fractions import Fraction as F
from pathlib import Path
import json,sys,math,hashlib
p=(Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-30-first-native-018-span42')/'exact-w42g.json'
data=json.loads(p.read_text()); lam=next(F(c)for t,k,c in data['rows']if(t,k)==('i','nofull'));assert 0<lam<2428 and F(data['floor'])>645307
assert sum(1 for t,k,c in data['rows']if(t,k)==('i','nofull'))==1
tar=[(F(231,64),F(7,64)),(F(49,16),F(49,80))]
# Reconstruct both tariff hessian coefficients from one row/neighborhood.
assert F(3*7,8)+F(63,64)==tar[0][0] and F(63,64)-F(7,8)==tar[0][1]
fac=1+F(7,4)*F(12,49)
assert (F(35,8)/fac,F(7,8)/fac)==tar[1]
assert (783+63*3)/F(3969)==F(12,49)
# all rational costs for a triangle failing one requested mark.
def cost(A,B,low,total,a,b):
 assert low>a and total>b
 return min(A*(A+3*B)/(A+2*B)*(low-a)**2,(A/3+B)*(total-b)**2)
dom=0;tested=0;inc=[(60,245,False,57),(65,245,False,29),(85,300,True,19),(88,290,True,21)]
record=[1000]*len(inc)
for n in range(1959,2079):
 T=18*n;u=F(T*9,43*77);v=F(T*10,43*77)
 costs=[[(cost(A,B,v if f else u,3*v if f else 2*u+v,a,b),cost(A,B,v,3*v,a,b))for A,B in tar]for a,b,f,expect in inc]
 gm=max(1076,5166-2*n,11127-5*n,17058-8*n,-15506+8*n);gm+=gm%2
 for g in range(gm,1387,2):
  dom+=1;k=g//2-462;W=min(F(2*T*T,41*43)-672286,F(T*T,42*43)-645307+2428*max(g-1078,0))
  if W<0:continue
  for i,(a,b,f,expect)in enumerate(inc):
   if f and(g>1078 or n<2044 or n>2073):continue
   mx=154 if not f else 0
   best=0
   for ca,cv in costs[i]:
    assert 0<ca<=cv
    # pessimistically take the cheapest flawed triangles, without assuming an orbit partition beyond the 154 C-triangles.
    c=min(k,mx,W//ca);d=(W-c*ca)//cv
    best=max(best,k-c-d)
   record[i]=min(record[i],best);assert best>=expect,(n,g,i,best);tested+=1
print('integer N/g pairs',dom,'tests',tested,'proven lower bounds',record)
assert record==[57,29,19,21]
