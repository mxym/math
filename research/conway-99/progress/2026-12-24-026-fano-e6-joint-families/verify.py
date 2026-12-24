import itertools
from fractions import Fraction as F
from math import gcd,comb,ceil
N=[[((p&n).bit_count()&1) for n in range(1,8)] for p in range(1,8)]
def orbits():
 fs=[]
 for t in itertools.permutations(range(1,8),3):
  pi=[0]+[t[0]*(i&1>0)^t[1]*(i&2>0)^t[2]*(i&4>0) for i in range(1,8)]
  if len(set(pi))!=8:continue
  ni=[0]+[next(j for j in range(1,8) if all(N[pi[k]-1][j-1]==N[k-1][i-1] for k in range(1,8))) for i in range(1,8)]
  fs.append((pi,ni))
 seen=set();out=[]
 for p in itertools.combinations(range(1,8),3):
  for n in itertools.combinations(range(1,8),4):
   if (p,n) in seen:continue
   orb={(tuple(sorted(pi[k] for k in p)),tuple(sorted(ni[k] for k in n))) for pi,ni in fs}
   seen |=orb
   out.append((tuple(x-1 for x in p),tuple(x-1 for x in n),sum(N[x-1][y-1] for x in p for y in n),len(orb)))
 assert len(seen)==1225
 return out
def matrices(rows,cols):
 rt=[sum(N[i][j] for j in cols) for i in rows];ct=[sum(N[i][j] for i in rows) for j in cols]
 def rec(k,left,prev):
  if k==len(rows):
   if not any(left):yield prev
   return
  opts=[range(min(2-N[rows[k]][j],c)+1) for j,c in zip(cols,left)]
  for xs in itertools.product(*opts):
   if sum(xs)==rt[k]:yield from rec(k+1,[c-x for c,x in zip(left,xs)],prev+(xs,))
 yield from rec(0,ct,())

def assignments(P,Q):
 inds={(a,b):sum(2-N[x][y] for x in range(7) for y in range(7) if 7*x+y<7*a+b) for a in range(7) for b in range(7)}
 for mat in matrices(P,Q):
  fixed=0;choose=[]
  for i,a in enumerate(P):
   for j,b in enumerate(Q):
    ofs=inds[a,b];n=mat[i][j]
    if n==2:fixed|=3<<ofs
    if n==1 and N[a][b]:fixed|=1<<ofs
    if n==1 and not N[a][b]:choose.append(ofs)
  for mask in range(1<<len(choose)):
   yield fixed+sum(1<<(o+((mask>>i)&1)) for i,o in enumerate(choose))

def dot(a,b):return sum(i*j for i,j in zip(a,b))
def projection(masks):
 x=[(masks[0]>>i)&1 for i in range(70)];basis={}
 for v in masks[1:]:
  a=[((v>>i)&1)-x[i] for i in range(70)]
  for i in sorted(basis):
   if a[i]:
    b=basis[i];t=a[i];z=b[i]
    a=[z*u-t*w for u,w in zip(a,b)]
    g=gcd(*a)
    if g>1:a=[y//g for y in a]
  if any(a):basis[next(i for i,q in enumerate(a) if q)]=a
 B=list(basis.values());n=len(B)
 A=[[F(dot(v,w)) for w in B]+[F(dot(v,x))] for v in B]
 for i in range(n):
  p=A[i][i];assert p
  A[i]=[y/p for y in A[i]]
  for j in range(n):
   if i!=j:
    p=A[j][i];A[j]=[a-p*b for a,b in zip(A[j],A[i])]
 mu=[F(x[i])-sum(A[j][-1]*B[j][i] for j in range(n)) for i in range(70)]
 m2=dot(mu,mu)
 assert all(sum(mu[i] for i in range(70) if (v>>i)&1)==m2 for v in masks)
 return m2
def exc4(n):
 hi=max(q for q in range(comb(n,2)+1) if (lambda a,r:(n-r)*comb(a,2)+r*comb(a+1,2)<=comb(n,2))(*divmod(2*q,n)))
 if n>6:return hi
 pairs=list(itertools.combinations(range(n),2))
 for q in range(hi,-1,-1):
  for E in itertools.combinations(pairs,q):
   ns=[0]*n
   for a,b in E:ns[a]|=1<<b;ns[b]|=1<<a
   if all((ns[a]&ns[b]).bit_count()<=1 for a,b in pairs):return q
 raise AssertionError
mothers=words=cap=0
for pp,nn,e,orbit in orbits():
 if e!=6:continue
 vp=tuple(i for i in range(7) if i not in pp);vn=tuple(i for i in range(7) if i not in nn)
 X=list(assignments(vp,nn));Y=list(assignments(pp,vn))
 words+=sum(1 for a in matrices(vp,nn))*sum(1 for a in matrices(pp,vn))
 assert len(set(X))==len(X) and len(set(Y))==len(Y)
 assert all(a.bit_count()==10 for a in X) and all(b.bit_count()==6 for b in Y)
 V=16-projection(X)-projection(Y)
 n=next(n for n in range(2,20) if ceil(7*comb(n,2)-V*n*n/2)>exc4(n))
 print(pp,nn,orbit,len(X),len(Y),V,n-1,"forbidden",n,ceil(7*comb(n,2)-V*n*n/2),exc4(n))
 mothers+=orbit;cap+=orbit*(n-1)
print("labelled old words",mothers,"cell-table pairs",words,"total per Fano",cap)
assert (mothers,words)==(420,476)
assert cap==2044
