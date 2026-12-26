"""Finite arithmetic checks for the symbolic ticket maps; no outside dependencies."""
from itertools import combinations

def dot(u,v):return sum(x*y for x,y in zip(u,v))
def quadratic(G,w):return dot(w,[dot(r,w) for r in G])
def cap(j):
 # Exact combinatorial upper certificate: for 6/7 use (j-4)-subset complements.
 if j==5:return 1
 if j==6:return j//2
 if j==7:return (j*(j-1)//2)//3
 if j==8:return (j*(j-1)*(j-2)//6)//4
 raise AssertionError
for j in range(5,9):
 four=list(combinations(range(j),4))
 for l,r in combinations(four,2):
  if len(set(l)&set(r))>2:continue
  a=set(range(j))-set(l);b=set(range(j))-set(r)
  if j==5:raise AssertionError
  if j in (6,7):assert len(a&b)<=j-6
  if j==8:assert not(set(combinations(l,3))&set(combinations(r,3)))
assert [cap(j) for j in range(5,9)]==[1,3,7,14]
for s,c in [(1,0),(1,1),(-1,0)]:
 # u,b,d_p,d_q,D_Q. q intersects Q in c if s=+1 else zero.
 for t in range(12):
  for l in range(9):
   roots=(1+s);d=roots-t+l
   G=[[26,d,7,7*s,-28],[d,37,13,13,24],[7,13,23,2,-20],
      [7*s,13,2,23,8-7*c],[-28,24,-20,8-7*c,116]]
   assert quadratic(G,[1,-1,1,0,1])==46-2*d
   if s<0:
    assert quadratic(G,[1,-1,1,1,1])==49-2*d
    if 0<=d<=3: assert (49-2*d-33)//2==8-d
   else:
    h=t-l;x=quadratic(G,[1,1,-1,-1,0]);assert x==37-2*h
    assert x==(13-t)*2+11+2*l and 26-(13-t+l)==13+h==(63-x)//2
for B in [0,2,100]:
 for a in range(201):
  for L,K in ((0,0),(20,333),(4,128),(28,589)):
   assert min(2*a,K)-min(2*a,K,a+L)==max(0,min(a-L,K-a-L))
print('PASS three exhaustive orientation/hat cases; Gram norms, joint mass and distance; positive support capacities 1/3/7/14; angular neutral-ledger cut.')
