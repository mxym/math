from itertools import combinations,product
from collections import Counter
bc=int.bit_count
def mids(X):
    V=[x|(1<<(8+i//2))for i,x in enumerate(X)]
    loss=[4-bc(x)for x in X];opt=[list(combinations([v for v in range(5)if v!=i//2],g))for i,g in enumerate(loss)]
    for w in product(*opt):
        B=[v|sum(1<<(8+k)for k in a)for v,a in zip(V,w)]
        if any(bc(B[i]&B[j])>2-int(i==j^1)for i,j in combinations(range(8),2)):continue
        trans=[sum((B[i]>>(8+j)&1)<<i for i in range(8))for j in range(5)]
        if any(bc(r)>4 for r in trans):continue
        zeros=sum(not r for r in trans);fours=sum(bc(r)==4 for r in trans)
        if zeros>1 or fours>1:continue
        if any(bc(a&b)>2 for a,b in combinations(trans,2)):continue
        yield B,trans,zeros,fours
def linear(p,flags):return tuple(2*p[i//2]+((i&1)^(flags>>(i//2)&1))for i in range(8))
from itertools import permutations
PP=[linear(p,h)for p in permutations(range(4))for h in range(16)]
def maps(X,Y):
 # X to target Y: individual column neighborhoods after row permutation, then match ordered pairs
 out=[]
 for p in PP:
    gp=[sum((X[p[i]]>>j&1)<<i for i in range(8)) for j in range(8)]
    gt=[sum((Y[i]>>j&1)<<i for i in range(8)) for j in range(8)]
    opt=[[j for j in range(8) if gp[j]==gt[2*k] and gp[j^1]==gt[2*k+1]]for k in range(4)]
    if not all(opt):continue
    for heads in product(*opt):
       if len({j//2 for j in heads})!=4:continue
       q=tuple(t for j in heads for t in (j,j^1))
       rp=p+tuple(8+(q[i]//2)for i in (0,2,4,6))+(12,)
       cp=q+tuple(8+(p[i]//2)for i in (0,2,4,6))+(12,)
       out.append((rp,cp))
 return out
def tr(B):return [sum((B[i]>>j&1)<<i for i in range(13))for j in range(13)]

def basemat(B):
 A=[(b<<13)|(1<<(i^1)if i<8 else 0)for i,b in enumerate(B)]+[c|(1<<(13+(i^1))if i<8 else 0)for i,c in enumerate(tr(B))]
 M=[[27*int(i==j)+1-9*(a>>j&1)for j in range(26)]for i,a in enumerate(A)]
 return A,M
def psd(M):
 # Exact pivots; drop a fully zero row/column when a singular principal
 # block is found. A negative diagonal or a zero pivot with nonzero
 # off-diagonal violates positive semidefiniteness.
 Z=[r.copy()for r in M];prev=1
 for i in range(len(Z)):
  p=Z[i][i]
  if p<0:return False
  if p==0:
   if any(Z[i][j]for j in range(i+1,len(Z))):return False
   continue
  for j in range(i+1,len(Z)):
   for k in range(j,len(Z)):
    v=p*Z[j][k]-Z[i][j]*Z[i][k];assert not v%prev;Z[j][k]=v//prev
  prev=p
 return True
