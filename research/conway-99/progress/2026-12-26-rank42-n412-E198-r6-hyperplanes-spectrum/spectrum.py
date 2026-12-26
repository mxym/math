def psd(a):
# rational-free recursive PSD test, scaling the Schur complement by positive diagonal.
 while a:
  ix=next((i for i,row in enumerate(a)if row[i]>0),None)
  if ix is None:return all(x==0 for row in a for x in row)
  v=a[ix];d=v[ix];I=[i for i in range(len(a))if i!=ix]
  a=[[d*a[i][j]-v[i]*v[j]for j in I]for i in I]
  if any(row[i]<0 for i,row in enumerate(a)):return False
 return True


from math import comb,isqrt
from collections import Counter
def divs(m):
 for k in range(1,isqrt(m)+1):
  if m%k==0:
   yield k
   if k*k!=m:yield m//k
def pmul(a,b):
 x=[0]*(len(a)+len(b)-1)
 for i,s in enumerate(a):
  for j,t in enumerate(b):x[i+j]+=s*t
 return x

from math import isqrt,prod,ceil
from functools import cache
from collections import Counter
import json,base64,gzip,time
T=492
def herm6(f):
 S=[6]
 for j in range(1,11):
  if j<=6:S.append(-sum(f[i]*S[j-i]for i in range(1,j))-j*f[j])
  else:S.append(-sum(f[i]*S[j-i]for i in range(1,7)))
 return [[S[i+j]for j in range(6)]for i in range(6)]
def signs6(h,p,c,d,e,t):
 f=[t,d,p,1];g=[e,c,h];a=pmul(f,f);b=[0]+pmul(g,g)
 for i,v in enumerate(b):a[i]-=v
 out=[sum(a[j]*comb(j,i)*49**(j-i)for j in range(i,7))for i in range(7)]
 s=[t for t in out if t];return sum(j*k<0 for j,k in zip(s,s[1:]))
@cache
def coeffb(k,l):
 q=6-k;s=next(s for s in range(49*q+1)if ((49*q-s)**q*(198+49*q-s)**k)<q**q*k**k*18809049*abs(l))
 # All small squares add to less than s. Maclaurin plus Cauchy bounds for every elementary symmetric sum.
 def eb(i,factor):
  # upper rational in units 1/1000 for each term
  num=0
  for a in range(k+1):
   b=i-a
   if not 0<=b<=q:continue
   num+=comb(k,a)*comb(q,b)*(isqrt(1000000*492**a*s**b//(k**a*q**b))+1)
  return num//(1000*factor)
 return [s,eb(3,7),eb(4,49),eb(5,343),eb(6,2401)]
def phen(J,ct,out):
 D=J*2401
 for k,lr in [(1,-1),(2,3),(2,4)]:
  q=6-k;m=J*lr;ell=lr*2401
  if 49**q*(198+49*q)**k<k**k*D*abs(ell):continue
  s,C,D4,E5,T6=coeffb(k,ell)
  for d0 in divs(abs(m)):
   for X in (d0,-d0):
    Y=m//X;w=X+Y;v=X-Y
    if w%2 or v%4:continue
    v//=2;w//=2
    for h in range(-54,55):
     if (h+44)%14:continue
     p=(h*h-492)//2
     rem=(-1-h-p)%49
     assert rem%7==0
     c7=rem//7
     if c7%2:c7+=7
     ebase=(-v-7*h-c7)%14
     assert ebase%2==0
     for tn in range(-T6,T6+1):
      dn=w-49-p-tn
      if abs(dn)>D4:continue
      for en in range(-E5+(ebase+E5)%14,E5+1,14):
       cn=-v-7*h-en
       if abs(cn)>C:continue
       c,d,e,t=7*cn,49*dn,343*en,2401*tn
       f=[1,-h,p,-c,d,-e,t];ct['arith']+=1
       # fast necessary S4 lower from positive/negative split, Cauchy on top-k beta_i². S4 >= (492-s)^2/k.
       S3=h*(492-p)+3*c;S4=h*S3-p*492+c*h-4*d
       if S4<0 or k*S4<(492-s)**2:continue
       H=herm6(f)
       if not psd(H):continue
       ct['real']+=1
       if signs6(h,p,c,d,e,t)!=k:continue
       ct['sig']+=1;out.append([D,ell,k,h,p,c,d,e,t])
def run():
 ct=Counter();out=[];t0=time.monotonic()
 for j in range(18809049//2401,52118507//2401+1):
  if 2401*j<18809049 or j%4 not in(0,3):continue
  phen(j,ct,out)
 print('198sx',dict(ct),len(out),len(set(r[0]for r in out)),round(time.monotonic()-t0),flush=True)
 a=[r for r in out if r[0]>=26245543]
 assert(len(out),len({r[0]for r in out}),max(r[0]for r in out),len(a),len({r[0]for r in a}))==(1141,460,36675275,90,52)
 assert all(r[-1]==0 for r in a)
 print('PASS 1141/460 full necessary native sextic spectra, 90/52 on 33 sites all with zero')
run()
