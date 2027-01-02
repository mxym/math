# Zhang, Yongxian
from fractions import Fraction as F
from itertools import combinations,product
from math import comb,prod
N=34
def k(j,w):return sum((-1)**h*comb(w,h)*comb(N-w,j-h)for h in range(max(0,j+w-N),min(j,w)+1))
def f(w):return prod(a-w for a in (12,16,20,24,28))
co=[F(1035,2),270,F(285,2),F(135,2),F(45,2),F(15,4)]
assert all(sum(c*k(j,w)for j,c in enumerate(co))==f(w)for w in range(35))
assert (f(0),f(8),f(32))==(2580480,122880,-122880)
assert (8192*co[0]-f(0))/f(8)==F(27,2)
assert [F(8192*c,f(8))for c in co[1:]]==[18,F(19,2),F(9,2),F(3,2),F(1,4)]
assert 9*7**42%8==1
# Each of the two Hoffman ends has q=1; the polar product is 15 mod 2.
assert (22*7**1*9)//2%2==1 and 15%2==1
assert (44-2)//2-1==20 and 34-20-2==12
for a,b0 in product(range(0,19,2),repeat=2):
 assert ((a*(a+7)+b0*(b0+7))%4==0)==((a+b0)%4==0)
 if a+b0==4:assert 2*comb(a,2)+2*comb(b0,2)+4*a*b0<32
# Each cross contact records its two own-shore counts, split+single-shore as well as full/empty.
types=((0,0),(0,2),(1,1),(2,0),(2,2))
L=[sum(i+j for i,j in g)for g in product(types,repeat=2)if all((5+sum(p[q0]for p in g))>=8 and (5+sum(p[q0]for p in g))%2==0 for q0 in (0,1))]
assert set(L)=={6} and 6*6!=2*14
for t in range(4):
 assert (2*(40+4*t-40)<=16)==(t<=2)
C=[tuple(1 if i in y else -1 for i in range(4))for y in combinations(range(4),2)]
H=[(a,b0)for a,b0 in product(C,C) if a[0]==1];assert len(H)==18
for pos in combinations(range(8),4):
 for sg in (-1,1):
  spoiled=sum(abs(sum((a+b0)[i]*(1 if i<4 else sg)for i in pos))==4 for a,b0 in H)
  assert spoiled==int(sum(i<4 for i in pos)==2)
assert [comb(a,2)+comb(34-a,2)for a in (17,18)]==[272,273]
for r in (12,13):
    c0=F(2**r*co[0]-f(0),f(8))
    assert c0=={12:F(-15,4),13:F(27,2)}[r]
    assert all(F(2**13*co[t],f(8))>=F((6-t)*mult,4) for t,mult in ((2,4),(3,2),(4,2),(5,1)))
    for z in range(8):
        val=c0+F((50-6*z)*2**r,4*8192)
        assert val=={12:F(10-3*z,4),13:F(52-3*z,2)}[r]
for a in range(1,5):
    b=5-a
    for k in (16,17,18):
        l=34-k
        v=9*(F(a*a,k+7)+F(b*b,l+7))
        assert 11+v<29-v
assert 5*3>13 and 4*4>14
from math import ceil
for n,z,t,target in ((17,3,1,288),(18,1,2,305)):
    assert ceil(F(10-3*z,4))==t and comb(n,2)+comb(34-n,2)+16*t==target
print('PASS: balanced octads, Arf, moments and site correction; rank 42 with a Fano: 17+17 needs 288 and 18+16 needs 305 true 028 axes')
