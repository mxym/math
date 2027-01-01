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
def patterns(d):
 opts=[]
 for h in range(d//3+1): # three missing genuine
  for j in range((d-3*h)//3+1): # two missing genuine
   for x in range((d-3*h-3*j)//2+1): # total one-missing, genuine and nongenuine together
    c=3*h+3*j+2*x;M=3*h+2*j+x;a=h+j+x
    QcapB=(comb(a-1,2)//3 if a>=4 else 0)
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
if __name__=='__main__':
 old=[699,697,695,693,690,688,685,683,681]
 out=[];without=[];skipped=[]
 for f,n0 in enumerate(old):
  for n in range(n0,n0+12):
   found=next(rows(n,f),None)
   if found is not None:
    print('FIRST NECESSARY T=H=0 TUPLE',found,flush=True);out.append(n);break
   budget=21700*n-14992136-25064*(2-2*f)
   if budget<188137: without.append((f,n))
   else:skipped.append((f,n,budget))
  else:raise AssertionError
 print('T=H=0 bounds',out)
 print('unconditional four-absence new cells',len(without),without)
 print('T=H=0 only cells',skipped)


 assert out==[703,700,698,696,694,691,689,686,684]
 assert skipped==[(0,702,191136),(3,695,189620),(4,693,196348)] and len(without)==27
