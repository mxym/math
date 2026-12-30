from pathlib import Path
from collections import Counter
from itertools import product
from math import gcd
import runpy
P=Path(__file__).resolve().parent
def isedge(i,j):return i//5==j//5 and (i-j)%5 in(1,4)
inds=(0,1,2,3,4,6,7,8,9)
expand=[32+sum((b>>i&1)<<e for i,e in enumerate(inds))for b in range(512)]
H=[[22 if i==j else -5 if isedge(i,j)else 4 for j in range(10)]for i in range(10)]
def psd(X):
 while X:
  r=len(X);p=X[0][0]
  if p<0:return False
  if p==0:
   if any(X[0]):return False
   X=[row[1:]for row in X[1:]]
  else:
   Y=[[p*X[i][j]-X[i][0]*X[j][0]for j in range(1,r)]for i in range(1,r)]
   g=gcd(*(z for row in Y for z in row)) if Y else 1
   X=Y if g<=1 else [[z//g for z in row]for row in Y]
 return True
def survives(panel):
 b=[expand[m]for m in panel];t=[sum((m>>i&1)<<k for k,m in enumerate(b))for i in inds]
 V=[]
 for i,x in enumerate(t):
  row=[]
  for j,y in enumerate(t):
   gram=81*(x&y).bit_count()-18*(x.bit_count()+y.bit_count())+88
   row.append(27*H[inds[i]][inds[j]]+H[5][inds[i]]*H[5][inds[j]]-gram)
  V.append(row)
 return psd(V)
def perms():
 for a,b,i,j,f in product(range(5),range(5),(1,-1),(1,-1),(0,1)):
  yield tuple(5*f+(a+i*k)%5 for k in range(5))+tuple(5*(1-f)+(b+j*k)%5 for k in range(5))
def tab(p):return [sum((b>>i&1)<<j for i,j in enumerate(p)) for b in range(1024)]
def work():
 A=runpy.run_path(str(P/'anchors.py'))['make']()
 assert len(A)==15362
 live=[r for r in A if survives(r)]
 assert len(live)==673
 ps=list(perms());assert len(set(ps))==200
 base=[tab(p)for p in ps if p[5]==5]
 panels={tuple(sorted(t[expand[b]]for b in r))for r in live for t in base}
 assert len(panels)==13280
 # An involution which interchanges labels 5 and j makes matches into the
 # fixed 5-anchor directly checkable. For j=5 use the identity.
 back=[tab(next(p for p in ps if p[j]==5 and p[5]==j and all(p[p[i]]==i for i in range(10))))if j!=5 else list(range(1024))for j in range(10)]
 def match(r,j):return tuple(b for b in r if b>>j&1)
 def rekey(r,t):return tuple(sorted(t[b]for b in r))
 for size in (1850,70,10,10):
  prev=panels;allow=[{match(r,j)for r in prev}for j in range(10)]
  panels={r for r in prev if all(j==5 or rekey(match(r,j),back[j])in allow[j]for j in range(10))}
  assert len(panels)==size
 domains=[sorted(rekey(r,t)for r in panels)for t in back]
 solutions=set()
 def visit(rows):
  i=len(rows)
  if i<10:
   for r in domains[i]:
    if all(match(r,j)==match(q,i)for j,q in enumerate(rows)):visit(rows+[r])
   return
  Q={}
  for r in rows:
   for b,v in Counter(r).items():assert Q.setdefault(b,v)==v
  Q[0]=99-sum(Q.values());assert Q[0]>=0
  solutions.add(tuple(sorted(Q.items())))
 visit([])
 assert len(solutions)==10
 T=[tab(p)for p in ps]
 canon={min(tuple(sorted((t[b],v)for b,v in r))for t in T)for r in solutions}
 assert len(canon)==1
 print('PASS 15362 anchor charts -> 673 whole-anchor Gram -> 13280 labelled -> 1850 -> 70 -> 10; 10 compatible complete populations, one orbit')
 return dict(next(iter(canon)))
if __name__=='__main__':print(work())
