from itertools import combinations
from math import comb
from collections import Counter
def partitions(n,lo=2):
 if not n:yield ()
 for i in range(lo,n+1,2):
  for p in partitions(n-i,i):yield (i,*p)
def test(p):
 l=[i^1 for i in range(12)];r=l[:];t=0
 for d in p:
  for i in range(0,d,2):
   a=t+(i-1)%d;b=t+i;r[a]=b;r[b]=a
  t+=d
 slots=[(u,j)for u in range(12) if l[u]!=r[u] for j in [l[u],r[u]]]
 n=len(slots)
 degrees=[]
 for u,v in slots:
  degree=sum(u==i or v==j or l[u]==i or r[v]==j or u==j or v==i for i,j in slots if (i,j)!=(u,v))
  degrees.append(degree)
 assert all(x==6 for x in degrees)
 assert n==24-4*p.count(2)
 for m in range(n+1):
  q=max(0,comb(m,2)-3*m,comb(n,2)-3*n-(n-m)*max(0,n-7))
  assert 2*q>=37*m-480
 return n+1
def arithmetic():
 cnt=0
 for h in (0,1,3):
  for e in range(20):
   for p in range(9+h):
    for q in range(9+h):
     ER=e+h-p-q
     if not 1<=ER or 2*ER>8-h:continue
     L=16+p+q-2*e
     if L<2:continue
     assert e+(L-2)+(ER-1)==13+h
     assert (e-q)+(L-(8-q+h))+ER==8
     assert (e-p)+(L-(8-p+h))+ER==8
     if h==0:assert 1<=e<=13 and 1<=e-p-q<=4
     cnt+=1
 return cnt
pp=list(partitions(12));assert len(pp)==11
n=sum(map(test,pp))
assert 37*7944-240*693==127608
for s in range(21,25):
 upper=30-s
 assert (upper==9 if s==21 else upper<9)
 assert (26-s<4)==(s>=23)
hits=0
# Distinct/different root overlap counts (0,1,2 per sign) and common
# negatives.  Each side must cover the other's edge and at least one
# signed root at any hit.  A unique common negative is shared by both
# marked edges, and then fixes both signed neighbors.
for s in range(17,25):
 for a in range(3):
  for b in range(3):
   for k in range(27-s):
    r=30-s-a-b-k
    if r not in (9,10,11) or k==0 or not a+b:continue
    if k==1 and not(a and b):continue
    assert r<=27-s
    assert s<19 and (s<18 or r==9)
    hits+=1
print('PASS',len(pp),'complete two-wing matching partitions,',n,'occupancy rows,',arithmetic(),'incidence cases;',hits,'transverse hit rows; 127608 h0 sources; high-axis radii 17..24')
