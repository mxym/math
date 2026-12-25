from itertools import product
from math import comb
from collections import Counter

def split(s,n):
    q,r=divmod(s,n)
    return (n-r,q,r,q+1)
def lb(s,n):
    a,u,b,v=split(s,n)
    return a*u*u+b*v*v
def beta(s,n):
    a,u,b,v=split(s,n)
    return a*comb(u,2)+b*comb(v,2)
def test(k,b,e,a,j):
    sizes=[k,1,8,4,6,80-k]
    sums=[j*(3*k-2*b)-2*b-2*k,-6,-a-6+2*e,4+a-2*j*b,10+a-2*e-2*j*k]
    sums.append(-11*(j*k+10)-sum(sums))
    cost=j*j*(2*k*k+21*k-14*b)+298-14*e+14*a+12*j*k-28*j*b
    return sum(lb(s,n) for s,n in zip(sums,sizes))-cost
hits=Counter(); residues=[]
for k,b,e,a in product(range(7,16),range(21),range(4),range(9)):
    if k<9 and b<k:continue
    if k>15-e or b<k-1 or beta(2*b,k)>12 or b+a>13+e:continue
    for j in (1,2):
        if test(k,b,e,a,j)>0:
            hits[j]+=1
            if j==2:residues.append((k,b,e,a))
            break
    else: raise AssertionError((k,b,e,a))
assert dict(hits)=={1:304,2:3},hits
# For l induced negative cyclic sites, D has square 2l²+7l and w·D=-3l.
def fold(l):
    return 7-l,99+32+2*l*l+7*l-6*l-22*(2+l)
assert fold(5)==(2,32) and fold(6)==(1,33)
assert 33+23+2*(-14+2)==32
assert 99+(2*36+42)+23-2*12-22*(6-1)==102 and 4*32-102==26
assert 88-14*(2+2+0)==88-14*(2+1+1)==32
assert 49+50-2*2*(14+6)==19
assert all(x>2 for x in (4,6,8)) and 6>2*2
print('PASS 307 physical component profiles: 304 + 3, satellite inverse and 026 hexagon; residuals',residues)
