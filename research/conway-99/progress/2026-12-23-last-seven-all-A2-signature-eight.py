import itertools,math
from fractions import Fraction
from collections import Counter
from functools import cache
def r7(A):
 B=[list(v)for v in A];nr=0
 for j in range(len(B[0])):
  k=next((i for i in range(nr,len(B))if B[i][j]%7),None)
  if k==None:continue
  B[k],B[nr]=B[nr],B[k];inv=pow(int(B[nr][j])%7,-1,7)
  for i in range(nr+1,len(B)):
   c=B[i][j]*inv%7
   if c:
    for p in range(j,len(B[i])):B[i][p]=(B[i][p]-c*B[nr][p])%7
  nr+=1
  if nr==len(B):break
 return nr

def cfree(n,dmin):
 if n==0:yield [];return
 for D in range(n):
  if D*n<2*dmin:continue
  for h in range(D//2+1):
   out=n-1-D
   for tags in itertools.combinations_with_replacement(range(D+1),out):
    base=D+h+sum(t!=0 for t in tags)
    if base+out*(out-1)//2<dmin:continue
    rad=[0]*n
    def join(i,j):
     rad[i]^=1<<j;rad[j]^=1<<i
    for j in range(1,1+D):join(0,j)
    for j in range(h):join(2*j+1,2*j+2)
    for i,t in enumerate(tags,D+1):
     if t:join(i,t)
    if any(y.bit_count()>D for y in rad):continue
    pairs=list(itertools.combinations(range(1+D,n),2))
    def rec(k,ne):
     if ne+len(pairs)-k<dmin:return
     if k==len(pairs):yield rad.copy();return
     a,b=pairs[k]
     if max(rad[a].bit_count(),rad[b].bit_count())<D and not any(rad[b]>>i&1 and (rad[a]&rad[i]) for i in range(n)) and not any(rad[a]>>i&1 and (rad[b]&rad[i]) for i in range(n)):
      join(a,b);yield from rec(k+1,ne+1);join(a,b)
     yield from rec(k+1,ne)
    # No initial C4: external vertices have at most one root neighbor and no outer adjacency.
    yield from rec(0,base)
def sfscan(m,k,e):
 q=Fraction(360-18*e-(2*k-10)**2,63);cnt=Counter();ex=[]
 for d in range(3):
  n=m-2*d;emin=math.ceil((q*m*m-10*m-6*d)/4)
  if n<0:continue
  for adj in cfree(n,max(0,emin)):
   full=adj+[0]*(2*d)
   G=[[10 if i==j else 2 if (full[i]>>j)&1 else 3 if min(i,j)>=n and (i-n)//2==(j-n)//2 else 0 for j in range(m)]for i in range(m)]
   cg=[[G[i][j]-G[0][i]-G[0][j]+10 for j in range(1,m)]for i in range(1,m)]
   cnt['seen']+=1
   if r7(cg)>6:continue
   cnt['rank']+=1;ex.append((d,full,G))
 return cnt,ex
def seven_min(G,k,e):
 s=2*k-10
 return min(70+2*sum(G[i][j]for i,j in itertools.combinations(sub,2))-7*(40-2*e)+2*s*s for sub in itertools.combinations(range(len(G)),7))
if __name__=='__main__':
 out=[]
 for k,e in enumerate((0,4,8,12,14,14)):
  count,ex=sfscan(9,k,e)
  sc=Counter(seven_min(G,k,e)for d,gr,G in ex)
  assert not ex or k==4 and max(sc)<22
  out.append((count['seen'],count['rank'],dict(sc)))
 assert out==[(0,0,{})]*4+[(3673,16,{18:8,10:4,6:4}),(138,0,{})]
 print('PASS',out)
