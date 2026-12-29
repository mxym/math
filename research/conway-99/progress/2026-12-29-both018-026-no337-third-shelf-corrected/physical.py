"""Exact fixed-sum caps including genuine 018s; no rank-38 assumption until triple-price integration."""
from fractions import Fraction as Q
from math import comb,floor,ceil
def supportdim(h):
 # trace K_Q=28h; adj count lower eigenvalue multiplicity tested using trace-square.
 em=h*(27+h)//18
 tr=28*h
 tr2=784*h+h*(h-1)+126*em
 return max(d for d in range(h+1) if 63*d<=tr and (tr-63*d)**2 <= (h-d)*(tr2-3969*d))
def caps(r,k,o):
 h=2*r-4*o
 sp=12-2*k-o # positive odd sites; each opposite site takes ONE positive
 sn=h-sp
 neg=56-sn-o # twice the number of common negative sites
 if min(o,sp,sn,neg)<0 or neg%2 or h+k+neg//2>99:return 0
 if r<14:return 1
 if k==6 and r<18:return 1
 if k==6 and r==18:return 6 # orthogonal central differences, nonsingular Gram mod 7 in rank 38
 df=(10*r)//(98-4*r);dn=(12*r)//(128-4*r)
 if r<16:dn=0
 if k==6:df=dn=0
 if o: # exclusive opposition coordinates furnish m private pivots
  pre=max([m for m in range(1,45) if h+o*m+k+neg//2<=99 and m<=supportdim(h+o*m)] or [1])
 else:pre=100000
 if r<=17: return min(pre,1+df+dn)
 # For W=(2v_i), tr[WW^t R I_H R]=hm, R=K/63.
 b=(r-18)**2
 alpha=r*r-b+(((r-14)**2)-b)*df+(((r-16)**2)-b)*dn
 trH2=Q(784*h+h*(h-1)+126*(h*(27+h)//18),3969)
 # h²m <= 4 trH2 (alpha+mb); if denominator nonpositive this cap is unused.
 if h*h>4*trH2*b: pre=min(pre,(4*trH2*alpha)//(h*h-4*trH2*b))
 if o:return pre
 d=supportdim(h)
 b=(r-18)**2 # baseline from a short 018 pair
 return min(pre,(d*alpha)//(r*r-b*d))
worst=(0,);res={}
for r in range(7,20):
 for k in range(3,7):
  for o in range(13-2*k):
   m=caps(r,k,o);w=comb(k,3)*(21-r)*m
   worst=max(worst,(w,r,k,o,m));res[r]=max(res.get(r,0),w)
assert worst==(540,18,5,2,18)
assert [r for r in range(7,20)]==list(res)
assert caps(18,5,2)==18 and caps(19,5,2)==24
assert caps(18,6,0)==6
rho=[Q(143,10),Q(528,31),Q(1595,76)]
bins=[98406,49896,8316]
def tau(n):return 6*comb(n//6,2)+n//6*(n%6)
def fun(e,n):return max(0,(rho[e]-14)*n*n/2-10*n+tau(n))
weights={}
for l in (8,12,16,20,24,28,32,36,40,44,48,52,56):
 sm=0
 for e in range(3):
  f=lambda n:fun(e,n)-l*n
  assert f(601)>f(600) and fun(e,600)>0
  sm+=bins[e]*min(map(f,range(601)))
 weights[l]=sm
print('max weights by r:',sorted(res.items()),'worst',worst)
def count3(g):
 return max([0]+[ceil((20*l*g+s)/540)for l,s in weights.items()])
