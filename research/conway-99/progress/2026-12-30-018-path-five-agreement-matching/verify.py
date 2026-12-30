from math import comb as C
from fractions import Fraction as F
def B(s,v):q,r=divmod(s,v);return v*C(q,2)+r*q
def charge(m,k):return C(k,2)+B(2*m,10)+2*B(3*m-k,11)+B(2*m+k,61)+B(5*m,61)
assert 99==3+2+1+10+11+11+61
for i in (0,1):
 assert 1+i+2*(3-i)+(2+i)==9 and 2+2+5==9
s=[charge(8,k)for k in range(9)];assert s==[36,32,29,29,30,32,35,39,44] and min(s)>28
feas=[(m,k)for m in range(8)for k in range(m+1)if charge(m,k)<=C(m,2)]
assert [k for m,k in feas if m==7]==[2,3] and max(m+k for m,k in feas)==10
assert 99*(C(14,2)-7)==8316 and 8316*10//(108+4*18)==462 and (1959-462+1)//2==749
assert 12*7//3==28
for n,m,nn in ((246,81,240),(301,109,399)):assert (n-3*28+1)//2==m and B(n,3*28)==nn
for j in (3,4,7):
 h=36-2*j
 assert 36+2*j+(3*23+6*2)-84==33+2*j
assert 30+2*23-4-56==16 and 30+23-28==25
assert 28+23-28==23 and 30+50-56==24 and 28+50-56==22
print('eight-path costs',s,'seven second caps',[k for m,k in feas if m==7])
print('edge 28; whole independent 462; global matching 749; per full triangle 81/240 and 109/399 PASS')
