"""Exact double-inverse parameters. Zhang, Yongxian."""
from itertools import combinations, product
from math import comb
def f(k):return (k-2)*(k-3)//2
for e in range(100):
 for w in range(60):
    sumk=210-4*e
    sumk2=294-9*e-w
    assert sumk2-2*sumk+3*57==45-e-w
assert all(f(k)>=0 for k in range(15))
# equal e on the two 9-sites; minimum wedges for degree sum 2e
def minw(e):
 d,r=divmod(2*e,9)
 return (9-r)*comb(d,2)+r*comb(d+1,2)
assert max(e for e in range(37)if e+2*minw(e)<=9)==5
out=[]
for n22,n12,n21 in product(range(4),repeat=3):
 n11=12-2*(n12+n21)-4*n22
 n10=30-n11-n12;n01=30-n11-n21
 n20=3-n21-n22;n02=3-n12-n22
 n00=24-n01-n02
 M=((n00,n01,n02),(n10,n11,n12),(n20,n21,n22))
 if min(x for row in M for x in row)<0:continue
 assert [sum(r) for r in M]==[24,30,3] and [sum(col)for col in zip(*M)]==[24,30,3]
 assert 3==n00+n12+n21+3*n22
 if n22 or n21+n12>1:continue # a triple negative/second negative double in raw 339 is impossible
 out.append(M)
assert len(out)==3
for M in out:
 n=M[0][0]
 if n==2:
    assert M[1][2]+M[2][1]==1 and M[1][1]==10
 else:assert n==3 and M[1][1]==12
for u,v,t in product(range(3),range(3),range(8)):
 k=u+v+t
 if k>7:continue
 deg=14-2*k
 assert (12-2*k-2*u)+(12-2*k-2*v)-deg==10-4*(u+v)-2*t
print('PASS signed-shore second moments, cut to 2 fibers, e<=5,',len(out),'oriented marginal profiles, local zero-star budget')
