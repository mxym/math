"""Exact integer census. Optional argv: five upstream census.py paths (two-pivot,702,446,leaf,Gram), then an optional F=0..8."""
import sys,hashlib
from pathlib import Path
from math import comb
from functools import lru_cache
P=Path(__file__).resolve().parent.parent
names=['native339-two-pivot-stock','native339-702-stock-exclusion','native446-cap-deficit','native339-no-three-leaf-prisms','native339-gram-interval']
args=sys.argv[1:];fs=range(9)
if args and args[-1].isdigit():fs=[int(args.pop())]
paths=[Path(s).resolve()for s in args]or[P/('2027-01-02-'+k)/'census.py'for k in names]
assert len(paths)==5
first=paths[0];assert hashlib.sha256(first.read_bytes()).hexdigest()=='2bcca9350f4fb9151c1df039e1fbc1b3144e361d095d4c3afd775217ec509cc1'
assert hashlib.sha256(first.with_name('affine.py').read_bytes()).hexdigest()=='b199577e84a632f0afacb4b3dcd3cc11fc883dd2646894491e70509b7401ff4b'
ctx={'__file__':str(first)};sys.argv=list(map(str,paths));exec(first.read_text().split('prior=[')[0],ctx)
rr,bounds,nlower,local=ctx['rr'],ctx['bounds'],ctx['nlower'],ctx['ctx']['local']
def edgecap(a):return min(comb(a,2),(a*(a+1)-2*int(a%3!=0))//3,3*a*a//8)
def ceil(x,y):return (x+y-1)//y
@lru_cache(None)
def cut(b,g):
 if not b:return True
 for l in range(2,g-1):
  for r in range(2,min(l,g-l)+1):
   t=l+r; reuse=min(2,l-1,r-1)
   p=ceil(b,3);c=ceil(b,reuse)
   if min(comb(l,2),comb(r,2))<p or 3*b+c>l*r:continue
   if 9*b+2*p+4*c+max(2*int(t%3!=0),ceil(l*l+r*r,8))<=t*(t+1):return True
 return False
def check(f,n):
 ct=[0]*6
 for row,Q,lo,hi,b in rr(n,f):
  _,_,U,Delta,d,M,a,q,g,c,*rest=row
  k=c-2*a;g3=M-a-k;g2=k-g3;g1=g-k;assert a==q+g and g==g1+g2+g3 and min(g1,g2,g3)>=0
  if b and Q<2:continue
  for I in range(lo,hi+1):
   l,r,ql,qh=bounds(n,f,U,Delta,I)
   if not ql<=Q<=qh:continue
   for K in range(l,r+1):
    if max(nlower(j,f,U,Delta,I,Q,K)for j in (4,5))>n:continue
    ct[0]+=1
    if (I-g)%2 or (K-I-d)%2:continue
    ct[1]+=1
    if 2*b>I-g:continue
    if Q<=1 and I-g>d-c-2*(Q-q)+edgecap(a)+edgecap(g2+g3):continue
    ct[2]+=1
    if b:
     assert a>=4;reuse=min(2,(a-2)//2)
     h=max(0,2-(Q-q))
     L=(0,2,5)[h]
     while 3*comb(L,2)<h*b or (h==2 and comb(L,5)<b):L+=1
     if 9*b+ceil(2*b,3)+4*ceil(b,reuse)+2*int(a%3!=0)+2*L>a*(a+1):continue
    ct[3]+=1
    if b and Q==2 and b>local(g,g1,g2,g3,0):continue
    if b*(4-min(4,q,max(0,Q-2)))>2*g1+8*g2+12*g3:continue
    ct[4]+=1
    if b and not cut(ceil(b,comb(Q,2)),a-max(0,2-(Q-q))):continue
    ct[5]+=1
    return ct
 return ct
start=[706,704,701,698,697,694,692,689,686];tmin=[709,707,704,702,700,697,695,693,690]
expected=set(Path(__file__).with_name("checked.txt").read_text().splitlines())
for f in fs:
 n=start[f]
 while n<tmin[f]:
  assert 21700*n-14992136-25064*(2-2*f)<1764172
  z=check(f,n);print('F',f,'N',n,'after preceding tests,parities,5-mate,hub,types,cut:',*z,flush=True)
  line='F %d N %d after preceding tests,parities,5-mate,hub,types,cut: '%(f,n)+' '.join(map(str,z))
  assert line in expected
  if z[-1]:break
  n+=1
 assert n==[707,705,702,699,697,695,693,690,688][f]
 print('F',f,'N lower bound',n,flush=True)
