from fractions import Fraction as F
from itertools import combinations_with_replacement
from functools import lru_cache
from pathlib import Path
import json,sys
@lru_cache(None)
def ge(h,z,a,b,m):
 if h<1:return F(1)
 if h==1:return z
 return ((2*h+m-4)*z*ge(h-1,z,a,b,m)-(h-1)*a*b*ge(h-2,z,a,b,m))/(h+m-3)
def ck(o):
 n,d,top=o['n'],o['d'],o['rmax']; assert 7<=d<=top==33
 rr=tuple(range(d,top+1)); aa=lambda r:1-F(4*r,87)
 keys=[(r,s,t)for r,s,t in combinations_with_replacement(rr,3)if r+s+t<=86 and 30+2*(r+s-t)>=26 and 1+2*aa(r)*aa(s)*aa(t)>=aa(r)**2+aa(s)**2+aa(t)**2]
 ix={k:i+len(rr)for i,k in enumerate(keys)};ls=len(rr)+len(keys); vec=[F(0)]*ls; c=F(0)
 eq=list(map(F,o['eq']));assert len(eq)==1+len(rr)
 c=eq[0]*(n-1)
 for i,r in enumerate(rr):
  vec[i]=eq[0]+eq[1+i]*(2-n)
  for s in rr:
   for t in rr:
    key=tuple(sorted((r,s,t)))
    if key in ix:vec[ix[key]]+=eq[1+i]
 for desc,ww in o['q']:
  w=F(ww);assert w>0
  if isinstance(desc,int):
   h=desc+1;assert 1<=h<=13
   c+=w
   for i,r in enumerate(rr):vec[i]-=w*ge(h,aa(r),F(1),F(1),43)
  else:
   h,co=desc; assert 0<=h<=8 and all(type(v)==int for v in co)
   off=int(h==0);assert len(co)==len(rr)+off
   if off:c+=w*co[0]**2
   for i,r in enumerate(rr):
    ar=1-aa(r)**2
    vec[i]-=w*(co[off+i]**2*ar**h+(2*co[0]*co[off+i]if off else 0))
    for j,s in enumerate(rr):
     bs=1-aa(s)**2
     for t in rr:
      key=tuple(sorted((r,s,t)))
      if key in ix:
       b=aa(t)-aa(r)*aa(s)
       vec[ix[key]]-=w*co[off+i]*co[off+j]*ge(h,b,ar,bs,42)
 assert (n,d,top,len(keys),len(o['q']))==(130,21,33,353,29)
 print('exact price:',n,d,len(keys),len(o['q']),'minimum coefficient',min(vec),'constant',c)
 assert min(vec)>0 and c<0
if __name__=='__main__':
 ck(json.loads(Path(__file__).with_name('proof.json').read_text()))
 upper=99*129//4
 assert upper==3192 and [(g-upper+1)//2 for g in (15571,15577)]==[6190,6193]
 assert [(i-99*129+7)//8 for i in (12824,12836)]==[7,9]
 print('PASS: local cap 129; disjoint matches 6190/6193, isolated 7/9')
