from functools import lru_cache
from math import comb
def ceil(x,y):return (x+y-1)//y
@lru_cache(None)
def union(b,Q,q,g1,g2,g3):
 if b==0:return True
 g=g1+g2+g3
 for s in range(2,min(Q,2*b)+1): # how many different hubs are used
  for m in range(2,g+1): # genuine charged
   if comb(m,2)<b:continue
   g3a=min(g3,m);g2a=min(g2,m-g3a);g1a=m-g2a-g3a
   for u in range(q+1): # nongenuine charged
    if 4*b>2*g1a+8*g2a+12*g3a+8*u:continue
    if m+u<4:continue
    rr=min(2,(m+u-2)//2);base=9*b+ceil(2*b,3)+4*ceil(b,rr)
    if base+2*int((m+u)%3!=0)>(m+u)*(m+u+1):continue
    for v in range(max(0,s+u-Q),min(s,u)+1): # charging hubs
     assert s>=2
     n=m+u+s-v;nhost=ceil(s,2)
     if v and s==2:continue # each active hub is in every frame; cannot be charged
     if s==3 and v==3:continue
     if (s==2 or (s==3 and v>0)) and 3*b+ceil(b,rr)>(m+u)**2//4:continue
     er=max(2*(s-v),s-v+max(ceil(u,2),u-v))
     blue=m+u-v+nhost
     if base+3*er+2*blue+2*int(n%3!=0)>n*(n+1):continue
     # Actual receipt-only graph. Any charging hub may or may not be one of the two used in a specified frame.
     # Subtract hub incidences to noncharging hubs from the union only in that separate proof; no cross-ledger sum.
     if s==v: # all active hubs charged
      if base+3*ceil(u,2)+2*(m+u-v+nhost)+2*int((m+u)%3!=0)>(m+u)*(m+u+1):continue
     return True
 return None

if __name__=='__main__':
 import sys,hashlib
 from pathlib import Path
 names=['native339-pivot-surplus','native339-two-pivot-stock','native339-702-stock-exclusion','native446-cap-deficit','native339-no-three-leaf-prisms','native339-gram-interval']
 args=sys.argv[1:];fsub=[3,5,6,7]
 if args and args[-1].isdigit():fsub=[int(args.pop())]
 paths=list(map(Path,args))or[Path(__file__).resolve().parent.parent/('2027-01-02-'+k)/'census.py'for k in names]
 assert len(paths)==6
 p=paths[0].resolve();assert hashlib.sha256(p.read_bytes()).hexdigest()=='f37fc81bb5c434d31171c479d20a8721fb8d18b188714e05fc0d8f4cfffd7a13'
 src=p.read_text().split('start=')[0]
 assert src.count('    return ct')==1 and src.count('ct=[0]*6')==1
 src=src.replace('ct=[0]*6','ct=[0]*7').replace('    return ct','    if union(b,Q,q,g1,g2,g3):ct[6]+=1')
 sys.argv=list(map(str,paths));ctx={'__file__':str(p),'union':union};exec(src,ctx)
 expected={3:(699,[343,140,140,18,3,3,0]),5:(695,[867,332,279,26,13,13,0]),6:(693,[1659,492,398,75,7,7,0]),7:(690,[1025,212,138,44,6,6,0])}
 for f in fsub:
  n,Z=expected[f];C=ctx['check'](f,n);assert C==Z,(f,n,C,Z)
  print('PASS',f,n,C,flush=True)
