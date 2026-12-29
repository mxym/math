from itertools import product, combinations_with_replacement
from math import comb
D=[(r,a,b,19-r-a-b) for r,a,b in product(range(6),range(5),range(5)) if r<=min(comb(a+1,2),comb(b+1,2)) and 19-r-a-b>=11]
assert max(r for r,a,b,s in D if s>=14)<=1
S=[(r,a,b) for r,a,b,s in D if s==11]
assert set(S)=={(0,4,4),(1,3,4),(1,4,3),(2,2,4),(2,3,3),(2,4,2),(3,2,3),(3,3,2)}
S=[v for v in S if 32-8*v[0]<=2*(9-v[0])+3]
assert {r for r,a,b in S}=={2,3}
assert 25-19>1+1+3>1+1+2
# Ten opposite-tip bins: validate subset upper over every integer histogram with 0..4 contacts, and all subset sizes.
nz=0
for h in combinations_with_replacement(range(5),10):
 if sum(h)!=20 or sum((x-2)**2 for x in h)>6:continue
 for i in range(11):
  assert 2*(sum(sorted(h,reverse=True)[:i])-2*i)<=sum((x-2)**2 for x in h)
 nz+=1
assert all(2*(j-2)<=(j-1)*(j-2) for j in range(11))
# r=2, four near members of the seven F contacts: at most two private-tip joins; three far members.
rx=0
for X in product(range(3),repeat=4):
 if sum(X)>2:continue
 totals=[3-i for i in X];assert sum(totals)>=10 and totals.count(3)>=2
 for A in product(range(4),repeat=3): # two binary tip neighbors per far site
  c=[i.bit_count() for i in A]
  if sum(4-i for i in c)>7:continue
  assert sum(c)>=5 and A.count(3)>=2
  rx+=1
S=[(r,5-a,5-b) for r,a,b in S if r!=2 or a==b==3]
assert set(S)=={(2,2,2),(3,2,3),(3,3,2)}
nf=0
for n3 in range(5):
 for i,j in product(range(min(1,n3)+1),repeat=2):
  normi,normj=8+2*i-n3,8+2*j-n3
  assert normi+normj-2*int(n3==1 and i==j==1)<=16
  nf+=1
ns=0
for dirs in product(range(3),repeat=4):
 u=sum(bool(x) for x in dirs);d=sum(comb(x,2) for x in dirs)
 assert sum(dirs)==u+d
 for v in range(4):
  assert sum(dirs)+v<=3+(u==4)+v*sum(dirs)+d
  ns+=1
print('PASS: %d mixed radius profiles; %d ten-tip histograms; %d marked end-contact cases; roots %s; %d exact norm pairs; %d square occupancies.'%(len(D),nz,rx,sorted(S),nf,ns))
