from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter
I=range(4);E=list(combinations(I,2));SIG=range(1,15);subs=lambda t,i:bool(t>>i&1)
def mask(z):return sum(1<<i for i in z)
def perm(t,p):return mask([p[i]for i in I if subs(t,i)])
relabel=[[perm(t,p)^b for t in SIG] for p in permutations(I) for b in (0,15)]
def aux(c):
 out={}
 for y in product(range(10-c),repeat=3):
  B={};a=9-c
  for k,val in enumerate(y,1):B[1+(1<<k)]=val;B[15^ (1+(1<<k))]=a-val
  vals=[B[mask([0,j])] for j in range(1,4)]
  for n0 in range(c+1):
   d=2*n0+sum(vals);N=B.copy()
   for i in I:
    w=d-sum(B[mask([i,j])]for j in I if i!=j)
    if w%2 or not(0<=w//2<=c):break
    N[1<<i]=w//2;N[15^(1<<i)]=c-w//2
   else:
    if any(N[1<<i]+N[mask([i,j])] not in (4,5) for i in I for j in I if i!=j):continue
    q=min(tuple(N[t]for t in z) for z in relabel)
    out[q]=1
 return sorted(out)

import sys,time
from functools import lru_cache
from collections import defaultdict
@lru_cache(None)
def permsN(N):
 n=[0,*N]
 return [ [0,*z] for z in relabel if tuple(n[t] for t in z)==N ]
def analyze(c,N):
 n=[72-c,*N];used=[x for x in range(15)if n[x]];sig=used[1:]
 # Orbits under simultaneous endpoint permutations and global sign
 G=permsN(N)
 ku=sorted(set(min(p[x]for p in G)for x in used))
 pairs=[(i,j)for i in I for j in I if i!=j];isd=lambda Y,i,j:int(subs(Y,i) and not subs(Y,j))
 Yp={Y:[t for t,(i,j) in enumerate(pairs) if isd(Y,i,j)] for Y in range(15)}
 idp={(i,j):k for k,(i,j) in enumerate(pairs)}
 DX=list(combinations(I,2))
 opts=[];forms=[];rowidx={};names=[]
 def rc(nm):
  if nm not in rowidx:rowidx[nm]=len(rowidx);names.append(nm)
  return rowidx[nm]
 # Generate group-averaged equalities on a canonical vertex signature type and every aggregated physical adjacency/second moment row.
 for i in used:rc(('n',min(p[i] for p in G)))
 for i,j in combinations(used,2):
  q=min((p[i],p[j])for p in G);r=min((p[j],p[i])for p in G)
  if q!=r:rc(('e',min(q,r)))
 for i in sig:
  for j in sig:
   if i>j:continue
   rc(('w',min(tuple(sorted((p[i],p[j])))for p in G)))
 # All six height constraints, safely aggregate to <=6.
 ni=len(rowidx);rc(('h',))
 def var(X,V,L,H):
  ss=defaultdict(int);ss[('n',min(p[X]for p in G))]+=1
  for jj in used:
   if X==jj or not V[jj]:continue
   q=ordr[X,jj];r=ordr[jj,X]
   if q!=r:ss[('e',min(q,r))]+=(1 if q<r else -1)*V[jj]
  for (i,j),key in second.items():
   ss[key]+=2*V[i]*(V[j]-(i==j))+(int(X==i)*V[j]+int(X==j)*V[i])
  ss[('h',)]=sum(L[idp[i,j]]==3 and subs(X,i)==subs(X,j)for i,j in DX)
  opts.append([ss[k]for k in names]);forms.append((X,tuple(V)))
 ordr={(i,j):min((p[i],p[j])for p in G)for i in used for j in used}
 second={(i,j):('w',min(tuple(sorted((p[i],p[j])))for p in G))for i in sig for j in sig if i<=j}
 rhs=defaultdict(int)
 for i in used:rhs[('n',min(p[i]for p in G))]+=n[i]
 for (i,j),key in second.items():rhs[key]+=4*n[i]*(n[j]-int(i==j))
 rhs[('h',)]=6
 for X in ku:
  UB=[0 if isd(X,i,j) else 4 if isd(X,j,i) else 3 for i,j in pairs]
  L=[0]*12;V=[0]*15
  inds=sorted([t for t in sig if all(UB[k]>0 for k in Yp[t])],key=lambda t:(-len(Yp[t]),n[t]))
  panels=[]
  for trio in combinations(I,3):
   bitX=[subs(X,i)for i in trio]
   if len(set(bitX))<2:continue
   aa=[i for i in trio if bitX.count(subs(X,i))==1][0];J=[i for i in trio if i!=aa]
   maskY=[Y for Y in sig if subs(Y,aa)!=subs(X,aa) and subs(Y,J[0])==subs(Y,J[1])==subs(X,aa)]
   panels.append(maskY)
  def rec(h,total):
   if h==len(inds):
    if any(L[idp[i,j]]-L[idp[j,i]]!=-4*(int(subs(X,i))-int(subs(X,j))) for i,j in DX):return
    if any(not 2<=sum(V[t]for t in m)<=3 for m in panels):return
    V[0]=14-total;var(X,V,L,None);return
   Y=inds[h];m=min(n[Y]-int(X==Y),14-total,*[UB[k]-L[k]for k in Yp[Y]]); 
   for z in range(m+1):
    V[Y]=z
    rec(h+1,total+z)
    for k in Yp[Y]:L[k]+=1
   for k in Yp[Y]:L[k]-=m+1
   V[Y]=0
  rec(0,0)
 return names,opts,[rhs[k] for k in names],forms
prices={(1,0):[0, 0, 0, 3, 0, 0, -1, 0, 0, 0, -1, 0, 0, 0, 0],
(1,1):[0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, -1, 0, 0, -1, 0, 0],
(2,0):[6, 6, 6, 6, 6, 6, -1, 0, 17, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 1, 0, 0, 0, -1, -1, -5, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 3],
(3,0):[6, 6, 6, 6, -9, 9, 6, 0, 0, 0, 0, 0, -16, 0, 16, 1, -5, 13, 2, 0, -2, -4, 0, -1, -2, 0, 19],
(3,1):[8, 8, 8, 8, 8, 8, -13, 4, 0, 11, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -7, 6, 6, -3, 19, 5, 16, 6, -4, 0, 2, 0, -6, -8, 7, -1, 0, 0, -1, -1, -2, -5, 0, 13],
(4,0):[5, 5, 5, -700, 5, 5, 5, -3, -11, 0, 21, 11, 3, 0, 0, 0, 0, 0, 0, -26, 0, 0, 0, 0, 0, 0, 0, 50, 0, 0, 0, 0, 0, 107, 0, 7, 0, 0, 135, 0, 6, -12, 11, 0, 18, 18, -11, 0, 1, -11, 7, 2, -24, -11, -23, 0, 26, 46, -10, 5, 3, 0, -28, 27, 0, 7],
(5,1):[10, 727, -1697, -229, 10, 10, 102, 0, -34, 0, 0, 0, -34, 0, 0, 0, 0, 0, 68, 0, 0, 0, 0, 0, 0, 16, 24, -8, -24, 3, 0, 28, -63, -15, -34, 14, 15, 3, 0, 18, 6, 5, -10, 56, 21, 0, 0, 0, -3, 0, 0],
(8,0):[514, 10, 10, -2393, -3044, -14557, 0, 179, 77, -143, -504, 0, 0, 0, -56, 0, -70, 0, 0, 0, 0, 0, 0, 0, 370, -283, 577, 311, 0, 141, 0, 109, -289, -19, -199, 120, 0, 292, 298, 0, 0, 114, 39, 33, -150, 0],
(9,0):[0, 24, -36, 0, 0, 0, -12, 0, 0, 0, 0, 1, 0, 0]}
def run():
 assert [len(aux(c))for c in range(10)]==[0,2,1,2,1,2,1,2,1,1]
 passed=[]
 for c in range(10):
  for i,N in enumerate(aux(c)):
   if (c,i) not in prices:continue
   cols,A,b,_=analyze(c,N);p=prices[c,i]
   assert len(p)==len(b) and p[-1]>=0
   rhs=sum(x*y for x,y in zip(p,b))
   assert rhs<0 and all(sum(x*y for x,y in zip(p,row))>=0 for row in A)
   print(c,i,len(A),rhs);passed.append((c,i))
 assert len(passed)==9
 assert [(c,i)for c in range(10)for i in range(len(aux(c)))if(c,i)not in passed]==[(5,0),(6,0),(7,0),(7,1)]
 print("PASS: 14 physical station classes; 13 palettes; 9 integer separations; 4 not excluded.")
if __name__=='__main__':run()
