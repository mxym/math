"""Small integer audit; no LP, floating point, input archive or six-cover certificates."""
from itertools import combinations,product
from math import comb
K=(3,4,5,6,9,10,11,12,13,16,17,18,19,20)
absent={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,22),(2,24),(2,26),(3,35),(3,37),(4,44)}
def fold(a,n):
    h=(a+4)//9
    return a-9*h,n-22*a*h+99*h*h
def allow(a,n):
    return n>=11*abs(a) and(n!=0 or a==0)and not(a==0 and 0<n<22)and not(abs(a)==1 and n<23)and(abs(a),n)not in absent
expect={3:[3,16,17,18,19,20],4:[17,20],5:[20],6:[],7:[],8:[],9:[],10:[20],11:[17,20],12:[16,17,18,19,20]}
for m,row in expect.items():
    v=[]
    for k in K:
        if k>=m and allow(*fold(3-m,33+2*k+2*m*m-19*m)):v.append(k)
    assert v==row,(m,v)
assert [(h*h-19*h+99)//5 for h in range(13,17)]==[4,5,7,10]
assert 2*comb(6,2)-(2*comb(3,2)+15*comb(2,2))==9
assert 76-48+9==37 and 37//4==9 and 6*6==36
assert fold(-8,33+34+2*11**2-19*11)==(1,23)
assert fold(-9,33+34+2*12**2-19*12)==(0,28)
assert [36+2*k-28 for k in(9,10,11,12)]==[26,28,30,32]
# m disjoint three-paths, each a component: B has 3m points, 2m edges.
for k,m,n in [(9,2,37),(10,3,11),(11,3,19),(12,3,27)]:
    # (m-1)g-D_B has charge -3, square as below; D_B*g=39m.
    t=3*m;v=(m-1)**2*(33+2*k)+2*t*t+21*t-28*m-78*m*(m-1)
    assert v==n and not allow(-3,v)
circle=[a for a in product(range(7),repeat=2)if sum(x*x for x in a)%7==5]
J=lambda a,b:(3*sum(x*y for x,y in zip(a,b)))%7
# cross intersection 20=>residue 2; intersection17=>6 (opposite).
assert not any(all(J(a,b)in (2,6)for a,b in combinations(s,2))for s in combinations(circle,3))
assert all(J(a,a)==1 for a in circle)
def minpairs(n,k):
    q,r=divmod(n,k);return(k-r)*comb(q,2)+r*comb(q+1,2)
assert minpairs(412*33,99*14//2)==126654
assert minpairs(412*33,99*comb(14,2))==4587
print('PASS elementary count, short-field and sector calculations. Global exceptional core prices <=9 and <=36; see README for the physical counting proof.')
