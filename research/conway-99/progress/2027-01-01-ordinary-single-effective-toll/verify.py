from pathlib import Path
from itertools import combinations,product
A={};exec((Path(__file__).with_name('ordinary.py')).read_text(),A);A=A['A']
for shore in (list(range(8)),list(range(8,16))):
 for t in combinations(shore,3):
  # To share an extra outside neighbor each pair must have at most one
  # common neighbor already in the support.
  assert any((A[i]&A[j]).bit_count()>=2 for i,j in combinations(t,2))
for hb in range(4):
 for hs in product((1,2),repeat=3):
  if sum(hs)==4+hb: assert hs.count(2)==1+hb and ((hs.count(2)==3)==(hb==2))
c=n=0
for r in range(4):
 for u,v in product(range(3),repeat=2):
  for e in product(range(3),repeat=3):
   if sum(e)+r+u+v!=3:continue
   c+=1;assert (u==2)+(v==2)<=1
   if max(u,v)==2:
    n+=1;assert e.count(0)>=2 and e.count(2)==0 and sum(2-i for i in e)>=5
assert n>0
print('PASS 112 ordinary shore triples;',c,'nonnegative height/price words;',n,'effective words; at most one center per pencil; 2/5 owner tariffs')
