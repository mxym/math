import itertools as I
from collections import Counter
def grank(B,p=7):
 A=[r[:]for r in B];n=len(A);d=1;ra=0
 for j in range(n):
  k=next((k for k in range(ra,n)if A[k][j]%p),None)
  if k is None:continue
  if k!=ra:A[k],A[ra]=A[ra],A[k];d=-d
  z=A[ra][j]%p;d=d*z%p
  for k in range(ra+1,n):
   t=A[k][j]*pow(z,-1,p)%p
   A[k]=[(a-t*b)%p for a,b in zip(A[k],A[ra])]
  ra+=1
 return ra,d if ra==n else 0
def goodsets(S):
 shares=[x&y for x,y in I.combinations(S,2)]
 for a,b,c in I.combinations(S,3):
  w=a&b&c
  if w.bit_count()==1 and all(x&y==w for x,y in I.combinations((a,b,c),2)):return False
 if any((a&b&c&d).bit_count()>=2 for a,b,c,d in I.combinations(S,4)):return False
 return True
def inverse(M):
 n=len(M)
 A=[r[:]+[int(i==j)for j in range(n)] for i,r in enumerate(M)]
 for i in range(n):
  k=next(k for k in range(i,n)if A[k][i]%7);A[k],A[i]=A[i],A[k]
  v=pow(A[i][i]%7,-1,7);A[i]=[u*v%7 for u in A[i]]
  for j in range(n):
   if j!=i:
    v=A[j][i];A[j]=[(a-v*b)%7 for a,b in zip(A[j],A[i])]
 return [r[n:] for r in A]
def sols(old):
 n=len(old);M=[[0 if i==j else 1<<(old[i]&old[j]).bit_count() for j in range(n)]for i in range(n)]
 r=grank(M)[0]; k=6-r
 if k==0:return
 I0=next(qq for qq in I.combinations(range(n),r)if grank([[M[i][j]for j in qq]for i in qq])[1])
 H=[[M[i][j]for j in I0]for i in I0];inv=inverse(H);dt=grank(H)[1]%7;D=[1]*(k-1)+[dt];other=[i for i in range(n)if i not in I0]
 vtx=list(I.product(range(7),repeat=k))
 def dot(a,b):return sum(z*u*v for z,u,v in zip(D,a,b))%7
 def solve(v):return [sum(a*b for a,b in zip(t,v))%7 for t in inv]
 def prod(w,c):return sum(y*z for y,z in zip(w,c))%7
 basis=[([M[i][j]for j in I0],solve([M[i][j]for j in I0]))for i in range(n)]
 remain={i:[h for h in vtx if (dot(h,h)+prod(*basis[i]))%7==0]for i in other}
 orig=[]
 for q in I.combinations(range(12),4):
  b=sum(1<<v for v in q);h=[(b&t).bit_count()for t in old]
  if max(h)>2 or not goodsets(old+[b]):continue
  P=[1<<t for t in h]; w=[P[j]for j in I0];c=solve(w);rem=tuple(h for h in vtx if (dot(h,h)+prod(w,c))%7==0)
  if rem:orig.append((b,w,c,rem,P))
 known=set()
 rr_seen=set()
 for rr in I.product(*(remain[i]for i in other)):
  if len(other)==1:
   # By Witt extension, vectors of the same fixed norm and the same zero status are equivalent.
   zkey=any(rr[0]);
   if zkey in rr_seen:continue
   rr_seen.add(zkey)
  if any((dot(rr[a],rr[b])+prod(basis[i][0],basis[j][1]))%7!=M[i][j]for a,i in enumerate(other)for b,j in enumerate(other[:a])):continue
  # For cutoff symmetry, use exactly the same set of allowed coordinates rather than restricting by a hypothetical orbit.
  A=[(b,w,c,h)for b,w,c,vs,P in orig for h in vs if all((dot(h,v)+prod(w,basis[i][1]))%7==P[i] for i,v in zip(other,rr))]
  R=tuple((b,h)for b,w,c,h in A)
  if R in known:continue
  known.add(R);yield old,A,dot
