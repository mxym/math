from itertools import product
from math import comb
circle=[p for p in product(range(7),repeat=2) if sum(x*x for x in p)%7==1]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
u=(1,0); R=[x for x in circle if dot(u,x)==2]
seen=0
for v,r,s in product(circle,R,R):
    # orientations towards r and u; v is not itself a root
    if dot(v,r)!=2 or dot(v,s) not in (2,5):continue
    frustrated=dot(v,s)==5
    if frustrated:
        assert dot(r,s)==dot(u,v)==0
    if dot(u,v)==1:
        assert v==u and not frustrated
    if dot(u,v)==0:
        assert (dot(r,s)==0 and r!=s) if frustrated else (dot(r,s)==1 and r==s)
    seen+=1
for d,d1 in product([0,1],repeat=2):assert 0<16+2*(d+d1)<22
for d in [7,8]:assert 0<30-2*d<22
def F(m,b,d):return 22*m+2*b+44+2*d-36*m
assert F(4,6,7)==14
assert {F(3,comb(k,2)+comb(3-k,2),8)for k in range(4)}=={20,24}
assert F(3,3,7)==22
assert 22+2-18==6 and 27-22-7==-2
assert [3+7*k for k in range(4)]==[3,10,17,24]
assert 22*(22**2-4)-7*(7*22-4)-2*(-14+44)>0
assert 28*32-112*8==0
assert (44-3)//2==20 and (44-14-3)//2==13
print('PASS: phases / common-root classes / 7,8 independence bounds / true 022 and inverse multiplicity.',seen)
