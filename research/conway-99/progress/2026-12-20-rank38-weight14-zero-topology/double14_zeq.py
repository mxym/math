from double14_zcycle import *
from fractions import Fraction as F
def xvec(g):
 n=len(g);a=[[F(3*(i==j)-int(z>>j&1)) for j in range(n)]+[F(1)]for i,z in enumerate(g)]
 for k in range(n):
  q=a[k][k];assert q;a[k]=[v/q for v in a[k]]
  for i in range(n):
   if i!=k:
    q=a[i][k];a[i]=[s-q*v for s,v in zip(a[i],a[k])]
 return [r[-1]for r in a]
def get():
 e=[]
 for l,c in forms(2):
  g=adj(2,l,c);base=[[3*(i==j)-int(x>>j&1) for j in range(17)]+[1]for i,x in enumerate(g)]+[[1]*17+[20]]
  if det(base)==0:e.append((l,c,g,xvec(g)))
 return e
if __name__=='__main__':
 from math import lcm
 src=[];dens=Counter()
 for k,(l,c,g,x)in enumerate(get()):
  D=lcm(*(t.denominator for t in x));iv=[int(t*D)for t in x]
  assert sum(iv)==20*D;dens[D]+=1
  if D==2:
   assert Counter(iv)=={2:9,3:4,4:2,1:2}
   mask=sum(1<<i for i,x in enumerate(iv)if x%2)
   assert mask.bit_count()==6 and all((g[i]&mask).bit_count()==1 for i,x in enumerate(iv)if x%2)
  elif D==6:assert Counter(iv)=={6:10,10:3,12:2,3:2}
  elif D==14:assert Counter(iv)=={14:7,29:2,8:2,20:2,17:2,24:1,10:1}
  else:raise AssertionError(D)
  print(k,l,c,Counter(iv),D);src.append(' '.join(map(str,[k,D]+iv+g)))
 assert dens=={2:8,6:5,14:2}
 Path('double14-zero-list.tsv').write_text('\n'.join(src)+'\n')
