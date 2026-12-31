from blind2 import *
import sys
from functools import lru_cache
def code(f,bl,ls):
 H=graph(f);d=H[21:,21:];e=sorted((i,j) for i,j in pairs if d[i,j]);p=sum((list(s) for s in e),[])+list(np.flatnonzero(d.sum(1)==0));assert len(p)==7
 return p
def read(i,z):
 f=tuple(map(int,z.split()));H=graph(f);d=H[21:,21:];ee=sorted((i,j) for i,j in pairs if d[i,j])
 if max(d.sum(1))>1:return []
 p=sum((list(s) for s in ee),[])+list(np.flatnonzero(d.sum(1)==0))
 mp=[sum((m>>j&1)<<k for k,j in enumerate(p)) for m in range(128)]
 out=[]
 for b,l in extpatterns(f):
  big=tuple(sorted(mp[m] for m in l if m.bit_count()>1));b=tuple(sorted(mp[m] for m in b))
  out.append((i,*b,len(big),*big))
 return out
if __name__=='__main__':
 for i,line in enumerate(open('canon2.txt')):
  for row in read(i,line):print(*row)

