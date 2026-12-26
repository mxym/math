from math import comb
from collections import Counter

def balanced(k,degree_sum,par):
 if not k:return 0 if not degree_sum else 10**7
 if degree_sum<par*k or degree_sum>k*(12+par) or (degree_sum-par*k)%2:return 10**7
 q,b=divmod((degree_sum-par*k)//2,k)
 return (k-b)*(par+2*q)**2+b*(par+2*q+2)**2

def adjacent29():
 # 29 disjoint paired adjacent orbits; their quotient degree is no more than 13.
 n=29;k=14;s1=20*n;c=Counter();loose=[]
 for m in range(13*n//2+1):
  c['m']+=1;s2=4*n*n+396*n+90*m
  if s1*s1>k*s2 or s2>63*s1:continue
  c['m2']+=1
  # 14 eigenvalues in [0,63], with zeros appended; Cauchy for the weights 63-lambda.
  s3cap=63*s2-( (63*s1-s2)**2+63*k-s1-1)//(63*k-s1)
  q,b=divmod(2*m,n);sdeg_min=(n-b)*q*q+b*(q+1)**2
  for t in range(m//3+1):
   c['triangle']+=1
   def s3(sd):return 7776*n+54*(90*m+4*n*n)+486*sd-216*n*m+8*n**3-4374*t
   if s3(sdeg_min)>s3cap:continue
   c['beforepar']+=1;loose.append((m,t))
   mx=min(n,2*(m-3*t))
   mind=min(balanced(o,s,1)+balanced(n-o,2*m-s,0) for o in range(0,mx+1,2) for s in range(o,13*o+1,2))
   if s3(mind)>s3cap:continue
   c['survivors']+=1
 print('29 paired edges:',dict(c),'pre-parity',loose)
 assert c['survivors']==0 and c['beforepar']>0

def outside64():
 # c = all transpositions, a = adjacent transpositions, f0 = fixed points.
 possible=[]
 for c in range(33):
  f0=64-2*c
  for a in range(0,min(28,c)+1):
   x=28*64-27*c-9*a
   if x>14*63:continue
   CSlo=max(0,2*c-a-7*f0-4*((c-a)//2))
   # 2*(63^2 times the even-sector leaking mass)
   dp2min=2*35*64+45*(14*35-2*120)+162*CSlo
   gap=14*(126*x-dp2min)-2*x*x
   if gap>=0:possible.append((c,a,f0,CSlo,x,gap))
 assert possible==[(30,28,4,0,730,1700)]
 rows=[]
 for e in range(121):
  for t in range(0,min(14*4,490-2*e)+1,2):
   for cs in range(33):
    dp2=2*35*64+45*(490-2*e)+81*t+162*cs
    if 2*730**2<=14*(126*730-dp2):rows.append((e,t,cs))
 assert rows==[(119,0,0),(120,0,0)]
 print('64-orbit odd/even split:',possible,'exact residual',rows)
 print('PASS: every 64-point induced involution has at least 15 independent even native directions')
if __name__=='__main__':adjacent29();outside64()
