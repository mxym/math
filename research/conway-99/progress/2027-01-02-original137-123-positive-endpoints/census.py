"""Re-evaluate every integral T,H,E and original-028 U; use the seven prices only at T=1,H=0."""
import runpy,sys,json
from pathlib import Path
from math import floor,ceil
from fractions import Fraction as F
from hashlib import sha256
here=Path(__file__).resolve().parent
d=runpy.run_path(str(here/'prices.py'));planes=d['build']()
p=here.parent/'2027-01-02-native339-gram-interval'/'census.py'
assert sha256(p.read_bytes()).hexdigest()=='b69a69157d750bcc555c07be554d45e9b30eb843da66971b0eb46aa10ab381db'
forms=runpy.run_path(str(p))['forms']
def interval(lab,f,n,u,i,b):
 vals=[sum(x*y for x,y in zip(row,(1,f,n,u,i,b)))for l,row in planes if l==lab]
 return max(vals)
def possibilities(f,n):
 budget=21700*n-14992136-25064*(2-2*f)
 for H in range(budget//1764172+1):
  for t in range(1,(budget-1764172*H)//188137+1):
   for e in range(0,t+1,2):
    w=9*t-5*e
    for b in range(t-e+1):
     # b counts the capped (+) negative edges over edgeless-positive 123s.
     minp=t-e-b
     dd=max(51+2*bool(b)if t>e else 24,ceil(F(3*w+24*(t-e)+10*e,2)))
     h=w+max(12*(t-e)+5*e,12+bool(b)if t>e else 6)
     if budget<188137*t+1764172*H+12887*e+4753*(dd+minp)+1568*minp+294*(2*h+2*w):continue
     args=(1,t-1,H,e,2*f-6,n-695,dd)
     a,z=(sum(x*y for x,y in zip(row,args))for row in forms)
     for u in range(ceil(a),floor(-z)+1):
      if t!=1 or H:yield(t,H,e,b,u);continue
      assert e==0
      if interval('N',f,n,u,0,b)>n:continue
      lo=ceil(interval('I',f,n,u,0,b));hi=floor(-interval('mI',f,n,u,0,b))
      for i in range(max(0,lo),hi+1):
       lk=ceil(interval('K',f,n,u,i,b));rk=floor(-interval('mK',f,n,u,i,b))
       if max(lk,0)<=rk:yield (t,H,e,b,u,i,lk,rk)
seen=[]
for f in range(9):
 assert 21700*669-14992136-25064*(2-2*f)<188137
 n=next(n for n in range(670,750)if next(possibilities(f,n),None))
 seen.append(n);print(f,n,list(possibilities(f,n))[:8])
print('T>0 nine floors',seen)


assert seen==[716,714,711,708,706,704,702,699,697]
