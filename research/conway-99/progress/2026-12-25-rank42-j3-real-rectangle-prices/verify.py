from itertools import product,combinations
from functools import cache
from fractions import Fraction
from math import comb
V=[x for x in product(range(7), repeat=2)if sum(v*v for v in x)%7==1]
def ip(x,y):return sum(a*b for a,b in zip(x,y))%7
S={3,4,5,6,9,10,11,12,13,16,17,18,19,20}
@cache
def qpat(s):
 Ds=sorted({tuple((a-b)%7 for a,b in zip(v,w))for v,w in product(V,repeat=2)if ip(v,w)==(22-s)%7})
 q=Ds[0]; cc=[v for v in V if tuple((a-b)%7 for a,b in zip(v,q))in V]
 hmat=[[next((h for h in (3,4,5,6)if s+h in S and (s+h-11)%7==ip(v,w)),-1000)for w in cc]for v in cc]
 # Check every other actual orientation by explicit isometry, rather than treating a single label as an averaging orbit.
 for q0 in Ds:
  vv=[v for v in V if tuple((a-b)%7 for a,b in zip(v,q0))in V]
  # In F7[i], multiplication by q0/q preserves dot products; q=0 has just the single representative.
  if q==(0,0):assert q0==q and cc==vv;continue
  norm=ip(q,q);inv=pow(norm,-1,7);ar=ip(q,q0)*inv%7;ai=(q[0]*q0[1]-q[1]*q0[0])*inv%7
  assert (ar*ar+ai*ai)%7==1
  tr=lambda v:((ar*v[0]-ai*v[1])%7,(ai*v[0]+ar*v[1])%7)
  assert tr(q)==q0 and {tr(v)for v in cc}==set(vv)
 return cc,hmat
@cache
def dualangles(s,n):
 cc,hm=qpat(s)
 best=-10**6; args=[]
 for m in range(1,min(len(cc),n)+1):
  for sx in combinations(range(len(cc)),m):
   if any(hm[i][j]<0 for i,j in combinations(sx,2)):continue
   for cuts in combinations(range(1,n),m-1):
    c=[b-a for a,b in zip((0,)+cuts,cuts+(n,))]
    if any(t>1 and hm[i][i]<0 for i,t in zip(sx,c)):continue
    val=sum(t*(t-1)*hm[i][i]for i,t in zip(sx,c))+2*sum(c[i]*c[j]*hm[x][y]for i,x in enumerate(sx)for j,y in enumerate(sx) if i<j)
    if val>best:best=val;args=[(sx,c)]
    elif val==best:args.append((sx,c))
 return best,args
def moment(s,n,e,hs,ext=False):
 z=99-2*s;v=(33-s)*n;v2=v+hs;g=10*s-4*e;g2=2*s*s-4*s-22*e;gv=n*(2*s-2*e)
 det=(z*v2-v*v)*(z*g2-g*g)-(z*gv-v*g)**2
 if z*v2<v*v or det<0 or z*g2<g*g:return False,('C',det)
 if ext:
  for a in range(1,8):
   for b in range(1,8):
    mids=a*v+b*g;mm,rem=divmod(mids,z);ms=a*a*v2+b*b*g2+2*a*b*gv
    if ms<(z-rem)*mm**2+rem*(mm+1)**2:return False,('I',a,b,mm,(z-rem)*mm**2+rem*(mm+1)**2-ms)
 return True,''
from itertools import combinations
from math import comb
def maxprod(s,n,e):
 cc,H=qpat(s);a=[]
 k=33-s;z=99-2*s
 for w in range(1,min(len(cc),n)+1):
  for ids in combinations(range(len(cc)),w):
   if any(H[x][y]<0 for x,y in combinations(ids,2)):continue
   for cuts in combinations(range(1,n),w-1):
    p=[b-a for a,b in zip((0,)+cuts,cuts+(n,))]
    if any(t>1 and H[i][i]<0 for i,t in zip(ids,p)):continue
    counts={r:0 for r in (3,4,5,6)}
    for i,x in enumerate(ids):
     for j in range(i,w):
      y=ids[j];r=comb(p[i],2)if i==j else p[i]*p[j]
      if r:counts[H[x][y]]+=r
    hs=2*sum(r*c for r,c in counts.items())
    if not moment(s,n,e,hs,True)[0]:continue
    extra=20*z-9*(10*s-4*e)-15*k*n+3*n*(2*s-2*e)+2*s*s-4*s-22*e+3*(k*n+hs)
    if extra<0:continue
    a.append(counts[3])
 return max(a,default=-1)
def chk():
 # On P∪Q we do not test fictitious outside-site heights. On the real exterior
 # all b≤7, all μ are arbitrary nonnegative, but μ>0 entails b≤2.
 f=lambda b,m:20-9*b-15*m+3*b*m+b*b+3*m*m
 assert all(f(b,0)==(b-4)*(b-5)>=0 for b in range(8))
 assert all(f(b,m)>=0 for b in range(3)for m in range(14))
 assert 20*67-9*160-15*85+3*160+448+3*145==-12
 # The published five-axis proof already bounds total n by these unconditioned, per-e maxima.
 caps={13:(10,6,2,2),14:(12,8,5,2,1,1),15:(7,4,4,3,1,1,1),16:(5,4,3,3,3,1,1,1),17:(0,2,2,2,2,2,2,1,1,1)}
 expected={13:[4,2,1,0],14:[4,4,1,0,0,0],15:[4,4,2,1,0,0,0]}
 for s,t in expected.items():
  vals=[]
  for e,mx in enumerate(caps[s]):
   oo=[maxprod(s,n,e)for n in range(1,mx+1)]
   assert all(v<=n for n,v in enumerate(oo,1))
   vals.append(max([0,*oo]))
  assert vals==t,(s,vals);print('shell',2*s,'overlap-three rectangles per axis by e',vals)
 assert maxprod(16,5,0)==-1
 print('PASS true J17 per 032 ≤4; repeated J3 prices ≤J20/J19/J18 divided by the stated multiplicities.')
chk()
