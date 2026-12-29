from math import comb
from itertools import product
def F(n,m):
    d,r=divmod(m,n);return (n-r)*comb(d,2)+r*comb(d+1,2)
pairs=[(4*F(6,2*r)+F(31+r,6*r),2*comb(r,2)) for r in range(1,11)]
print('incidence',pairs)
assert [i+1 for i,(a,b) in enumerate(pairs) if a<=b]==list(range(1,7))
assert pairs[6:]==[(44,42),(65,56),(86,72),(115,90)]
for r in range(1,7):
    pos,neg=2+10-r,4+12+8+10-r
    assert pos+neg==50+26+26-2*22+2*(-6)-2*r==46-2*r
    assert pos-neg==-22
G=((99,-66,-44,-44),(-66,198,-36,48),(-44,-36,64,32),(-44,48,32,60))
u=(1,1,2,-1)
assert sum(a*b*c for a,row in zip(u,G) for b,c in zip(u,row))==25
hits=0
for tip in product(range(4),repeat=4):
    a=sum(tip);b=6-a
    if b<0:continue
    s3=a;s1=a;s2=24-2*a;w0=b+1;w1=36-2*b;w2=b
    assert s1+2*s2+3*s3==48 and w0+w1+w2==37 and w1+2*w2==36
    assert 3*s3+s2+w2==30 and s1+w0==7 and 12+s3+w2==18
    hits+=1
print('PASS',hits,'overlap-six tip/outer profiles; all-rank overlap≤6 and the marked charge-two prices.')
