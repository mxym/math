from itertools import permutations,combinations,product
from functools import lru_cache
import numpy as np
if not __debug__:raise RuntimeError('assertions required')
M={7:((-4,4,8),(4,0,4),(8,4,-4)),34:((0,4,4),(4,0,4),(4,4,0)),35:((0,4,4),(4,2,2),(4,2,2)),36:((2,2,4),(2,4,2),(4,2,2))}
def det(A):
 if len(A)==0:return 1
 return sum((-1)**i*int(t)*det([r[:i]+r[i+1:]for r in A[1:]])for i,t in enumerate(A[0]))
def kernel(G,p):
 assert all(p%k for k in range(2,257) if k*k<=p)
 A=G%p;idx=np.arange(len(G));ok=np.ones(len(G),dtype=bool)
 for j in range(8):
  nonzero=A[:,j:,j]!=0;ok&=nonzero.any(axis=1);r=j+nonzero.argmax(axis=1)
  t=A[:,j].copy();A[:,j]=A[idx,r];A[idx,r]=t
  u=A[:,j,j];inv=np.array([invmod(int(k),p)if k else 0 for k in u])
  if j<7:A[:,j+1:,j+1:]=(A[:,j+1:,j+1:]-(A[:,j+1:,j:j+1]*inv[:,None,None]%p)*A[:,j:j+1,j+1:])%p
 return ~ok
@lru_cache(None)
def invmod(x,p):return pow(x,-1,p)
p=list(permutations(range(3)))
H=np.array([[1,0,-1],[0,1,-1]],dtype=int)
def trans(A,P,Q):return tuple(tuple(A[i][j]for j in Q)for i in P)
def mats(k,mode):
 A=M[k]
 if mode=='std':ps={(tuple(sum(A,())))}
 elif mode=='half':ps={tuple(sum(trans(A,x,p[0]),())) for x in p};ps={min(tuple(sum(trans(tuple(a[j:j+3]for j in (0,3,6)),p[0],y),()))for y in p) for a in ps}
 else:ps={tuple(sum(trans(A,x,y),()))for x in p for y in p}
 return np.array([H@np.asarray(a).reshape(3,3)@H.T for a in sorted(ps)])
def run(k,at=5):
 kinds=[7]*6;kinds[at]=k
 Es=list(combinations(range(4),2));lst=[mats(w,mode)for w,mode in zip(kinds,['std','half','half','full','full','full'])]
 active=0;retried=0
 for blocks in product(*lst[:3]):
  G=np.zeros((len(lst[3])*len(lst[4])*len(lst[5]),8,8),dtype='int64')
  for i in range(4):G[:,2*i:2*i+2,2*i:2*i+2]=[[64,32],[32,64]]
  for i,(a,b) in enumerate(Es):
   if i<3:B=blocks[i]
   else:
    B=np.tile(np.repeat(lst[i],np.prod([len(z)for z in lst[i+1:]],dtype=int),axis=0),(np.prod([len(z)for z in lst[3:i]],dtype=int),1,1))
   G[:,2*a:2*a+2,2*b:2*b+2]=B;G[:,2*b:2*b+2,2*a:2*a+2]=np.swapaxes(B,-1,-2)

  zero=kernel(G,65521)
  if np.any(zero):
   assert not np.any(kernel(G[zero],65519));retried+=int(sum(zero))
  active+=len(G)
 return active,retried

# Cross projections of the actual centered child triples: compare (3C-8J)^2 on 1-perp.
for k,W in M.items():
 C=np.array(W,dtype=int);D=3*C-8;H2=D.T@D;tr=int(np.trace(H2));tr2=int(np.trace(H2@H2))
 s={7:(36,12),34:(12,12),35:(12,0),36:(6,6)}[k]
 assert tr==sum(v*v for v in s) and tr2==sum(v**4 for v in s)
E=list(combinations(range(4),2));tested=0
for m in range(5):
 for ss in combinations(E,m):
  P=[[8 if i==j else -3 if (min(i,j),max(i,j))in ss else -1 for j in range(4)]for i in range(4)]
  assert all(det([r[:k]for r in P[:k]])>0 for k in range(1,5));tested+=1
assert tested==57
for k,expected in ((7,52488),(34,17496),(35,26244),(36,17496)):
 n,retry=run(k);assert n==expected;print(k,n,'all nonsingular; fallback',retry)
print('PASS 57 domination tests; 113724 rank-eight Grams in a space of dimension at most seven')
