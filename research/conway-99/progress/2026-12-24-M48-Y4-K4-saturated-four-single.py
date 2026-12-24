"""Exact rational replay of the two projection values and clique count."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, lcm
pairs=list(combinations(range(4),2))
def occ(b,k):return b>>k&1


def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(A,x):return [dot(r,x)for r in A]
def inv(M):
 n=len(M);A=[[F(t)for t in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  d=A[i][i];assert d>0;A[i]=[v/d for v in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    t=A[j][i];A[j]=[q-t*v for q,v in zip(A[j],A[i])]
 return [z[n:]for z in A]
def gram(e):
 T=[set(range(4))]+[set(range(4))-{j}for j in range(4)for t in range(3)]+[set(x)for x in pairs]
 A=[[0]*25 for i in range(25)]
 def put(i,j,x):A[i][j]=A[j][i]=x
 for j,h in enumerate([-9,1,2,2,2,2]+[1]*19):put(0,j,-11*h)
 put(1,1,37)
 for j in range(4):
  put(1,2+j,-10)
  for k in range(j,4):put(2+j,2+k,22 if j==k else 8)
 for i,t in enumerate(T):
  put(1,6+i,9 if i<13 else 2)
  for j in range(4):put(2+j,6+i,4-7*(j in t))
  for j in range(i,len(T)):
   if i==j:v=23
   elif t&T[j]:v=2
   else:
    U=t if 0 in t else T[j];v=2-7*occ(e,next(x for x in U if x)-1)
   put(i+6,j+6,v)
 return A


from collections import Counter
from itertools import permutations
from functools import cache
G=inv(gram(0));den=lcm(*(x.denominator for row in G for x in row));I=tuple(tuple(int(den*y)for y in row)for row in G)
S=tuple(frozenset(range(1+3*i,4+3*i))for i in range(4))
old=tuple(frozenset({0}|set.union(*(set(S[j])for j in range(4)if i!=j))|{13+t for t,pa in enumerate(pairs)if i in pa})for i in range(4))
sizes=(9,9,9,9,20,24)
def build(h,L,M,x):
 v=(-22,(4 if h==0 else -3),*[8 if occ(L,k)else 1 for k in range(4)],*[4-7*(t in M)for t in range(19)])
 return v,frozenset(M),tuple(x),L
@cache
def one(i,b):
 a=not b;M={0}|set(S[i])|{13+j for j,pa in enumerate(pairs)if i not in pa and a}
 if a:M.remove(1+3*i)
 return build(0 if a else 2,15^(1<<i),M,[0 if i==k else (3 if a else 4)for k in range(4)]+[0 if a else 5,7 if a else 1])
@cache
def four(M):
 X=[1-sum(occ(M,j)for j,pa in enumerate(pairs)if k in pa)for k in range(4)]
 return build(0,0,{13+j for j in range(6)if occ(M,j)},X+[18-sum(X)-M.bit_count(),4])
@cache
def two(i,j,a,b):
 peers=tuple(k for k in range(4)if k not in(i,j))
 return build(0,sum(1<<k for k in peers),{1+3*i+a,1+3*j+b,13+pairs.index(peers)},[5*int(k in peers)for k in range(4)]+[3,6])
@cache
def projvec(v):return tuple(mv(I,v))
@cache
def inn(r,s):return dot(projvec(r[0]),s[0])
@cache
def pair(r,s):
 u=r[1]&s[1];R=[];a=22*den-inn(r,r);b=22*den-inn(s,s)
 for k in (1,8):
  lo=hi=len(u)
  for j,(p,q,N)in enumerate(zip(r[2],s[2],sizes)):
   ml=max(0,p+q-N);mh=min(p,q)
   if j<4 and k==8 and occ(r[3]&s[3],j):
    A=len(old[j]&u);ml=max(ml,3-A);mh=min(mh,4-A)
   if ml>mh:break
   lo+=ml;hi+=mh
  else:
   x=k*den-inn(r,s)
   if lo<=k<=hi and x*x<=a*b:R.append(k)
 return tuple(R)
# Fraction-free PSD completion, allowing zero pivots only with zero row.
from math import gcd
def okay(M):
 while M:
  a=M[0][0];col=M[0][1:]
  if a<0:return False
  if a==0:
   if any(col):return False
   M=[row[1:]for row in M[1:]];continue
  NN=[[a*v-M[0][i+1]*col[j]for j,v in enumerate(row[1:])]for i,row in enumerate(M[1:])]
  if not NN:return True
  d=0
  for r in NN:
   d=gcd(d,*r)
  if d>1:NN=[[x//d for x in r]for r in NN]
  M=NN
 return True
def walks(rows,base=()):
 n=len(rows);D=[[inn(r,s)for s in rows]for r in rows];P=[[pair(r,s)for s in rows]for r in rows]
 def go(A):
  m=len(A)
  if m==n:yield A;return
  for z in product(*(P[m][k]for k in range(m))):
   AA=tuple(tuple((*r,z[i]))for i,r in enumerate(A))+(tuple((*z,22)),)
   if m<4 and any(AA[i][j]==AA[i][k]==AA[j][k]==1 for i,j,k in combinations(range(m+1),3)):continue
   if not okay([[den*value-D[i][j]for j,value in enumerate(r)]for i,r in enumerate(AA)]):continue
   yield from go(AA)
 return go(base)
@cache
def patterns(b,c):
 def perms(b):return tuple(p for p in permutations(range(3))if b or p[0]==0)
 keys=set()
 for a,z in product(product(range(3),repeat=3),repeat=2):
  if min(len(set(a)),len(set(z)))<2:continue
  keys.add(min(tuple(sorted((t[x],u[y])for x,y in zip(a,z)))for t in perms(b)for u in perms(c)))
 return tuple(sorted(keys))
qset=tuple(k for k in range(64)if all(sum(occ(k,j)for j,p in enumerate(pairs)if i in p)<=1 for i in range(4)))
def allroots():
 res=[]
 for bits in sorted({tuple(sorted(i))for i in product((0,1),repeat=4)}):
  for q in qset:
   rows=tuple([one(i,b)for i,b in enumerate(bits)]+[four(q)])
   for A in walks(rows):
    if all(A[i][4]==(8 if b else 1)for i,b in enumerate(bits)):res.append((bits,q,A))
 return res
roots=allroots(); hist=Counter((sum(bits),q.bit_count())for bits,q,A in roots);assert hist=={(0,0):1,(1,0):2,(2,0):2,(3,0):12,(4,0):10}
print('root Grams by (number B, H* doubles):',sorted(hist.items()))
def ext(rows,G,i,j,bits):
 R=Counter()
 for pat in patterns(bits[i],bits[j]):
  dst=rows+tuple(two(i,j,a,b)for a,b in pat)
  cnt=sum(1 for _ in walks(dst,G))
  if cnt:R[pat]=cnt
 return R
def run():
 tab=Counter();last=[]
 for bits,q,A in roots:
  rows=tuple([one(i,b)for i,b in enumerate(bits)]+[four(q)]);ok=[]
  for i,j in pairs:
   v=ext(rows,A,i,j,bits);ok.append(v)
  nc=sum(bool(z)for z in ok);tab[sum(bits),nc]+=1
  if nc>4:
   assert bits==(1,1,1,1) and all(A[i][j]==8 for i,j in combinations(range(5),2))
   assert all(t=={((0,0),(1,1),(2,2)):84}for t in ok);last.append(nc)
 print('root Gram counts by (B, channels admitting three hosts):',sorted(tab.items()))
 print('all six channels locally open:',last, '84 fills all using all seats in both triples')
 assert last==[6] and len(roots)==27
run()
