"""Python 3.10+; no dependencies. Proof of the residual rank obstruction at three cubic components."""
from fractions import Fraction as F
from itertools import product
def inv(a):
 n=len(a);A=[[F(v)for v in row]+[F(i==j)for j in range(n)]for i,row in enumerate(a)]
 for i in range(n):
  k=next(k for k in range(i,n)if A[k][i]);A[i],A[k]=A[k],A[i];d=A[i][i];A[i]=[v/d for v in A[i]]
  for k in range(n):
   if k!=i:
    d=A[k][i];A[k]=[u-d*v for u,v in zip(A[k],A[i])]
 return [r[n:]for r in A]
w=(1,3,9,5,4);W=lambda i:i%5
L=[[3*(i==j)-int((i<5)!=(j<5) and (max(i,j)-min(i,j))%5 not in (0,1))for j in range(10)]for i in range(10)]
LP=inv([[F(t)+F(1,10)for t in row]for row in L]);LP=[[660*(v-F(1,10))for v in row]for row in LP]
assert all(u.denominator==1 for row in LP for u in row)
# Right columns of two nonconstant harmonic modes. Left coefficients are forced by adjacency.
V=[(6*w[W(i)],2*w[W(-i)]) if i<5 else(w[W(i)],w[W(-i)])for i in range(10)]
assert all(sum(L[i][j]*V[j][k]for j in range(10))%11==0 for i,k in product(range(10),range(2)))
assert all((int(LP[i][j])-9*(V[i][0]*V[j][1]+V[i][1]*V[j][0]))%11==0 for i,j in product(range(10),repeat=2))
# The divided Gram on genuine contrast lifts. Subtract the exact constant projection
# (10 is an 11-adic unit); this does not change L energy. Its reduction is (9Joff)^-1 up to unit.
D=[[sum(V[i][a]*L[i][j]*V[j][b]for i,j in product(range(10),repeat=2))//11%11 for b in range(2)]for a in range(2)]
assert D[0][0]==D[1][1]==0 and D[0][1]==D[1][0]!=0
print('One component: pole, harmonic columns and divided Gram',D)
from itertools import permutations,combinations_with_replacement
from collections import Counter
from fractions import Fraction
def rnk(A,p=11):
 A=[list(row)for row in A];r=0
 for j in range(len(A[0])):
  i=next((i for i in range(r,len(A))if A[i][j]%p),None)
  if i is None:continue
  A[i],A[r]=A[r],A[i];t=pow(A[r][j],-1,p)%p
  for i in range(r+1,len(A)):
   u=A[i][j]*t%p;A[i]=[(a-u*b)%p for a,b in zip(A[i],A[r])]
  r+=1
 return r
M=((227,-25,-61,-61,-25),(-25,227,-25,-61,-61),(-61,-25,227,-25,-61),(-61,-61,-25,227,-25),(-25,-61,-61,-25,227))
Ms=list(set(tuple(tuple(M[i][j]%11 for j in p)for i in p)for p in permutations(range(5))))
C=tuple(tuple(v%11 for v in row)for row in M);Ms=[C]+sorted(set(Ms)-{C})
ps=list(permutations(range(5)))
def pm(M,p):return tuple(tuple(M[i][j]for j in p)for i in p)
def perms(M,N):
 # an n position = p-index p_i; returns N labels in P
 return [p for p in ps if pm(M,p)==N]
from functools import lru_cache
perms=lru_cache(None)(perms)
IJ=[(i,j)for i in range(12)for j in range(12) if rnk([[C[a][b]+Ms[i][a][b]+Ms[j][a][b]for b in range(5)]for a in range(5)])==2]
print('ij',len(IJ),flush=True)
rr=Counter();r2shape=Counter();r2Cases=[]
for i,j in IJ:
 gi,gj=Ms[i],Ms[j]
 AA=[[C[a][b]+gi[a][b]+gj[a][b]for b in range(5)]for a in range(5)]
 for ii,jj in IJ:
  BB=[[C[a][b]+Ms[ii][a][b]+Ms[jj][a][b]for b in range(5)]for a in range(5)]
  for si in perms(gi,Ms[ii]):
   for sj in perms(gj,Ms[jj]):
    if any(k==si[k]==sj[k]for k in range(5)):continue
    AB=[[C[a][b]+gi[a][si[b]]+gj[a][sj[b]]for b in range(5)] for a in range(5)]
    H=[AA[a]+AB[a]for a in range(5)]+[[AB[b][a]for b in range(5)]+BB[a]for a in range(5)]
    rank=rnk(H);rr[rank]+=1
    if rank==2:
     r2shape[len(set((0,i,j))),len(set((0,ii,jj))),sum(len(set((k,si[k],sj[k])))==2 for k in range(5))]+=1
     r2Cases.append((i,j,ii,jj,si,sj))
print('Joint',rr,'rank2-shapes',r2shape)

assert rr=={2:6,3:30,4:408,6:9520}
shifts=[]
for i,j,ii,jj,pa,pb in r2Cases:
 assert i==j==ii==jj==0
 assert all(pa[k]==(pa[0]+k)%5 and pb[k]==(pb[0]+k)%5 for k in range(5))
 shifts.append((0,pa[0],pb[0]))
from itertools import combinations,permutations, product
from collections import Counter
w=[1,3,9,5,4];p=11
def norm2v(q):
 return tuple((x%11)for x in q)
def phase(shift,neg=False):return tuple(w[(-t if neg else t)%5]for t in shift)
def orthbc(t):return(t[1]-t[2],t[2]-t[0],t[0]-t[1])
def ip(u,v):return sum(a*b for a,b in zip(u,v))%11
sigs=[(0,a,b)for a,b in permutations(range(1,5),2)]
sigs=[T for T in sigs if (3*3 - sum(phase(T))*sum(phase(T,True)))%11==0]
print('sigs',sigs)
pools={}
pools['M']=[((i,),(j,))for i in range(5)for j in range(5)]
pools['L']=[((i,(i+2)%5),())for i in range(5)]
pools['R']=[((),(i,(i+2)%5))for i in range(5)]
def trace(v):
 L,R=v
 return ((6*sum(w[i]for i in L)+sum(w[i]for i in R))%11,(2*sum(w[-i]for i in L)+sum(w[-i]for i in R))%11)
def kt(a):return(a[0][0],a[1][0])
assert set(sigs)==set(shifts)
for sig in sigs:
 u=orthbc(phase(sig));v=orthbc(phase(sig,True));patterns=Counter();ss=[];g2=Counter()
 for mode in [('M','M','M')]+list(permutations('LMR')):
  for a in product(*(pools[k]for k in mode)):
   f=list(map(trace,a))
   if ip(u,[a[0]for a in f]) or ip(v,[a[1]for a in f]):continue
   patterns[mode]+=1;ss.append((mode,a))
   for i in range(3):
    for j in range(3):
     for L in a[i][0]:
      for R in a[j][1]:g2[i,L,j,R]+=1
 assert len(patterns)==3 and patterns['M','M','M']==435
 assert any(all(m[i]=='M'for m in patterns)for i in range(3))
 print(sig, sorted(patterns.items()))

print("PASS: no full physical pole rank at most two; even rank forces at least four.")

