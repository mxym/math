from itertools import product
from math import comb
def rows(e):
 for c,g,a in product(range(12),range(5),range(23)):
  b=11-e-c-g
  if not 0<=b<=a or a<4+(not e):continue
  if 3*a-2*b>comb(c,2)-max(0,c-6) or 3*a>comb(c+b,2)-max(0,c+b-6) or 3*a>(5-e)*c+b:continue
  R=35-(11-e-g)-2*a
  if any(R<4*x+2*y-comb(x+y,2)for x in range(e+g+1)for y in range(b+1)):continue
  yield a,b,c,g
def verify():
 data=[list(rows(e))for e in (0,1)]
 assert list(map(len,data))==[99,83]
 for e,r in enumerate(data):
  assert all(c>=4 and a-c<=1+int(e==0 or c in (4,8))for a,b,c,g in r)
  assert all(a==b==6 or a==b==5 or (a==4 and b>=3)for a,b,c,g in r if c==4)
  for a,b,c,g in r:
   if c==8 and a-c==2 and e:assert (b,g)==(2,0)
   if c in (5,7) and a-c==2 and not e:assert g==0
   if c in (5,7) and a-c==1 and e:assert g<=1
 # Check the two analytic local population deductions a second way.
 # X = number of other paired degree-four low (a<=4) tips; L = paired fives.
 for L,X,h in product(range(11),repeat=3):
  if L+X+h>10 or 14+h-X<18 or 60-L-X+3*h>70:continue
  assert L>=2
 # If a paired six is the only degree-four tip, find all degree vectors allowed by totals.
 from itertools import combinations_with_replacement as cwr
 count=0
 for z in cwr(range(5,12),11):
  if sum(z)!=66 or sum(c>=7 for c in z)<4:continue
  for i,j in __import__('itertools').combinations(range(11),2):
   # i,j are unmatched among z; do not assume their roles in advance.
   s=[[(a,g)for a,b,c,g in data[int(u not in (i,j))]if c==v] for u,v in enumerate(z)]
   if any(not x for x in s) or 6+sum(max(a for a,g in x)for x in s)<88:continue
   count+=1
   assert z==(5,5,5,5,5,5,5,7,8,8,8) and i<8 and j<8
   assert 6+sum(max(a for a,g in x)for x in s)==88
   assert sum(max(g for a,g in x if a==max(t for t,_ in x))for x in s)<=6
 assert count>0
 print('local types unmatched/paired 99/83; isolated-six degree/role masks',count)
if __name__=='__main__':verify()
