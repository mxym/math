from fractions import Fraction as Q
from pathlib import Path
from math import comb
from itertools import product
import json, tempfile, subprocess
P=Path(__file__).resolve().parent
def cols(k):
 for v in (0,1):
  for r in range(1,21):
   for u in range(r+1):
    for d in range(2,min(12,k-1-v)+1):
     if d<=3*r-u<=5*d and 3*r-2*u<=comb(d,2)-max(0,d-6):
      yield r,u,d,v,max(0,d+u-min(12,k-1-v)),max(0,r-18)
      break
def row(k,j):return 168-(14-k)*(13-k)+2*(7-k+j)
glob,records=json.loads((P/'stars.json').read_text());A,B,C=map(Q,glob);assert (A,B,C)==(Q(1660,1237),Q(574,1237),Q(721,2474))
book={(k,j):list(map(Q,p))for k,j,p in records};assert len(book)==len(records)
nc=nr=0
for k in range(4,15):
 cols_k=list(cols(k))
 for j in range(max(0,k-7),k//2+1):
  if(k-2*j and not any(x[3]==0 for x in cols_k))or(2*j and not any(x[3]==1 for x in cols_k)):
   assert(k,j)not in book;continue
  l,b,c0,c1,w,t=book.pop((k,j));nc+=1
  assert 0<=2*l<=A and 0<=2*w<=B and 0<=t<=C
  assert l*row(k,j)+(k-2*j)*c0+2*j*c1<=99
  for r,u,d,v,z,o in cols_k:
   assert r<=l*(r+d)+b*(r-2*u)+c0*(1-v)+c1*v+w*z+t*o;nr+=1
assert nc==30 and not book

assert nc==30 and nr==4876 and 4*A+2*B+C/2==Q(31873,4948)
# Compare old 64D<=9504+16P and the new budget.
assert 9801+Q(31873,4948)*31>9504+16*31 and 9801+Q(31873,4948)*32<9504+16*32
print('exact port rows',nc,nr,'; 4948*64D <= 4948*9801 + 31873P; stronger for integer P>=32 PASS')
