from gframes import *
from bbtype import getsig
import sys
def ledgers(H):
 D=H[21:28,21:28];g=D.sum(1).tolist();need=tuple((2-H-H@H)[21+a,21+b] for a,b in pairs)
 ax={m:[k for k,(i,j) in enumerate(pairs) if m>>i&1 and m>>j&1] for m in range(128)}
 active={m for m in range(128) if m.bit_count()>=2 and all(need[k] for k in ax[m])}
 assert all(m.bit_count()<=4 for m in active)
 for t in sorted(active):
  if t.bit_count()!=4:continue
  rem=list(need)
  for k in ax[t]:rem[k]-=1
  source=tuple((m,isL) for m in sorted(active) if all(rem[k] for k in ax[m]) and (m&t).bit_count()<=2 and m.bit_count()>=3 for isL in range(2) if (m.bit_count()==3 or m>t and not isL))
  def recurse(j,B,L):
   if j<len(source):
    m,isl=source[j];yield from recurse(j+1,B,L)
    if all(rem[k] for k in ax[m]) and all((m&v).bit_count()<=2 for v in B+L):
     for k in ax[m]:rem[k]-=1
     yield from recurse(j+1,B if isl else B+[m],L+[m] if isl else L)
     for k in ax[m]:rem[k]+=1
    return
   live=[(1<<a|1<<b,range(rem[k]+1),rem[k]) for k,(a,b) in enumerate(pairs) if rem[k]]
   for alloc in product(*(q[1] for q in live)):
    b=B.copy();l=L.copy()
    for (m,_,n),s in zip(live,alloc):b.extend([m]*s);l.extend([m]*(n-s))
    bk=[2+g[i]-sum(m>>i&1 for m in b) for i in range(7)];lk=[6-2*g[i]-sum(m>>i&1 for m in l) for i in range(7)]
    if min(bk+lk)<0:continue
    for i,k in enumerate(bk):b.extend([1<<i]*k)
    if len(b)>11 or len(l)+sum(lk)>60:continue
    b += [0]*(11-len(b));yield sorted(b), sorted(l)
  yield from recurse(0,[t],[])
def produce(e):
 frames=[tuple(map(int,line.split())) for line in Path(f'canon{e}.txt').read_text().splitlines()]
 total=0;live=0;histar={}
 for i,f in enumerate(frames):
  H=graph(f);d=H[21:28,21:28].sum(1);p=list(np.flatnonzero(d))+list(np.flatnonzero(d==0));w=list(range(21))+[21+j for j in p];H=H[np.ix_(w,w)]
  h,_=getsig(f);seen=set()
  for b,l in ledgers(H):
   key=(tuple(b),tuple(l));assert key not in seen;seen.add(key)
   g=np.zeros((39,39),dtype=int);g[:28,:28]=H
   for j,m in enumerate(b):
    for k in range(7):g[28+j,21+k]=g[21+k,28+j]=m>>k&1
   M=2+12*np.eye(39,dtype=int)-g-g@g
   if M.min()<0:continue
   # Two existing common D stations forbid a blind-blind adjacency.
   ban=[sum(1<<j for j in range(11) if j!=v and (b[v]&b[j]).bit_count()>=2) for v in range(11)]
   print(len(seen)-1,i,*h,*(g@(1<<np.arange(39))),*ban,len(l),*l);total+=1
  if seen:live+=1
 print('frames',len(frames),'live before forced',live,'tables',total,file=sys.stderr)
if __name__=='__main__':produce(int(sys.argv[1]))

