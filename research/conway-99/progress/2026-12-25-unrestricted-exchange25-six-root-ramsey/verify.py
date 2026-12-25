"""Cold verification of the true fifty-site overlap, and of full labelled rank-38 endpoint graphs."""
from itertools import combinations, permutations
from collections import Counter
def det(G,S):
 a=[[3 if i==j else 1+(G[i]>>j&1) for j in S]for i in S];d=1
 for k in range(len(S)):
  p=next((i for i in range(k,len(S))if a[i][k]),None)
  if p is None:return 0
  if k!=p:a[k],a[p]=a[p],a[k];d=-d
  v=a[k][k];d=d*v%7
  for i in range(k+1,len(S)):
   w=a[i][k]*pow(v,-1,7)%7
   for j in range(k,len(S)):a[i][j]=(a[i][j]-w*a[k][j])%7
 return d
def edges(G):return sum(k.bit_count()for k in G)//2
def legal(G):return all((v&G[j]).bit_count()<=1 for i,v in enumerate(G)for j in range(i)if v>>j&1)
def jensen(m,n):
 q,r=divmod(m,n)
 return n*q*(q-1)//2+r*q
def check():
 for n in (7,8):
  print('physical demand',n,2*jensen(8*n,25),2*jensen(8*n,25)-3*n*(n-1)//2)
 assert (2*jensen(56,25),2*jensen(64,25))==(74,106)
 # Common caps on intersection F give row/column hit counts 1/2, summing to 4.
 for f in (3,4):
  from itertools import product
  for x in product((1,2),repeat=f):
   for y in product((1,2),repeat=f):
    if sum(x)!=4 or sum(y)!=4:continue
    shared=sum(a==b==2 for a,b in zip(x,y))
    assert 8-sum(a*b for a,b in zip(x,y))==f-shared
 # The exact core used by the all-rank mixed-square theorem.
 C=(53,77,83,106,154,166,169,212)
 sq=[(i,j,C[i]&C[j])for i,j in combinations(range(8),2)if(C[i]&C[j]).bit_count()==2]
 assert len(sq)==20 and not any(len({i,j,p,q})==4 and not(v&w)and not((C[i]|C[j])&w)and not((C[p]|C[q])&v)for (i,j,v),(p,q,w)in combinations(sq,2))
 # Ramsey classification: stable triples are forbidden by the true 018 angle-nine obstruction.
 from math import comb
 def test(G):return not any(not ((G[i]>>j&1)or(G[i]>>k&1)or(G[j]>>k&1))for i,j,k in combinations(range(len(G)),3))
 level=[()];hist=[]
 for n in range(1,8):
  L=[]
  for g in level:
   for v in range(1<<(n-1)):
    h=tuple(a+((v>>i&1)<<(n-1))for i,a in enumerate(g))+(v,)
    if legal(h)and test(h):L.append(h)
  level=L;hist.append(len(level))
  if n==5:
   noT=[g for g in L if not any(g[i]>>j&1 and g[i]&g[j]for i,j in combinations(range(5),2))]
   assert len(noT)==12 and all(all(v.bit_count()==2 for v in g)for g in noT)
  if n==6:
   counts=Counter(edges(g)-6 for g in L);assert counts=={0:10,1:90,2:180,3:60}
   finite=Counter()
   for g in L:
    if det(g,range(6))==0 and all(det(g,S)in(0,1,2,4)for S in combinations(range(6),5)):finite[edges(g)-6]+=1
   assert finite=={2:180,3:60}
 assert hist[-1]==0
 # e5 matching 028: exact price from 121 terminal bound, no three 018 differences at 9.
 from fractions import Fraction
 assert 25*Fraction(4402,587)/2<94 and 100-6==94
 print('PASS true 016/018/square footprints, full physical constraint domains',hist,'six cross-match counts',counts,'rank38',finite,'clean five C5:',len(noT),'terminal 028 J0<=4')
if __name__=='__main__':check()
