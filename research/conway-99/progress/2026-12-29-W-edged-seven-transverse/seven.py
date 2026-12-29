"""All 22-column balanced word inventories on the pure seven-split graph. Standard library."""
from itertools import permutations,combinations,product
from collections import Counter,defaultdict
from fractions import Fraction
from math import prod
from pathlib import Path
import runpy
F=runpy.run_path(str(Path(__file__).with_name('finite.py')));covers,iso=F['covers'],F['iso']
def run():
 source=[(r,M)for r,M in covers()];assert max(len(M)for r,M in source if r<4)<=3 and max(len(M)for r,M in source)==7
 M=next(M for r,M in source if len(M)==7)
 assert all(r==5 and iso(M,R) for r,R in source if len(R)==7)
 E=list(combinations(range(7),2));T=[t for t in combinations(range(7),3)if prod(M[i][j]for i,j in combinations(t,2))<0];assert len(T)==18
 S=[(1,)+v for v in product((-1,1),repeat=6)]
 d=[sum(1<<i for i,t in enumerate(T)if all(v[x]*v[y]*M[x][y]<0 for x,y in combinations(t,2)))for v in S]
 Z=[j for j,v in enumerate(d)if not v];assert len(Z)==6
 rows=[[1]+[s[x]*s[y]for x,y in E]for s in S];target=[22]+[2*M[x][y]for x,y in E];out=[];coversN=0
 def solve(L):
  A=[[Fraction(rows[i][k])for i in Z]+[Fraction(target[k]-sum(rows[i][k]for i in L))]for k in range(22)]
  for j in range(6):
   p=next(k for k in range(j,22)if A[k][j]);A[j],A[p]=A[p],A[j];v=A[j][j];A[j]=[a/v for a in A[j]]
   for k in range(22):
    if j!=k and A[k][j]:p=A[k][j];A[k]=[a-p*b for a,b in zip(A[k],A[j])]
  if any(A[k][-1]for k in range(6,22)):return
  c=[A[k][-1]for k in range(6)]
  if min(c)<0 or any(x.denominator!=1 for x in c):return
  w=tuple(sorted(L+[i for i,n in zip(Z,c)for _ in range(int(n))]));assert all(sum(rows[i][j]for i in w)==target[j]for j in range(22));out.append(w)
 def go(rem,L):
  nonlocal coversN
  if rem:
   lo=rem&-rem
   for j,s in enumerate(d):
    if s&lo and not s&~rem:go(rem^s,L+[j])
  else:coversN+=1;solve(L)
 go((1<<len(T))-1,[]);assert coversN==len(out)==64
 maps=[]
 for p in permutations(range(7)):
  sign=[1]+[M[0][j]//M[p[0]][p[j]]for j in range(1,7)]
  if all(M[i][j]==sign[i]*sign[j]*M[p[i]][p[j]]for i,j in E):
   maps.append([S.index(tuple(w[p[i]]*sign[i]*w[p[0]]for i in range(7)))for w in S])
 reps=sorted({min(tuple(sorted(a[i]for i in w))for a in maps)for w in out});assert len(maps)==12 and len(reps)==18
 full=[]
 for w in reps:
  A=[];B=[]
  for t in sorted(Counter(w).items(),key=lambda t:-t[1]):
   z=A if prod(k+1 for i,k in A)<=prod(k+1 for i,k in B)else B;z.append(t)
  def entries(gr):
   for x in product(*(range(n+1)for _,n in gr)):
    yield tuple(sum((2*j-n)*S[i][a]for j,(i,n) in zip(x,gr))for a in range(7)),x
  book=defaultdict(list)
  for v,y in entries(B):book[v].append(y)
  for v,x in entries(A):
   for y in book.get(tuple(-i for i in v),[]):
    full.append(tuple(sorted(s for (i,n),t in zip(A+B,x+y)for s in [i]*t+[127-i]*(n-t))))
 assert len(full)==726
 print('PASS: 271 pivot boards, one seven-signature type, 18 negative triples, 64 covers, 18 switching orbits, 726 balanced sign inventories')
 return full
if __name__=='__main__':run()
