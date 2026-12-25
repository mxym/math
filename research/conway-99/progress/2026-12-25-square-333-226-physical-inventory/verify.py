import json
from pathlib import Path
from fractions import Fraction
from itertools import product
from math import comb
from eight import sel
from nine import boards
import cone8,cone9
H=Path(__file__).resolve().parent
def check(B,cols,d):
 y=dict(d);assert len(y)==len(d) and all(type(i)==type(w)==int and 0<=i<len(B) and w for i,w in d)
 assert sum(B[i]*w for i,w in d)<0
 assert all(sum(y.get(i,0)for i in c)>=0 for c in cols)
 return len(cols)
def check_rank_and_stock():
 # 4 ten-sets, choose 4 each. Whole m-set distance budget.
 def R(m):
  q,r=divmod(4*m,10);return 2*(4*m*m-(10-r)*q*q-r*(q+1)**2)
 assert R(26)<10*comb(26,2) and R(8)<11*comb(8,2) and R(16)-10*comb(16,2)==24
 # Gram of five anchors 3I+J; inverse 5(I-J), det4. Required norms at the sixth coordinate.
 k0=[1]*5;proj=lambda a,b:5*(sum(i*j for i,j in zip(a,b))-sum(a)*sum(b))
 for x in product(range(3),repeat=5):
  s=sum(x);k=[1-t for t in x]
  if s<=2:assert ((4-proj(k,k))%7 in (0,1,2,4))==(s==1)
 for a,b in product(range(5),repeat=2):
  ka=k0[:];kb=k0[:];ka[a]=0;kb[b]=0
  for z in (-1,1):
   r=10+((4-(proj(ka,kb)+z)-10)%7)
   assert 12<=r<=16
 assert min(3*11-2*c+2*comb(c,2)for c in range(12))==31
 # at the 16 extremum: centered difference subspace of each group of four is nondegenerate.
 assert 4**3*4%7!=0
 # Price by internal triangles for a 444.
 for t in range(12):
  E=264+6*t; E00=max(0,E-24*t-12*(11-t))
  upper=(55*30-30*(11-t)-E00)//4
  assert upper<=297+9*t<=396
 return R(16)
def main():
 c=dict(json.loads((H/'eight.json').read_text()));E=[0,0,0];T=0
 for j,(_,_,_,core,table)in enumerate(sel()):
  E[0]+=1;b,cl=cone8.matrix(core,table)
  if min(b)<0:E[1]+=1;assert str(j)not in c
  else:T+=check(b,cl,c.pop(str(j)));E[2]+=1
 assert E==[288,254,34] and not c
 c=dict(json.loads((H/'nine.json').read_text()));N=[0,0,0];V=0
 for j,(_,core,ok)in enumerate(boards()):
  N[0]+=1
  if not ok:N[1]+=1;assert str(j)not in c
  else:b,cl=cone9.matrix(core);V+=check(b,cl,c.pop(str(j)));N[2]+=1
 assert N==[1296,1270,26] and not c
 check_rank_and_stock()
 print('PASS square-wing obstructions: radius 8',E,T,'columns; radius 9',N,V,'columns. Fixed square true-226 stock <=25 (rank38 <=15, no-020 <=7); <=396 candidate ends per 444.')
if __name__=='__main__':main()
