from itertools import combinations_with_replacement
from math import isqrt,gcd
from pathlib import Path
import sys,json
def gramframes(r):
 out=[]
 for p in combinations_with_replacement(range(4),r):
  c=tuple(p.count(i)for i in range(4))
  if any(c<tuple(c[j^z]for j in range(4))for z in range(1,4)):continue
  P=tuple(x for x in sorted(range(4),key=lambda a:(-c[a],a))for i in range(c[x]))
  def dfs(k,tri,A,d,stamp):
   if k==r:
    if r<9 or isqrt(3*d)**2==3*d or isqrt(21*d)**2==21*d:out.append((P,tri,d))
    return
   I=[j for j in range(k)if P[k]!=P[j]]
   for tag in range(stamp if k and P[k]==P[k-1]else 0,1<<len(I)):
    row=[-77]*k
    for j,i in enumerate(I):
     ax=P[k]^P[i];row[i]=((427,373,-923)[ax-1])+(-1800 if ax<3 else 1800)*(tag>>j&1)
    v=[sum(i*j for i,j in zip(ro,row))for ro in A];dt=d*1723-sum(i*j for i,j in zip(v,row))
    if dt<=0:continue
    C=[[(dt*A[i][j]+v[i]*v[j])//d for j in range(k)]+[-v[i]]for i in range(k)]+[[-h for h in v]+[d]]
    dfs(k+1,tri+tuple(row),C,dt,tag)
  dfs(0,(),[],1,0)
 return out
if __name__=='__main__':
 for r in map(int,sys.argv[1:]):
  F=gramframes(r);print(r,len(F),flush=True);Path('central35-g%d.json'%r).write_text(json.dumps(F,separators=(',',':')))
