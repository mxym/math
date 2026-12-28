from itertools import permutations,combinations
from collections import defaultdict
R=(53,77,83,106,154,166,169,212); N=tuple(r<<8 for r in R)+tuple(sum(((x>>i)&1)<<j for j,x in enumerate(R))for i in range(8))
def adj(i,j):return N[i]>>j&1
def mk():
 M=defaultdict(set)
 for p in range(8):
  for t in range(8,16):
   if not adj(p,t):continue
   for U in permutations(i for i in range(8,16)if i!=t and adj(p,i)):
    for V in permutations(i for i in range(8)if i!=p and adj(t,i)):
     k=sum(adj(i,j)for i in U for j in V)
     if any(adj(i,j)!=int(a==b and a<k)for a,i in enumerate(U)for b,j in enumerate(V)):continue
     w=U+V;s=lambda v:sum(adj(v,h)<<j for j,h in enumerate(w))
     bp=sorted(set(range(8))-{p,*V},key=s);bn=sorted(set(range(8,16))-{t,*U},key=s);P=tuple(map(s,bp));M0=tuple(map(s,bn));assert len(set(P))==len(set(M0))==4
     disp=(p,t,*w,*bp,*bn);A=tuple(sum(adj(v,h)<<j for j,h in enumerate(disp))for v in disp)
     M[k,P,M0].add(A)
 return M
MM=mk()
def cases(A):
 def cm(a,b):(a,b)
 p=[0,5,6,7,8,9,10,11];n=[1,2,3,4,12,13,14,15];one=[0]+[(1<<i)+(1<<j)for i in p for j in n]
 two=[sum(1<<i for i in (a,b,x,y))for a,b in combinations(p,2)if (A[a]&A[b]).bit_count()==1 for x,y in combinations(n,2)if (A[x]&A[y]).bit_count()==1]
 # every outside vertex intersects the induced support in an independent collection with each adjacent old pair bounded; a +,- pair forming an old physical edge is still permitted (triangle); for 4-neighbor masks check degree and pair saturation below.
 total=[]
 for m in one+two:
  ss=[i for i in range(16)if m>>i&1]
  if all((A[i]&m).bit_count()<=1 for i in ss) and all((A[i]&A[j]).bit_count()<(2-(A[i]>>j&1))for i,j in combinations(ss,2)):total.append(m)
 assert len(total)==113
 return tuple(total)
masktab={A:cases(A)for ss in MM.values()for A in ss}
def viable(H,wing,ds,pp,nn):
 fixed=[0,1,*wing]+[-1]*8
 for i,q in enumerate(ds):
  if not q:continue
  w=27+i;code=sum((H[w]>>v&1)<<j for j,v in enumerate(wing));qq=pp if q==1 else nn;off=8 if q==1 else 12
  if code not in qq:return False
  if fixed[off+qq.index(code)]>=0:return False
  fixed[off+qq.index(code)]=w
 named=[i for i,w in enumerate(fixed)if w>=0];mask=sum(1<<i for i in named);ms=lambda w:sum((H[w]>>fixed[i]&1)<<i for i in named)
 need={ms(w)for w in range(39)if w not in fixed}; kk=sum(1 for i in range(3)if H[wing[i]]>>wing[i+3]&1)
 for A in MM[kk,pp,nn]:
  if not all((A[i]&mask)==ms(fixed[i])for i in named):continue
  if need<={x&mask for x in masktab[A]}:return True
 return False
if __name__=='__main__':print({k:len(v)for k,v in MM.items()})
