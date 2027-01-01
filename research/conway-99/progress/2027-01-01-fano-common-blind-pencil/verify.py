from fractions import Fraction as Q
from itertools import product
def g(s,z,w):return s+4*z+4*w-Q(176,9)
assert [g(*t)for t in [(14,0,15),(1,3,3),(2,2,2),(4,2,5)]]==[Q(x,9)for x in (490,49,-14,112)]
assert Q(14,9)**2/Q(28,63)==Q(49,9)
assert [g(*t)-Q(49,9)for t in [(14,0,15),(1,3,3),(2,2,2),(4,2,5)]]==[49,0,-7,7]
# Minimise the exact sum of squares of twelve odd integers of sum 28.
# Beyond |v|=9 the putative minimum 76 is already exceeded.
p={0:(0,())}
for _ in range(12):
 n={}
 for s,(v,row) in p.items():
  for a in range(-9,10,2):
   t=s+a;vv=v+a*a;r=tuple(sorted((*row,a)))
   if t not in n or vv<n[t][0]:n[t]=vv,r
   elif vv==n[t][0]:assert r==n[t][1]
 p=n
assert p[28]==(76,(1,)*4+(3,)*8)
assert 84+48+(76-12)==196
assert -7-46+29+3*8==0
assert (49+46+29+9*8)==196
assert [(u+(16-u)//2)for u in range(2,17,2)]==list(range(9,17))
# Check the matched-tip inverse and the remote Schur entries in exact arithmetic.
from itertools import combinations
from math import ceil
K=[[27*(i==j)-9*(i^1==j)+1 for j in range(14)]for i in range(14)]
inv=[[24*(i==j)+8*(i^1==j)-1 for j in range(14)]for i in range(14)] # 576 times inverse
assert all(sum(K[i][v]*inv[v][j]for v in range(14))==576*(i==j)for i,j in product(range(14),repeat=2))
labels=[(i,j)for i,j in combinations(range(14),2)if (i^1)!=j]
for i,y in enumerate(labels):
 C=[sum((1-9*(v in y))*inv[v][z]for v in range(14))for z in range(14)]
 for j,z in enumerate(labels):
  c=sum(C[v]*(1-9*(v in z))for v in range(14));l=len(set(y)&set(z));m=len({v^1 for v in y}&set(z))
  assert 8*(576*(27*(i==j)+1)-c)==9*576*(24*(i==j)+2-3*l-m)
bounds=[]
for t in range(2,6):
 l,p,j=8-t,2+2*t,max(0,4-t);D=18*l+2*l*l-16*j
 bounds.append(ceil((Q(14*l*l*p*p,D)-7*p*(8-p))/14))
assert bounds==[3,13,26,42]
print('PASS: common blind Gram; 12 odd entries, unique minimum 76; 84 positions; seven/eight blue tests')
