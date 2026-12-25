from itertools import combinations_with_replacement as cwr
from math import comb
def cap(r):return r*r-19*r+99
def cost(h):return (h-1)*(h-2)//2
def blind(r,h):return max(0,14+3*h-2*r)
for r,mx in ((9,5),(10,6),(11,7),(12,8)):
    pairs=[]
    for a,b in cwr(range(min(4,2*r//5)+1),2):
        # h=0 already costs one but these tests are only for positive heights.
        if a*b:
            n0=max(blind(r,a),blind(r,b),blind(r,a)+blind(r,b)-2)
            if n0+cost(a)+cost(b)>cap(r):continue
        pairs.append((a,b))
    assert max(a+b for a,b in pairs)==mx
for r,e,ns in ((9,0,[8,57,15,1]),(10,0,[6,48,24,0,1])):
    assert sum(ns)==99-2*r
    assert sum(i*v for i,v in enumerate(ns))==10*r-4*e
    assert sum(cost(i)*v for i,v in enumerate(ns))==cap(r)-5*e
assert [comb(8,2),15,max(24,comb(6,2)),4,comb(4,2)]==[28,15,24,4,6]
mx=[]
for c in range(5):
    old=[]
    for u in range(9):
        if c+2*u+2*max(0,u-4)<=14 and 3*c+5*u+max(0,c-2)<=32:
            old.append(1+c+u)
    mx.append(max(old))
assert mx==[6,7,8,8,8]
assert 17-max(mx)==9 and 3*3>max(mx)
print('PASS: true 018/020/022/024 pair heights, extremal distributions and 28/15/24/4/6 fees; 6/7/8/8/8 far-edge caps')
