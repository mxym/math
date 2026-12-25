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
expect={
 13:(10,6,2,2),14:(12,8,5,2,1,1),15:(7,4,4,3,1,1,1),16:(5,4,3,3,3,1,1,1),17:(0,2,2,2,2,2,2,1,1,1)}
RR={3:{(16,20),(17,19),(18,18)},4:{(18,19)},5:{(19,19)},6:{(19,20)}}
rect={(k,ij) for k,v in RR.items()for ij in v}
# Double-check the six physical residue-compatible rectangles from scratch.
got=set()
for a,b,c,d in product(V,repeat=4):
 if tuple((x+y)%7 for x,y in zip(a,b))!=tuple((x+y)%7 for x,y in zip(c,d)):continue
 for k in S:
  if ip(a,b)!=(k-11)%7 or ip(c,d)!=(k-11)%7:continue
  for u in S:
   v=33+k-u
   if v not in S:continue
   if ip(a,c)==ip(b,d)==(u-11)%7 and ip(a,d)==ip(b,c)==(v-11)%7:
    got.add((k,tuple(sorted((u,v)))))
assert got==rect
for s,mxs in expect.items():
 labels,H=qpat(s)
 for hrow in H:
  for h in hrow:
   if h>=0:assert (h,tuple(sorted((33-s,s+h))))in rect
 out=[]
 for e in range(s+1):
  nmax=0
  if e>=2*s-33: # actual intersection core has e(K)=e+33-2s>=0
   for n in range(1,14):
    hs,_=dualangles(s,n)
    if hs<0 or not moment(s,n,e,hs,True)[0]:break
    nmax=n
  out.append(nmax)
 assert out==list(mxs)+[0]*(s+1-len(mxs)),(s,out)
 print(2*s,'actual exchange edges by shore edge count e=0,...:',out)
print('PASS: all signed cases, six repeated-rectangle types and full 026/028/030/032/034 real exchange capacities 10/12/7/5/2.')
