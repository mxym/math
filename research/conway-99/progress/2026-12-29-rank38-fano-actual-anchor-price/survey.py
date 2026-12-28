import sys,runpy,itertools as I
from collections import Counter,defaultdict
from pathlib import Path
P=Path(__file__).resolve().parent
g=runpy.run_path(str(P/'geometry.py'))
def full(seed,n):
 G,ids,H,M,lam=g['root'](seed,n);k=len(ids);out=[]
 for a in I.product(range(1,7),repeat=k):
  if a[0]>3:continue
  c=[x%7 for x in g['mul'](a,M)];v=g['dot'](a,c)%7
  for z in range(7 if k==5 else 1):
   if (v+lam*z*z)%7:continue
   t=tuple((0,1,2,-4,4,-2,-1)[g['dot'](c,h)%7]for h in H)
   if 0 in t:continue
   aa=sum(abs(i)==1 for i in t);cc=sum(abs(i)==4 for i in t)
   bad=sum(abs(t[i]*t[j])==8 and t[i]*t[j]*G[i][j]<0 for i,j in I.combinations(range(n),2))
   if n==6 and not aa+cc:continue
   proj=tuple(x*pow(a[0],-1,7)%7 for x in a+(z,));out.append((aa+bad,aa,cc,bad,t,tuple(c),a,z,lam,proj))
 return out
if __name__=='__main__':
 for n in [6,7]:
  for seed,rank in g['anchors'](n):
   q=full(seed,n); ps={v[-1]:min(x[0]for x in q if x[-1]==v[-1]) for v in q}
   print(n,seed,rank,Counter(ps.values()),flush=True)
