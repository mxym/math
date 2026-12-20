from itertools import combinations,product,permutations,combinations_with_replacement as cwr
from collections import Counter,defaultdict
from fractions import Fraction
import json,math
def parts(n,m=1):
 if not n:yield ()
 for i in range(m,n+1):
  for v in parts(n-i,i):yield (i,)+v
def profile(P,color):
 return Counter(tuple(sorted((color[a],color[b]))) for a,b in combinations(range(12),2) if P[a]!=b)
def mbyte(c):return tuple(sorted((k,v) for k,v in c.items() if v))
def decomp(M,S):
 A=[];B=[];P=[];Q=[];o=0
 for m,(a,b) in zip(M,S):
  seq=[a,b]
  for i in range(2,4*m):seq.append((3*seq[-1]-seq[-2])%7)
  if m%2 and (a or b):raise AssertionError('cycle')
  assert (3*seq[-1]-seq[-2])%7==a and (3*a-seq[-1])%7==b
  A+=sum(([seq[4*i],seq[4*i+1]] for i in range(m)),[]);bb=[0]*(2*m);p=[0]*(2*m);q=p[:]
  for i in range(m):
   u=2*i+1;v=2*((i+1)%m);bb[u]=seq[4*i+2];bb[v]=seq[4*i+3];q[u]=o+v;q[v]=o+u;p[u]=o+2*i;p[2*i]=o+u
  B+=bb;P+=p;Q+=q;o+=2*m
 return A,B,P,Q
def prep(M,S):
 a,b,P,Q=decomp(M,S);aC=Counter(a);bC=Counter(b)
 if Counter((-x)%7 for x in a)!=bC:return None
 u=profile(P,a);v=profile(Q,b)
 if Counter({h:sum(t for (c,d),t in u.items() if (c+d)%7==h) for h in range(7)})!=Counter({h:sum(t for (c,d),t in v.items() if (-c-d)%7==h) for h in range(7)}):return None
 need=Counter({(x,y):2*m*n for x,m in aC.items() for y,n in bC.items()})
 for i in range(12):
  for j in (i,P[i],Q[i]):need[a[i],b[j]]-=1
  need[a[i],(-a[i])%7]-=1
 if min(need.values())<0:return None
 return a,b,P,Q,u,v,need
def canonical(M,S):
 return min(tuple(sorted((m,min((z*a%7,z*b%7),(z*b%7,z*a%7),(-z*a%7,-z*b%7),(-z*b%7,-z*a%7))) for m,(a,b) in zip(M,S))) for z in range(1,7))

def ixdesign(U):
 a,b,P,Q,u,v,c=U
 rs=[('p',p) for p in u]+[('q',q) for q in v]+[('b',i) for i in sorted(c)]
 ix={x:j for j,x in enumerate(rs)};Y=[({'p':u,'q':v,'b':c}[k])[h] for k,h in rs];cols=[]
 for p in u:
  for q in v:
   if (sum(p)+sum(q))%7:continue
   cols.append([ix['p',p],ix['q',q]]+[ix['b',(x,y)] for x in p for y in q])
 return cols,Y
def solve_last():
 U=prep((2,2,2),((1,2),(1,4),(2,4)));cols,y=ixdesign(U);nr=len(y);nc=len(cols)
 A=[[c.count(i) for c in cols]+[y[i]] for i in range(nr)]
 bounds=[min(row[-1]//row[j] for row in A if row[j]) for j in range(nc)]
 R=[[Fraction(x) for x in row] for row in A];piv=[];h=0
 for j in range(nc):
  i=next((i for i in range(h,nr) if R[i][j]),None)
  if i is None:continue
  R[h],R[i]=R[i],R[h];v=R[h][j];R[h]=[x/v for x in R[h]]
  for i in range(nr):
   if i!=h and R[i][j]:
    v=R[i][j];R[i]=[x-v*z for x,z in zip(R[i],R[h])]
  piv.append(j);h+=1
 assert all(not any(row) for row in R[h:])
 free=[j for j in range(nc) if j not in piv]
 rr=[]
 for i,j in enumerate(piv):
  coeff=[R[i][-1]]+[-R[i][k] for k in free];l=math.lcm(*(x.denominator for x in coeff))
  rr.append((j,l,[int(x*l) for x in coeff]))
 n=0;n0=0;hists=Counter();one=None
 for w in product(*(range(bounds[j]+1) for j in free)):
  n+=1;rec=[None]*nc
  for j,x in zip(free,w):rec[j]=x
  for j,l,L in rr:
   x=L[0]+sum(a*b for a,b in zip(w,L[1:]))
   if x%l: hists['fraction']+=1;break
   v=x//l
   if not 0<=v<=bounds[j]:hists['bounds']+=1;break
   rec[j]=v
  else:
   assert all(sum(v*x for v,x in zip(row[:-1],rec))==row[-1] for row in A)
   one=rec;n0+=1
 print('FULL-SUPPORT:',nr,'equations;',nc,'columns;',h,'pivots;',list(zip(free,(bounds[j] for j in free))))
 print('Free tuples checked:',n,'integer nonnegative tables:',n0,'first exclusions:',dict(hists))
 assert n0==0
if __name__=='__main__':solve_last()
