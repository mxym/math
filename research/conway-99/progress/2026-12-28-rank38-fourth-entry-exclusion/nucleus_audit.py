"""Independent brute 2^16 footprint check, with no assumed support cutoff."""
from itertools import combinations
from collections import Counter
def run(h):
 A=h['N'];P0=h['adj'];assert len(A)==16 and all(v.bit_count()==4 for v in A)
 ps=(0,2,4,7,1,3,5,6); ns=(0,4,1,5,2,6,7,3)
 assert set(ps)==set(ns)==set(range(8))
 assert all(P0(i,8+j)==P0(ns[j],8+ps[i])for i in range(8)for j in range(8))
 edgecounts=Counter()
 for p in range(8):
  for t in range(8,16):
   if not P0(p,t):continue
   U=[i for i in range(8,16)if i!=t and P0(p,i)];V=[i for i in range(8)if i!=p and P0(t,i)]
   edgecounts[sum(P0(u,v)for u in U for v in V)]+=1
 assert edgecounts=={2:16,3:16}
 P=sum(1<<i for i in (0,5,6,7,8,9,10,11));N=65535^P
 for (k,p,n),aa in h['MM'].items():
  assert len(set(p))==len(set(n))==4 and not set(p)&set(n)
  for a in aa:
   bad=[sum(1<<j for j in range(16)if i!=j and (a[i]&a[j]).bit_count()>=2-(a[i]>>j&1))for i in range(16)]
   masks=[]
   for m in range(65536):
    if (m&P).bit_count()!=(m&N).bit_count():continue
    z=m
    while z:
     i=(z&-z).bit_length()-1;z&=z-1
     if bad[i]&m or (a[i]&m).bit_count()>1:break
    else:masks.append(m)
   assert set(masks)==set(h['masktab'][a]) and Counter(m.bit_count()for m in masks)=={0:1,2:64,4:48}
 print('PASS all 32 rooted physical edges and 16 labelled nuclei, each has exactly 113 unrestricted physical zero masks.',flush=True)
