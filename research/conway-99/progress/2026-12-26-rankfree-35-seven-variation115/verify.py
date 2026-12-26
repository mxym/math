from pathlib import Path
import sys
from functools import cache
from collections import Counter
from math import comb
@cache
def hist(n,e,m,T):
 z=[];dmax=min(14,7+T)
 def rec(i,left,s,s2,sp,v):
  if i==dmax+1:
   if left==s==s2==0:z.append(tuple(v))
   return
  for j in range(left+1):
   ss=s-j*i;ss2=s2-j*i*i;ll=left-j;pp=sp+j*max(0,i-7)
   if pp>3*T or ss<ll*(i+1) or ss>ll*dmax or ss2<ll*(i+1)**2 or ss2>ll*dmax**2 or ss*ss>ll*ss2:continue
   # integer lower/upper hull given degree interval [i+1,dmax]
   if ll:
    q,r=divmod(ss,ll)
    if ss2<(ll-r)*q*q+r*(q+1)**2 or ss2>(dmax+i+1)*ss-ll*(i+1)*dmax:continue
   rec(i+1,ll,ss,ss2,pp,v+[j])
 rec(0,n,2*e,m,0,[]);return z
def lb_cut(n,e,U,sd):
 D=n*n-9*(2*e-3*n);w=sd-3*U
 assert D>0
 return max(0,-((-((9*w-U*U)*D+(9*w-n*U)**2))//(9*D)))
def cutbound(e,t,m,c,h):
 m0=(m-2*e-6*t)//2-4*c;tot=0
 for d in range(1,len(h)):
  U=sum(h[d:]);dS=sum(i*k for i,k in enumerate(h)if i>=d);q=lb_cut(35,e,U,dS)
  # established parity c_U ≡ dS mod 2.
  tot+=q+((dS-q)%2)
 return tot,2*m0

def main():
 raw=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
 ct=[];bests=[]
 for t in range(6):
  e=114+t
  raw1=raw.replace('for e in range(n*(27+n)//18+1):',f'for e in [{e}]:');assert raw1!=raw
  z={};exec(raw1,z)
  rows=[(ee,m,c)for ee,m,c,r in z['both'](35,7,t,64) if z['walkcut'](35,7,ee,t,m,c)]
  n=0;gap=99999
  for ee,m,c in rows:
   assert e==ee
   for h in hist(35,e,m,t):
    l,b=cutbound(e,t,m,c,h);assert l>b
    n+=1;gap=min(gap,l-b)
  ct.append((len(rows),n));bests.append(gap)
 assert ct==[(19,119),(30,741),(40,2756),(44,3599),(37,1261),(21,144)] and bests==[40,36,28,26,14,8]
 print('rank-free e-T=114: all walk rows -> all degree histograms',ct)
 print('minimum integer threshold-mixing gap by T',bests)
 print('PASS any 35-site seven-mode support has 115+T <= e <=119')
if __name__=='__main__':main()