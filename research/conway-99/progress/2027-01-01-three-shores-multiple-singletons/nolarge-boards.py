from gframes import *
from bbtype import getsig
import sys,collections
def emit(e):
 fs=[tuple(map(int,s.split())) for s in Path(f'canon{e}.txt').read_text().splitlines()];npairs=[1<<a|1<<b for a,b in pairs];stat=collections.Counter();sl={}
 high=sorted((m for m in range(128) if 3<=m.bit_count()<=4),key=lambda v:(-v.bit_count(),v))
 ids={m:[k for k,p in enumerate(npairs) if m&p==p] for m in high}
 for i,f in enumerate(fs):
  H=graph(f);deg=H[21:,21:].sum(1);p=list(np.flatnonzero(deg))+list(np.flatnonzero(deg==0));perm=list(range(21))+[21+j for j in p];H=H[np.ix_(perm,perm)];deg=H[21:,21:].sum(1)
  U=(2-H-H@H)[21:,21:];rem=[int(U[a,b]) for a,b in pairs];assert min(rem)>=0;seq=0
  opp=[m for m in high if all(rem[k] for k in ids[m])]
  h=getsig(f)[0]
  def walk(j,tag,used):
   nonlocal seq
   bits=tag.copy()
   for k,n in enumerate(rem):bits.extend([npairs[k]]*n)
   cc=[2+deg[l]-sum(x>>l&1 for x in bits) for l in range(7)]
   if min(cc)>=0 and len(bits)+sum(cc)<=11:
    for l,d in enumerate(cc):bits.extend([1<<l]*d)
    bits+= [0]*(11-len(bits));bits.sort()
    F=np.zeros((39,39),dtype=int);F[:28,:28]=H
    for a,m in enumerate(bits):
     for l in range(7):F[28+a,21+l]=F[21+l,28+a]=m>>l&1
    M=2+12*np.eye(39,dtype=int)-F-F@F
    if M.min()>=0:
     ban=[sum(1<<j for j in range(11) if j!=v and (bits[v]&bits[j]).bit_count()>=2) for v in range(11)]
     print(seq,i,*h,*(F@(1<<np.arange(39))),*ban,0);stat[tuple(sorted(x.bit_count() for x in bits))]+=1;seq+=1
   for z in range(j,len(opp)):
    m=opp[z]
    if any((m&v).bit_count()>2 for v in tag) or not all(rem[k] for k in ids[m]):continue
    if any(used[l]+(m>>l&1)>2+deg[l] for l in range(7)):continue
    for k in ids[m]:rem[k]-=1
    walk(z+1,tag+[m],[used[l]+(m>>l&1) for l in range(7)])
    for k in ids[m]:rem[k]+=1
  walk(0,[],[0]*7)
 print('END',e,len(fs),sum(stat.values()),dict(stat),file=sys.stderr)
if __name__=='__main__':emit(int(sys.argv[1]))

