from gframes import *
from bbtype import getsig
import sys,collections
def emit(e,maxl,which=0):
 fs=[tuple(map(int,s.split())) for s in Path(f'canon{e}.txt').read_text().splitlines()];npairs=[1<<a|1<<b for a,b in pairs];stat=collections.Counter()
 big=sorted((m for m in range(128) if 2<=m.bit_count()<=7),key=lambda v:(-v.bit_count(),v))
 ids={m:[k for k,p in enumerate(npairs) if m&p==p] for m in big}
 for i,f in enumerate(fs):
  H=graph(f);deg=H[21:,21:].sum(1);p=list(np.flatnonzero(deg))+list(np.flatnonzero(deg==0));perm=list(range(21))+[21+j for j in p];H=H[np.ix_(perm,perm)];deg=H[21:,21:].sum(1)
  old=(2-H-H@H)[21:,21:];U=[int(old[a,b]) for a,b in pairs];assert min(U)>=0
  legal=[m for m in big if all(U[k] for k in ids[m])];assert all(m.bit_count()<=4 for m in legal)
  h=getsig(f)[0];seq=0
  def mk(t):
   nonlocal seq
   rem=U.copy()
   for m in t:
    for k in ids[m]:rem[k]-=1
   if min(rem)<0:return
   opp=[m for m in legal if m.bit_count()>=3 and all(rem[k] for k in ids[m]) and all((m&v).bit_count()<=2 for v in t)]
   def walk(j,tag,used):
    nonlocal seq
    bits=tag.copy()
    for k,n in enumerate(rem):bits.extend([npairs[k]]*n)
    cc=[2+deg[l]-sum(x>>l&1 for x in bits) for l in range(7)]
    if min(cc)>=0 and len(bits)+sum(cc)<=11:
     for l,d in enumerate(cc):bits.extend([1<<l]*d)
     bits+=[0]*(11-len(bits));bits.sort()
     F=np.zeros((39,39),dtype=int);F[:28,:28]=H
     for j,m in enumerate(bits):
      for l in range(7):F[28+j,21+l]=F[21+l,28+j]=m>>l&1
     M=2+12*np.eye(39,dtype=int)-F-F@F
     if M.min()>=0:
      ban=[sum(1<<j for j in range(11) if j!=v and (bits[v]&bits[j]).bit_count()>=2) for v in range(11)]
      print(seq,i,*h,*(F@(1<<np.arange(39))),*ban,len(t),*t);seq+=1;stat[tuple(sorted(x.bit_count() for x in t)),max(x.bit_count() for x in bits)]+=1
    for z in range(j,len(opp)):
     m=opp[z]
     if any((m&v).bit_count()>2 for v in tag) or not all(rem[k] for k in ids[m]):continue
     if any(used[l]+(m>>l&1)>2+deg[l] for l in range(7)):continue
     for k in ids[m]:rem[k]-=1
     walk(z+1,tag+[m],[used[l]+(m>>l&1) for l in range(7)])
     for k in ids[m]:rem[k]+=1
   walk(0,[],[0]*7)
  from itertools import combinations_with_replacement
  ss=sorted(m for m in legal if m.bit_count()<=3 and (not which or m.bit_count()==which) and not(m.bit_count()==3 and any(H[21+a,21+b] for a,b in pairs if (m>>a&1) and (m>>b&1))))
  for t in combinations_with_replacement(ss,maxl):
   if len(set(v for v in t if v.bit_count()==3))!=sum(v.bit_count()==3 for v in t):continue
   mk(t)
 print('END',e,len(fs),sum(stat.values()),dict(stat),file=sys.stderr)
if __name__=='__main__':emit(*map(int,sys.argv[1:]))

