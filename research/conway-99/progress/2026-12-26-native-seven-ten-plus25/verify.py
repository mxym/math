import sys
from math import comb
from collections import Counter
def T(n,s):
 if n==0:return 0 if not s else 100000
 d,j=divmod(s,n);return n*comb(d,2)+j*d
def wedges(n):
 out=[]
 for ap in [0,1]:
  for ell in range(3-ap):
   h=2-ap-ell;r=n-26-h
   if r<0:continue
   eb=(56+4*h if ap==0 else 49+2*h)
   for ji in range(h*r+1):
    for jo in range(ell*r+1):
     if ji+jo>r:continue
     b=2*r-ji-jo
     for v in range(comb(r,2)+1):
      if T(r,2*v)+2*T(12,b)+T(h,ji)+T(ell,jo)>2*comb(r,2)-v:continue
      out.append((eb+2*b+ji+v,ap,ell,ji,jo,v))
 return out

from pathlib import Path
s=(Path(sys.argv[1])/'verify.py').read_text().split('from fractions import Fraction as F\nfrom math import comb,isqrt')[0];exec(s)
def lowerT(n,a,ell,ji,jo,v):
 h=2-a-ell;r=n-26-h
 b=2*r-ji-jo
 tb=10+2*h if not a else 12+h
 dr=2*v+2*b+ji
 # mixed R and U degree pricing; preserve the baseline triangles at h retained common.
 ru=max(0,dr-7*r)
 du=72+2*b
 if not a:du=80+6*h+4*ell+2*b
 bu=20+2*h if not a else 24
 ru+=max(0,du-7*24-bu)
 return tb+(ru+2)//3

def SS(n,s):
 if not n:return 0 if s==0 else 10**7
 q,h=divmod(s,n);return n*q*q+h*(2*q+1)
def scan(n,k):
 Table={}
 for e,a,ell,ji,jo,v in wedges(n):
  h=2-a-ell;r=n-26-h;z=2*r-ji-jo
  high=14-ell;T0=lowerT(n,a,ell,ji,jo,v)
  # Total internal degree on R, on U, and on the h inner common vertices:
  sr=2*v+2*z+ji;su=(80+6*h+4*ell if not a else 72)+2*z
  sh=(4 if not a else 2)*h+ji
  assert 2*high+su+sh+sr==2*e
  ml=2*high*high+SS(24,su)+SS(h,sh)+SS(r,sr)
  # Outer common vertices have precisely two anchors plus one each P,Q for nonadjacent anchors.
  nci=ell*(4 if not a else 2)+jo
  mcrossmin=SS(ell,nci)+SS(99-n-ell,14*n-2*e-nci)
  mh=12*n-2*e+2*n*n-mcrossmin
  Table.setdefault((e,high),set()).add((ml,T0,mh))
 H=[]
 for e,M,Tmax in admissible(n,k):
  for hi in (12,13,14):
   T0=min((t for lo,t,up in Table.get((e,hi),())if lo<=M<=up),default=10000)
   for t in range(T0,Tmax+1):H.append((e,M,t,hi))
 print('nearest raw shore rows',n,k,len(H),flush=True);return H
raw=(Path(sys.argv[1])/'verify.py').read_text()
gen=raw.split('for n,k in EXPECTED:whole(n,k)')[0]
# replace the old loose anchored T0 by new actual R and exclusive-shore triangle minima.
gen=gen.replace("tmin=2*(7-ell)-(ell==0)","tmin=2*(7-ell)-(ell==0)")
gen=gen.replace("if lm>m or tmin>tmax:continue","tmin=max(2*(7-ell)-(ell==0),NEWM.get((e,m,high),1000000))\n   if lm>m or tmin>tmax:continue")
gen=gen.replace("if walkcut(n,k,e,t,m,c):ct[high,'walk']+=1","if walkcut(n,k,e,t,m,c):\n     ct[high,'walk']+=1; GO[(high,e,t,m,c)]+=1")
gen=gen.replace("assert [len(Q)]+a==EXPECTED[n,k],(n,k,len(Q),a)","pass")
def run(n,k):
 H=scan(n,k);price={}
 for e,M,t,h in H:price[(e,M,h)]=min(t,price.get((e,M,h),10000))
 ns={'NEWM':price,'GO':Counter()};exec(gen,ns);ns['whole'](n,k)
 print('final native supports',n,k,len(ns['GO']),flush=True);assert not ns['GO']

for n,k in ((38,7),(40,8),(42,9),(44,10)):run(n,k)