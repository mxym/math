from pathlib import Path
from itertools import combinations
import sys
N=59; sig=[0,1,2,3,8,9];allv=(1<<N)-1
def get(b):
 z=[list(map(int,l.split()))for l in Path('board%02d'%b).read_text().splitlines()]
 return z[0],z[1],z[2],z[3:]
def it(m):
 while m:x=m&-m;yield x.bit_length()-1;m-=x
def solve(b):
 meta,yes,no,F=get(b)
 chg=1
 def fix(i,j,val):
  nonlocal chg
  if i==j and val:raise ValueError
  if val and no[i]>>j&1 or not val and yes[i]>>j&1:raise ValueError
  a=yes if val else no
  if a[i]>>j&1:return
  a[i]|=1<<j;a[j]|=1<<i;chg+=1
 def bound(i,ms,lo,hi):
  y=(yes[i]&ms).bit_count();u=ms&~(yes[i]|no[i]);t=u.bit_count()
  if y>hi or y+t<lo:raise ValueError
  if y==hi or y+t==lo:
   for j in it(u):fix(i,j,y!=hi)
 def mom(i,field,q):
  p,n=[sum(1<<j for j,x in enumerate(field)if x==s)for s in (1,-1)];target=-4*field[i]-2*q
  left=(p&yes[i]).bit_count();right=(p&~no[i]).bit_count();nl=(n&yes[i]).bit_count();nh=(n&~no[i]).bit_count()
  if q:
   if field[i]==1: left=max(left,1 if any(yes[i]>>j&1 for j in it(p)) else 0);right=min(right,1)
   if field[i]==-1:right=min(right,4)
   if field[i]==0:right=min(right,2)
  bound(i,p,max(left,nl+target),min(right,nh+target));bound(i,n,max(nl,left-target),min(nh,right-target))
 try:
  while chg:
   chg=0
   for i in range(N):
    for j in range(i):
     u=yes[i]&yes[j];t=u.bit_count()
     if t>2:raise ValueError
     if t==2:fix(i,j,False)
     hi=2-int(yes[i]>>j&1);lo=hi if j in sig else 0
     bound(i,yes[j],lo,hi)
     bound(j,yes[i],hi if i in sig else 0,hi)
    bound(i,allv,0,14)
    for k,f in enumerate(F):mom(i,f,int(k<8))
 except ValueError:return 'geom'
 Path("prop%02d"%b).write_text(" ".join(map(str,yes))+"\n"+" ".join(map(str,no))+"\n")
 return "prop"
if __name__=="__main__":
 for b in map(int,sys.argv[1:]):assert solve(b)=="prop"
