from itertools import combinations,product,permutations
from collections import Counter
def dot(x,y):return sum(a*b*c for a,b,c in zip(x,y,(1,1,1,3)))%7
def neg(x):return tuple(-i%7 for i in x)
V=list(product(range(7),repeat=4))
def templates(qn,norm,allow):
 q=next(x for x in V if dot(x,x)==qn%7)
 X=[x for x in V if x<neg(x) and dot(x,x)==norm%7 and dot(x,q)==0]
 sr=lambda v:(v+3)%7-3
 A={x:{y for y in X if y!=x and abs(sr(dot(x,y))) in allow} for x in X};cc=[]
 def bk(c,p,e):
  if not(p or e):cc.append(c);return
  u=max(p|e,key=lambda v:len(A[v]&p))
  for w in sorted(p-A[u]):bk(c+(w,),p&A[w],e&A[w]);p.remove(w);e.add(w)
 bk((X[0],),set(A[X[0]]),set())
 return cc,sr
C,sr=templates(22,50,[1,2]);assert Counter(map(len,C))=={4:26,5:30,6:6,7:2}
sh=set()
for cl in C:
 k=len(cl); pairs=list(combinations(range(k),2))
 best=min(tuple(sr(dot(cl[p[i]],cl[p[j]]))* (1 if i==0 else (1 if sr(dot(cl[p[0]],cl[p[i]]))>0 else -1))*(1 if sr(dot(cl[p[0]],cl[p[j]]))>0 else -1) for i,j in pairs)for p in permutations(range(k)));sh.add((k,best))
assert Counter(k for k,_ in sh)=={4:2,5:1,6:1,7:1}
# capping every coherent whole family (all w with ambiguous signs switched to -6), regardless of simultaneous signs elsewhere.
def rows():
 ret=set()
 for k,key in sorted(sh):
  pairs=list(combinations(range(k),2));g=dict(zip(pairs,key))
  coh=[]
  for bits in range(1,1<<k):
   ix=tuple(i for i in range(k)if bits>>i&1)
   if all(abs(g[i,j])==1 for i,j in combinations(ix,2)) and all(g[i,j]*g[j,l]*g[i,l]==1 for i,j,l in combinations(ix,3)):coh.append(set(ix))
  cs=[tuple(sorted(c)) for c in coh if not any(c<v for v in coh)]
  def go(m):
   i=len(m)
   if i==k:
    n=sum(m);d=sum(x*(x-1)//2 for x in m);y=sum(m[i]*m[j] for i,j in pairs if abs(g[i,j])==2)
    ret.add((n,d,n*(n-1)//2-d-y,y));return
   cap=min(7-sum(m[j]for j in c if j<i) for c in cs if i in c)
   for h in range(cap+1):go(m+(h,))
  go(())
 return ret
R=rows()
from fractions import Fraction as F
print("rows",len(R),'max',*[max(r[i] for r in R) for i in range(4)])
print('y0',max(n for n,d,e,y in R if y==0),max(n+d for n,d,e,y in R if y==0),max(d+e-n for n,d,e,y in R if y==0))
import json
from pathlib import Path
import sys,gzip
pr=json.loads(Path(sys.argv[1]).read_bytes());p={k:F(v)for k,v in pr['i']};e={k:F(v)for k,v in pr['e']}
a,b,c,d=[p[k] for k in ('stock22/4','stock22/6','22no20','24no20')];theta=29*a+40*b+10*c
L=lambda n,m,g:a*(n+m-29)+b*(m+g-n-40)+c*(n-10)
print('debt y0',max(L(n,m,g)for n,m,g,y in R if not y))
res=max((L(n,m,g)/y,n,m,g,y)for n,m,g,y in R if y);print(res)
k=res[0];alpha=-e['u125'];beta=theta/2-e['G337'];z=theta/2+3*(k+d)
print('alpha beta z',alpha,beta,z, 'ratio',float(z/alpha),'r',1/z,'floors',float(1/z), 'theta',theta)
print('u026',e['u026'],'u121',e['u121'])
import ast
from fractions import Fraction as F
x=(2,0,0,0);y=next(v for v in V if dot(v,v)==4 and dot(v,x)==5 and any(v[1:]))
def price5(h,d,b):
 def fn(i):return (0 if not i and d%2 else (-1 if d%2 and i>3 else 1)*b[min(i,7-i)-(d%2)])
 K=sum(fn(dot(w,x))*fn(dot(w,y))for w in V if dot(w,w)==h)
 return 2*K*[1,F(5,18),(44*F(5,18)**2-1)/43][d]
A5=sum(v*(2 if name.startswith('sum/') else price5(*ast.literal_eval(name[5:])))for name,v in p.items()if name.startswith(('sum/','probe')))
print('A5',A5,float(A5))
Z=theta/2+max((k+d)*n*(n-1)/2+A5*n for n in range(4));print('Z',Z,float(Z/alpha),'n26half threshold',1/Z, float(1/Z))
print('Z per N026=2L26',float(1/(Z-2*e['u026'])))
assert len(R)==1136 and max(L(n,m,g) for n,m,g,y in R if y==0)<=0
assert k==F(145621,1199268808)
for qn,norm,allow,cap in [(26,46,[2],3),(24,12,[0,1],4)]:
 cl,sr=templates(qn,norm,allow)
 assert max(map(len,cl))==cap
 if qn==24:
  for fam in cl:
   for j in range(1,len(fam)+1):
    for v in combinations(fam,j):
     assert len(v)-2<=sum(bool(dot(a,b)) for a,b in combinations(v,2))
assert A5==F(16401,176363060) and Z==F(5955551,1499086010)
A=json.load(gzip.open(sys.argv[2]))['native']
for i in range(139):
 assert F(A['G121'][i])==50*F(A['U121'][i])
 assert F(A['G026'][i])==50*F(A['U026'][i])+8*F(A['G121'][i])
u=Z/2-e['u026'];v=4*Z-e['u121']
assert u==F(23575309,13491774090) and v==F(1467285937,107934192720)
assert 0<beta<alpha and 0<u<alpha and 0<v<7*alpha and 502<1/alpha<503
assert 572<1/u<573 and 73<1/v<74
print('PASS rank 40 without raw 016/020: N125+B337+N026+7 N121 >=503')
