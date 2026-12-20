from anchor_verify import read
from collections import defaultdict,Counter
from binary_planes import thin
L,R=read('pair-11.txt')
def masks(A):
 d,W,D,T,G=A
 for t in T:
  yield sum(1<<j for j in t),tuple(sum(j//6==s for j in t)for s in range(3)),tuple(sum(f[j] for j in t)%7 for f in W)
def sc(x,h):
 return sum((x//(7**i)%7)*k for i,k in enumerate(h))%7
masksL=list(masks(L));masksR=list(masks(R))
with open('binary3-allwords.tsv','w')as o:
 charts=[tuple(map(int,l.split()[1:]))for l in open('pair-11h1.orbits')];planes=[tuple(map(int,l.split()))for l in open('binary-planes.txt').read().splitlines()[1:]]
 assert len(charts)==209 and len([1 for p in planes if p[1]==3])==2
 for i,(n,a,b) in enumerate(charts):
  cuts=defaultdict(list)
  for mask,sh,w in masksR:cuts[(sh,sc(b,w))].append(mask)
  hist=Counter()
  for x,sh,w in masksL:
   for y in cuts[tuple(2-c for c in sh),-sc(a,w)%7]:
    z=1|(x<<1)|(y<<19);h=sum(((z&t).bit_count()%2)<<j for j,t in enumerate(thin));hist[h]+=1
  for ix,d,*B in planes:
   if d==3:print(i,ix,d,n,a,b,sum(c for h,c in hist.items() if all(not((h&v).bit_count()%2)for v in B)),0,file=o)