import sys,json
def short_sheets(base=(7,11)):
 from collections import Counter
 L=[];out=[];deg=[4-sum(b>>i&1 for b in base)for i in range(4)]
 def rec(lo,deg):
  if not any(deg):
   col=[0]*(12-len(L))+L+list(base)
   old=[sum(1<<i for i,c in enumerate(col)if c>>j&1)for j in range(4)]
   if max((a&b).bit_count()for a,b in I.combinations(old,2))>2 or not goodsets(old):return
   out.append((col,old));return
  for c in range(lo,15):
   d=[z-(c>>i&1)for i,z in enumerate(deg)]
   if min(d)<0:continue
   L.append(c);rec(c,d);L.pop()
 rec(1,deg)
 return out
def matching_reps(col,old):
 # indices 12,13 are the two degree-three terminals, not necessarily mates;
 # common two true fields mean they cannot be mates.
 # All 14 coordinates free under column blocks, even anchors can be permuted with identical columns.
 counts=Counter(col);vals=list(sorted(counts));left=[counts[s]for s in vals];indices={s:[i for i,z in enumerate(col)if z==s]for s in vals}
 pairs=[(a,b)for a in range(len(vals))for b in range(a,len(vals))if not(vals[a]&vals[b])]
 used=[]; 
 def rec(k):
  if not any(left):
   queue={s:l.copy() for s,l in indices.items()};m=[]
   for a,b in used:m.append((queue[vals[a]].pop(),queue[vals[b]].pop()))
   mate={a:b for i,j in m for a,b in [(i,j),(j,i)]}
   if all(any(a>>i&1 and b>>mate[i]&1 for i in range(14)) for a,b in I.combinations(old,2)if(a&b).bit_count()==1):
    yield m
   return
  if k>=len(pairs):return
  a,b=pairs[k];z=min(left[a],left[b])if a!=b else left[a]//2
  for d in range(z+1):
   left[a]-=d;left[b]-=d;used.extend([(a,b)]*d)
   yield from rec(k+1)
   if d:del used[-d:]
   left[a]+=d;left[b]+=d
 yield from rec(0)
def perms(col):
 P=[(0,1,2,3),(1,0,2,3),(0,1,3,2),(1,0,3,2)]
 return [tuple(sum(1<<p[i]for i in range(4)if c>>i&1)for c in col)for p in P]
def shape(c):return tuple(sorted(c[:12])),tuple(sorted(c[12:]))
if __name__=='__main__':
 lo=int(sys.argv[1])if len(sys.argv)>1 else 0;hi=int(sys.argv[2])if len(sys.argv)>2 else 9999
 choices=short_sheets();seen=set();cnt=Counter()
 for col,old in choices:
  ck=min(shape(c)for c in perms(col))
  if ck in seen:continue
  seen.add(ck);idx=len(seen)-1
  if not lo<=idx<hi:continue
  M=list(matching_reps(col,old))
  if not M:continue
  diag0=[[0 if i==j else 1<<(old[i]&old[j]).bit_count() for j in range(4)]for i in range(4)]
  rank=grank(diag0)[0]
  cnt[rank]+=len(M);print('sheet',idx,rank,len(M),file=sys.stderr,flush=True)
  if 'count' in sys.argv:continue
  for old,F,dot in sols(old):
   if not F:continue
   k=len(F[0][3]);diag=[dot([int(i==j)for j in range(k)],[int(i==j)for j in range(k)])for i in range(k)]
   print(json.dumps([idx,0,old,F,diag,M],separators=(',',':')),flush=True)
 assert (len(choices),len(seen))==(58,25)
 if lo==0 and hi>=25:assert cnt=={3:733,4:620}
 print('SUMMARY',len(choices),len(seen),cnt,file=sys.stderr)
