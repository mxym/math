"""Exact projections of the prior 137 and 028 prices, with the new physical frame capacity."""
from fractions import Fraction as R
from math import lcm,comb
from functools import lru_cache
def integralform(xs):
 den=lcm(*(v.denominator for v in xs))
 return den,tuple(den*v.numerator//v.denominator for v in xs)
def ev(f,values,up=False):
 den,m=f;x=sum(k*v for k,v in zip(m,values));return -((-x)//den)if up else x//den
u0=integralform([R(174014,539),R(339,539),R(349,1078),R(7,44)])
u1=integralform([R(1471401221,4556167),-R(1035008,4556167),-R(865773,1301762),-R(2643,92983)])
q0=integralform([R(794288,105693),-R(1035008,105693),-R(288591,10066),-R(92983,2157),-R(881,719)])
i0=integralform([R(3264557,105693),R(2107009,105693),R(584187,10066),R(186929,2157),R(1858,719)])
i1=integralform([R(155340107,52283),R(263251,52283),-R(222855,52283),R(2*222855*343,29714*52283)])
@lru_cache(None)
def BB(a):
 if a<4:return 0
 def ok(b):
  if not b:return True
  poss=a*(a-1)//2
  if 3*b>poss-2*a+9 or 3*b>(3*a*a)//8:return False
  r=(a-2)//2
  pmin=(b+1)//2
  cmin=(b+r-1)//r
  return 9*b+pmin+4*cmin+2*int(a%3!=0)<=a*(a+1)
 return max(b for b in range(a*(a-1)//6+1) if ok(b))
@lru_cache(None)
def patterns(d):
 opts=[]
 for h in range(d//3+1): # three missing genuine
  for j in range((d-3*h)//3+1): # two missing genuine
   for x in range((d-3*h-3*j)//2+1): # total one-missing, genuine and nongenuine together
    c=3*h+3*j+2*x;M=3*h+2*j+x;a=h+j+x
    QcapB=(BB(a))
    for q in range(x+1):
     g1=x-q;g=g1+j+h
     Ucap=min(QcapB,M+q)
     opts.append((M,a,q,g,c,Ucap))
 return opts
def rows(N,f):
 y=2-2*f;budget=21700*N-14992136-25064*y
 for delta in range(budget//4753+1):
  uv=(1,691-N,y,delta)
  for U in range(ev(u0,uv,True),ev(u1,uv)+1):
   v=(1,692-N,y,U-323,delta)
   dQ=ev(q0,v);baseI=ev(i0,v,True)
   for d in range(min(delta,dQ)+1):
    rem=budget-4753*delta-588*d
    if rem<0:continue
    qmax=min(dQ-d,rem//4753)
    il=max(0,baseI+2*d,20+delta+ev(i1,(1,y,N,d),True))
    if 3*il>7*d:continue
    for M,a,q,g,c,B in patterns(d):
     if q>qmax or M>d or M<2*d-delta:continue
     hi=2*B+g+min(delta-M,2*(d-c))
     if max(g,il)<=hi:yield N,f,U,delta,d,M,a,q,g,c,B,il,hi

forms=[list(map(R,vs)) for vs in [['689075/2156', '1235/2156', '26436001992919/1028815473840', '325399/291060', '-349/1078', '-339/539', '7/44'], ['-1456454313/4556167', '31207762/4556167', '-1554572758643372580779790976344726627219430693/122390211187528286274829682182877242495165632', '-212368811/205027515', '-865773/1301762', '-1035008/4556167', '2643/92983']]]
def Trows(n,f):
 budget=21700*n-14992136-25064*(2-2*f)
 for h in range(budget//1764172+1):
  for t in range((budget-1764172*h)//188137+1):
   if h==t==0:continue
   for e in range(0,t+1,2):
    surplus=budget-1764172*h-188137*t-12887*e
    if surplus<0:continue
    # Positive surplus coefficients in both signed prices make Delta=0 most permissive.
    v=(1,t-1,h,e,2*f-6,n-695,0)
    lo,hi=(sgn*sum(a*b for a,b in zip(g,v))for g,sgn in zip(forms,(1,-1)))
    for u in range(-((-lo.numerator)//lo.denominator),hi.numerator//hi.denominator+1):
     yield (n,f,t,h,e,u)
def main():
 assert [BB(a) for a in range(4,16)]==[1,2,3,4,6,8,10,12,15,17,20,23]
 prev=(702,700,698,695,693,691,689,686,684);con=[];whole=[];audit=[]
 for f,b in enumerate(prev):
  for n in range(b,b+12):
   z=next(rows(n,f),None)
   if z:
    con.append(n);break
   a=list(Trows(n,f));audit.append((f,n,a))
   if a and len(whole)==f:whole.append(n)
  else:raise AssertionError
  if len(whole)==f:whole.append(n)
 print('Independent T=H=0 floors',con)
 for f,n,a in audit:print('T or H present opportunities',f,n,a)
 print('Four-absence floors',whole)
 assert con==[704,701,699,697,694,692,690,687,685]
 assert whole==[703,700,698,696,694,691,689,687,685]
 assert [(f,n,z[-1]) for f,n,sols in audit for z in sols]==[(0,703,317),(1,700,318),(2,698,319),(3,696,319),(5,691,321),(6,689,322)]
if __name__=='__main__':main()

