from pathlib import Path
from itertools import combinations
import hashlib
import runpy,sys
if not __debug__:raise RuntimeError('assertions required')
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-29-rank38-fano-actual-anchor-price'
for file,h in [('geometry.py','b146ad301a60d3668db00050f0dbaa17780b5c9b4a4bda8b8f7f7b62a650870e'),('survey.py','f76e9fc8ee81e5d6f7faf6d8e58a180aa234f8782e3db1c0824169bf6700c110')]:
 assert hashlib.sha256((P/file).read_bytes()).hexdigest()==h
s=runpy.run_path(str(P/'survey.py'));g=s['g'];full=s['full']
def ip(u,v):return (0,1,2,-4,4,-2,-1)[(sum(x*y for x,y in zip(u[5],v[6]))+u[8]*u[7]*v[7])%7]
def bad(s):return len(s)==3 and all(abs(i)==4 for i in s)and s[0]*s[1]*s[2]<0
def join(u,v):
 t=ip(u,v)
 return t and not any(bad((t,a,b))for a,b in zip(u[4],v[4]))
def hasclique(need,mask,adj):
 if need<=1:return mask.bit_count()>=need
 if mask.bit_count()<need:return False
 rest=mask;order=[];d=0
 while rest:
  d+=1;m=rest
  while m:
   j=m&-m;i=j.bit_length()-1;m-=j;rest-=j;m&=~adj[i];order.append((j,i,d))
 if d<need:return False
 for j,i,d in reversed(order):
  if d<need:break
  if hasclique(need-1,mask&adj[i],adj):return True
  mask-=j
 return False

def one(t,a,b):return t*a*b<0 and sorted((abs(t),abs(a),abs(b)))==[2,2,4]
def tau(n,k):
 a,r=divmod(n,k);return k*a*(a-1)//2+r*a
Fs=[27]; Bmax=32
allseeds=[(n,i)for n in(6,7)for i,r in g['anchors'](n)]
assert allseeds==[(6,i)for i in(0,1,19,20,21,55,58,183,185,220,1023)]+[(7,i)for i in(1,659,1781,5871)]
counts=[]
for n,seed in allseeds:
 X=full(seed,n);zs=[u for u in X if u[0]==0];ys=[u for u in X if u[0]==1]
 keep=[];ncase=nz=0
 zzt=[[ip(u,v)for v in zs]for u in zs];yzt=[[ip(y,z)for z in zs]for y in ys];yyt=[[ip(u,v)for v in ys]for u in ys]
 for mask in range(1<<len(zs)):
  ix=[i for i in range(len(zs))if mask>>i&1];N=n+len(ix);zp=list(combinations(ix,2));zt=list(combinations(ix,3))
  if any(not join(zs[i],zs[j])for i,j in zp)or any(bad((zzt[i][j],zzt[i][k],zzt[j][k]))for i,j,k in zt):continue
  e=sum(abs(zzt[i][j])==1 for i,j in zp);h=sum(zs[i][2]for i in ix)+sum(abs(zzt[i][j])==4 for i,j in zp)
  d0=max(0,(18*h-9*e-N*(36-N)+35)//36)
  internal=e+2*d0+sum(one(zzt[i][j],x,y)for i,j in zp for x,y in zip(zs[i][4],zs[j][4]))+sum(one(zzt[i][j],zzt[i][k],zzt[j][k])for i,j,k in zt)
  cases=[(f,f-N,y,f-N-y) for f in Fs for y in range(f-N+1) if internal+y+2*(f-N-y)+tau(f-N,10)<=Bmax and y<=len(ys)]
  if not cases:continue
  nz+=1;good=0
  for i,y in enumerate(ys):
   if any(not join(y,zs[j])or abs(yzt[i][j])==1 or any(one(yzt[i][j],a,b)for a,b in zip(y[4],zs[j][4]))for j in ix):continue
   if any(one(zzt[j][k],yzt[i][j],yzt[i][k])or bad((zzt[j][k],yzt[i][j],yzt[i][k]))for j,k in zp):continue
   good|=1<<i
  tab=[0]*len(ys);ad=[0]*len(ys)
  for i in range(len(ys)):
   if not(good>>i&1):continue
   for j in range(i):
    if not(good>>j&1):continue
    t=yyt[i][j]
    if not t or not join(ys[i],ys[j])or any(one(t,x,y)for x,y in zip(ys[i][4],ys[j][4]))or any(one(t,yzt[i][k],yzt[j][k])or bad((t,yzt[i][k],yzt[j][k]))for k in ix):continue
    tab[i]|=1<<j;tab[j]|=1<<i
    if abs(t)!=1:ad[i]|=1<<j;ad[j]|=1<<i
  for f,m,y,w in cases:
   ncase+=1
   extra=Bmax-internal-y-2*w
   k1=y-(extra-tau(m,10));k2=y-(extra-tau(w,10))
   if hasclique(k1,good,tab) and hasclique(k2,good,ad):keep.append((f,mask,y,w))
 counts.append((nz,ncase));print(n,seed,'viable zero masks',nz,'integer tiers',ncase,'retained',len(keep),flush=True);assert not keep
print('PASS',len(counts),'seeds;',sum(v[0]for v in counts),'zero masks;',sum(v[1]for v in counts),'branch cells;',0,'remain')
