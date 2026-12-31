from pathlib import Path
from itertools import product
def records(l):
 a=list(map(int,l.split()));g=a[9:48];ban=a[48:59];ll=a[60:];b=[(y>>21)&127 for y in g[28:]]
 if any((y&15).bit_count()>1 for y in ll):return
 I=[i for i,m in enumerate(b) if (m&15).bit_count()==3]
 if not I:return
 assert len(I)==1;t=I[0];m=b[t]
 if m.bit_count()!=3:return
 miss=next(j for j in range(4) if not m>>j&1);u=miss^1
 uc=[i for i,k in enumerate(b) if (k&15)==1<<u];vc=[i for i,k in enumerate(b) if (k&15)==1<<miss];un=[i for i,k in enumerate(b) if not(k&15)]
 assert len(uc)==1 and len(vc)==2 and len(un)==2
 for slots in [(ua,va) for ua in un for va in vc]+[tuple(un)]:
  v=sum(1<<i for i in uc+list(slots));r=(g[28+t]>>28)&2047
  if (r&~v) or (ban[t]&v):continue
  hh=g[:];bb=ban[:];hh[28+t]|=v<<28
  for j in range(11):
   if v>>j&1:hh[28+j]|=1<<(28+t)
   elif j!=t:bb[t]|=1<<j;bb[j]|=1<<t
  if any(((hh[28+j]>>28)&bb[j]) or ((hh[28+j]>>28).bit_count()>b[j].bit_count()) for j in range(11)):continue
  yield a[:9]+hh+bb+a[59:]
if __name__=='__main__':
 import sys
 T=P=S=0
 for l in sys.stdin:
  a=list(map(int,l.split()));b=[g>>21&127 for g in a[37:48]];ll=a[60:]
  if any((m&15).bit_count()==3 for m in b) and all((y&15).bit_count()<=1 for y in ll):T+=1
  z=list(records(l));P+=bool(z);S+=len(z)
  for line in z:print(*line)
 print('TRIPLE',T,P,S,file=sys.stderr)
