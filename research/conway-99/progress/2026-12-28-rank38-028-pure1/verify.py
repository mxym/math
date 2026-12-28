"""Exact certificate replay; standard-library Python 3.10+, a C++17 compiler."""
from itertools import permutations
from pathlib import Path
import tempfile,subprocess,os,sys,json,gzip,base64
from collections import defaultdict
R=(53,77,83,106,154,166,169,212)
def check_orbit():
 T=tuple(sum(1<<i for i,s in enumerate(R) if s>>j&1) for j in range(8))
 t0=sorted(T);r0=sorted(R);orbit=set();transpose=False
 for p in permutations(range(8)):
  out=sorted(sum(1<<p[i] for i in range(8) if s>>i&1) for s in T)
  if out==r0:transpose=True
  if out==t0:orbit.add(tuple(sorted((p[0],p[3]))))
 deficient={(i,j) for i in range(8) for j in range(i+1,8) if (R[i]&R[j]).bit_count()==1}
 assert transpose and orbit==deficient and len(orbit)==8

def grouped(lines):
 groups=defaultdict(list);fm=255<<8;gm=255<<22
 for s in lines:
  b=tuple(map(int,s.split()[1:]));assert len(b)==30
  key=tuple(v&(~gm if 8<=i<16 else ~fm if i>=22 else -1) for i,v in enumerate(b))
  groups[key].append(b)
 return groups
def sites(mask):
 while mask:
  i=mask&-mask;yield i.bit_length()-1;mask^=i
def coremasks(b,P,N):
 # Includes every eligible restriction of a new vertex; need not be sufficient.
 s=[0]+[(1<<p)|(1<<n) for p in sites(P) for n in sites(N)]
 def deficient(a,bits,other):
  return [(1<<i)|(1<<j) for i in sites(bits) for j in sites(bits) if j<i and (a[i]&a[j]&other).bit_count()==1]
 s.extend(u|v for u in deficient(b,P,N) for v in deficient(b,N,P));assert len(s)==129
 return s
def price_family(boards,q):
 b=[(1<<30)-1]*30;can=[0]*30;nonzero=[(i,j,q[1+i*(i+1)//2+j]) for i in range(30) for j in range(i+1) if q[1+i*(i+1)//2+j]]
 maxprice=-10**100
 for a in boards:
  # Only zero moments common to ALL members may be used to censor a putative column.
  for i,row in enumerate(a):
   b[i]&=row
   for j in range(i):
    if not (can[i]>>j)&1 and 2-(row>>j&1)-(row&a[j]).bit_count()>0:
     can[i]|=1<<j;can[j]|=1<<i
   if row.bit_count()<14:can[i]|=1<<i
  val=69*q[0]+sum(c*((14-a[i].bit_count()) if i==j else 2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()) for i,j,c in nonzero)
  maxprice=max(maxprice,val)
 assert maxprice<0
 fs=coremasks(b,255,255<<8);gs=coremasks(b,(63<<16)|9,255<<22)
 separate={}
 for x in gs:separate.setdefault(x&9,[]).append(x)
 minprice=10**100;ncol=0
 for f in fs:
  if f&9==9:continue
  for g in separate.get(f&9,[]):
   z=f|g
   if any(z&~can[i] for i in sites(z)):continue
   if any((z&row).bit_count()>2-(z>>i&1) for i,row in enumerate(b)):continue
   # A true column must obey common-neighbor capacity also with the partly known 30-board.
   # The uniform Gram-zero restriction above already enforces the pair capacities inside z.
   val=q[0]+sum(c for i,j,c in nonzero if (z>>i)&(z>>j)&1)
   ncol+=1;minprice=min(minprice,val)
 assert ncol and minprice>0,(ncol,minprice)
 return len(boards),ncol,minprice,-maxprice
def replay():
 d=Path(__file__).resolve().parent
 check_orbit()
 with tempfile.TemporaryDirectory() as tmp:
  exe=Path(tmp)/'enumerate'
  subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2',str(d/'enumerate.cpp'),'-o',str(exe)],check=True)
  with subprocess.Popen([str(exe)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True) as proc:
   groups=grouped(proc.stdout);err=proc.stderr.read();assert proc.wait()==0
  print('mother enumeration:',err.strip(),flush=True)
 assert len(groups)==124 and sum(map(len,groups.values()))==109186
 prices=json.loads(gzip.decompress(base64.b64decode((d/'prices.b64').read_bytes())))
 assert len(prices)==len(groups)
 nc=bc=sig=0;gc=gm=10**100
 for obj in prices:
  k=tuple(obj['key']);bs=groups.pop(k)
  assert obj['cells']==len(bs) and not obj['unpriced'];cover=[0]*len(bs)
  for path,q in obj['tree']:
   assert len(q)==466 and all(type(c)is int for c in q)
   assert all(8<=i<16 and 22<=j<30 and v in (0,1) for i,j,v in path)
   sel=[h for h,b in enumerate(bs) if all(b[i]>>j&1==v for i,j,v in path)]
   assert sel
   for h in sel:cover[h]+=1
   n,x,m1,m2=price_family([bs[h] for h in sel],q)
   nc+=1;bc+=n;sig+=x;gc=min(gc,m1);gm=min(gm,m2)
  assert min(cover)==max(cover)==1
 assert not groups and bc==109186
 print('PASS:',nc,'integer prices;',bc,'boards;',sig,'relaxed outside columns; minimum strict single/total margins:',gc,gm)
if __name__=='__main__':replay()

