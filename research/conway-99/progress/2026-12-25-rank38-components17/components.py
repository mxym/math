from fractions import Fraction as F
from math import comb,ceil,isqrt
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cube import fb,pr
assert __debug__
def cell(s,n):q,r=divmod(s,n);return n*q*q+r*(2*q+1)
def radii():
 for t,a,c,l,cap,small in [(14,6,-3,20,145,98),(15,6,-4,24,130,88),(16,6,-4,28,100,120),(17,7,-4,32,75,54)]:
  assert min(pr.Tu(t,3),*(pr.anchor(t,k)for k in (4,5,6)))==l
  q=2*a-9*c-3*t;v=3*a+c-t;h=-2*a+c+t;n=18*t*t+19*t-2*l+50*a*a+99*c*c-44*c*a-2*t*(26*a-33*c)
  # twice the mean field; sums on P and H below each include both corner sites
  Q=2*q;V=2*v;H=2*h;P=2*V;J=2*H;xp=-4*P-4*Q-2*J;xh=-4*J-4*Q-2*P;tot=-11*Q-P-J;limit=isqrt(16*n)
  low=min(2*V*V+2*H*H+cell(z,4)+cell(xp-z,20)+cell(xh-z,20)+cell(tot-xp-xh+z,51)for z in range(-limit,limit+1));assert low==small and 2*n-F(low,2)==cap
  if t in (15,16):
   assert min(pr.Tu(t,3),pr.anchor(t,4),pr.anchor(t,5))>l+1;types=fb.six(t,l+1);assert len(types)==1 and types[0][1:]==(0,l)and min(types[0][0])==2
 print('PASS four physical center radii, including 17 cost 203−4·mean W')
def dp():
 M=32;maxe=19;tab={(0,0,0,0):0};out={};ct=[]
 for c in range(1,18):
  new={}
  for (m,a,k,j),e in tab.items():
   for n in range(1,min(M-m,maxe-e+1)+1):
    for u in range(1,min(17-a,max(1,n-1))+1):
     ee=comb(n,2)if u==1 else max(n-1,pr.Tu(n,u)+1,n-1+(n+1)//2-u)
     if e+ee>maxe:continue
     key=(m+n,a+u,k+int(n>=2 and u==1),j+int(u>=2));new[key]=min(new.get(key,20),e+ee)
  tab=new;ct.append(len(new))
  for (m,a,k,j),e in new.items():
   # Four rigorously necessary rows, each applied either to the actual components or to a hybrid w/maximum independent subsets.
   if any(t==17 and c0>=6 or t==16 and (c0>=10 or 10*c0+9*h-3>100) or t==15 and (c0>=13 or 10*c0+9*h-3>130) or t==14 and 10*c0+9*h-3>145 for t,c0,h in [(c,k+j,j),(a,k,0)]):continue
   out[m]=min(out.get(m,20),e)
 mins=[]
 for m in range(33):
  if m<=17:n=0
  else:n=max(m-18+(m>=20),min(out.get(m,20),2*m-37))
  mins.append(n);assert 3*n>=4*m-73
 assert mins[18:]==[0,1,3,4,5,7,8,9,11,12,14,15,17,18,20];assert (60+4*992)**2<4*60*73*992
 assert [ceil(F(4*b-73*4158,3))for b in (96443,97054)]==[27413,28228]
 print('PASS component DP:',sum(ct),'retained integer states across 17 stages; actual size 18..32:',mins[18:]);print('PASS 3N_m>=4m−73 for every m; seven actual N>=27413/28228.')
if __name__=='__main__':radii();dp()
