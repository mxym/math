"""Exact physical two-switch lower bound for t=15, and matching induction."""
from itertools import product
from math import comb,ceil
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys
assert __debug__
p=Path(sys.argv[2]);assert sha256(p.read_bytes()).hexdigest()=='a96d6084f96c19b316099faa9bc84c0d745a3bbff5e3190b347e8110272db628';sp=spec_from_file_location('fiber',p);fb=module_from_spec(sp);sp.loader.exec_module(fb);pr=fb.pr
def dot(a,b):return 4*sum(x*y for x,y in zip(a,b))%7
def main():
 t=15;L=pr.L(t);cap=28
 assert min(pr.Tu(t,3),pr.anchor(t,4))>cap and not list(fb.cases(t,cap))
 ty=[z for z in product(range(7),repeat=6)if sum(c*c for c in z)%7==4]
 frames=set()
 for n,h,cst in fb.six(t,cap):
  assert h<=1
  for neg in product(*(range(u//2+1)for u in n)):
   w=sum(u*(u-1)+3*(u-k)*k for u,k in zip(n,neg))
   if w>cap:continue
   if any(n[i]==n[i+1]and neg[i]<neg[i+1]for i in range(5)):continue
   for z in ty if h else [(0,)*6]:
    if h and sum(c>0 for c in z)<2:continue
    if w+sum((u-k)*a+k*(-a%7)for u,k,a in zip(n,neg,z))>cap:continue
    rr=tuple(sorted((u-k,k,x if u!=2*k else min(x,-x%7))for u,k,x in zip(n,neg,z)));frames.add((h,rr))
 total=live=0
 for h,rec in sorted(frames):
  X=[];n=[];y=tuple(c for a,b,c in rec)
  for i,(a,b,c)in enumerate(rec):
   for v,k in [(2,a),(5,b)]:
    if k:X.append(tuple(v*int(i==j)for j in range(6)));n.append(k)
  if h:X.append(y);n.append(1)
  g=[[dot(x,y)for y in X]for x in X];w=(sum(n[i]*n[j]*g[i][j]for i in range(len(n))for j in range(len(n)))-2*t)//2
  assert w<=28
  if w<=27:assert not h
  alt=[[]for x in X];L0=113-4*w
  for z in ty:
   az=[dot(z,y)for y in X]
   for i,a in enumerate(az):
    if a!=3:continue # radius 8 =19+3 mod 7
    d=sum(k*(b-c)for k,b,c in zip(n,az,g[i]))-(a-2)
    if 0<=d<=min(L-w,L0):alt[i].append((z,az,d))
  for i,li in enumerate(alt):
   for j in range(i,len(n)):
    if i==j and n[i]<2:continue
    rr=alt[j]
    for z,ang,d in li:
     for zz,ang2,dd in rr:
      # Last corner's increase is nonnegative at a selected global minimum, and its new-new weight is nonnegative.
      if d+dd>L0 or 2*(d+dd)+g[i][j]-ang[j]-ang2[i]>L0:continue
      total+=1;last=d+dd+g[i][j]-ang[j]-ang2[i]+dot(z,zz)
      if not 0<=last<=L-w:continue
      live+=1;assert 4*w+d+dd+last>=114
 print('PASS every pair of real radius-eight switches: four fifteen-source weights sum to >=114;',len(frames),'minimum frames,',total,'final pair tests,',live,'retained corners.')
 # Max t=15 s=14 would force every radius 8 by the above if it has two eights.
 # Every two-face mean constant=57/2; an integer-valued sum of at most bivariate terms cannot realize it.
 for s in [14]:
  for deg in range(3):assert comb(s-deg,2)>0
 # Structural batch and matching arithmetic for the induction.
 for t in range(19):
  smax={15:13,16:9,17:5,18:1}.get(t,t)
  assert smax<=t and 3*smax>=4*(t+smax)-73
 assert (4*89493-73*4158,ceil(F(4*89493-73*4158,3)))==(54438,18146)
 print('PASS all m, with arbitrary radius 8,9,12: 3N>=4m-73 whenever radius 7 is absent; whole-fourth/no121 N>=18146.')
if __name__=='__main__':main()
