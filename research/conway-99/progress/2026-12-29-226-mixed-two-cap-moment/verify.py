from itertools import product
from math import comb
import sys
if sys.flags.optimize:raise SystemExit('assertions required')
def bin_data(n,s,lo=0,hi=4):
 def rec(val,rem,wt,h):
  if val>hi:
   if rem==wt==0:yield tuple(h)
   return
  for f in range(rem+1):
   if val*f<=wt:yield from rec(val+1,rem-f,wt-val*f,h+[f])
 return [(sum(c*comb(j+lo,2) for j,c in enumerate(h)),tuple(([0]*lo)+list(h)))for h in rec(lo,n,s,[])]
pos=bin_data(6,20,2);wh=bin_data(41,60);pmin=min(q for q,h in pos);wmin=min(q for q,h in wh)
assert (pmin,wmin)==(24,19)
ans=[];extra=set();nw=set()
for k in range(4,9):
 f=bin_data(4,4+k,1,3);oth=bin_data(6,16-k)
 hdr=min(q for q,h in f)+min(q for q,h in oth)
 assert hdr>=10+k-4
 if pmin*2+wmin+2*hdr>90:continue
 ans.append(k)
 if k!=5:continue
 for (vp,php),(vq,qhp),(zz,zw) in product(pos,pos,wh):
  if vp+vq+zz+2*hdr>90:continue
  assert zw[4]==0 and zw[0]+zw[3]<=1
  extra.add(php[4]+qhp[4]);nw.add(zw[0]+zw[3])
 for cr,hr in f+oth:
  if len(hr)>4 and hr[4]:
   assert cr+(min(v for v,_ in (oth if sum(hr)==4 else f)))+hdr+pmin*2+wmin>90
assert ans==[4,5] and extra=={4,5} and nw=={0,1}
print('PASS exact bin minima positive/cap/W:',pmin,10,wmin,'global 87/90; k=4,5; s=15 has',sorted(extra),'four-contact tips')
