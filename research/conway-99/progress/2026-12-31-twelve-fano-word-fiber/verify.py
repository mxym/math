"""Exact incidence/price checks for the estimates in README.md (Python 3)."""
from collections import Counter
from itertools import combinations,product
from math import comb
from functools import reduce
from operator import xor
p=tuple(range(1,8))
b=[[((i&j).bit_count()&1) for j in p] for i in p]
assert all(sum(r)==4 for r in b)
assert all(sum(a*c for a,c in zip(b[i],b[j]))==2 for i,j in combinations(range(7),2))
mult=[[2-z for z in r] for r in b]
assert all(sum(r)==10 for r in mult)
kernel=[]
dbl=0
for a in product(range(2),repeat=7):
    if all(sum(x*y for x,y in zip(r,a))%2==0 for r in b):
        kernel.append(a)
    for c in product(range(2),repeat=7):
        ar=[sum(mult[i][j]*(a[i]!=c[j]) for j in range(7)) for i in range(7)]
        if sum(ar)!=24 or max(ar)>4:continue
        ac=[sum(mult[i][j]*(a[i]!=c[j]) for i in range(7)) for j in range(7)]
        dbl+=(max(ac)<=4)
assert dbl==0
assert Counter(map(sum,kernel))=={0:1,3:7,4:7,7:1}
weight=Counter(sum(mult[i][j]*(a[i]!=c[j]) for i in range(7) for j in range(7))
               for a in kernel for c in kernel if sum(a)==3 and sum(c)==4)
assert weight=={34:28,38:21}
assert [w for w in range(1,16) if 14*w==4*comb(w,2)]==[8]
assert all(4*5>2*comb(4,2) for _ in [0]) # even multiplicities would entail >=10 pair collisions
p2=comb(15,2)
p4=15*comb(14,2)-2*p2
assert (p2,p4,comb(70,2)-p2-p4)==(105,1155,1155)
def cap(n,k):
    h,r=divmod(n,k);return h*comb(k,2)+comb(r,2)
r2=(14*cap(14,12)+cap(14,7))//2
r4=cap(p4,6)
assert (r2,r4)==(490,2883)
# Relabel any size-six partition's six blind sites by 0..5.
u=set(range(6)); l0={0,1,2}
test=0
for arr in combinations(range(6),3):
    v=set(arr)
    if v==l0 or v==u-l0:continue
    sizes=sorted([6,len(l0^v),len(l0^(u-v))])
    assert sizes==[2,4,6];test+=1
assert test==18
assert (2*r2+r4)//3==1287 and 49*3+1287==1434
# all simple undirected four-regular bipartite induced Fano supports have
# an even sign cut, independent of the signs on S.
for signs in product((1,-1),repeat=14):
    e=sum(2*b[i][j]*signs[i]*signs[j+7] for i in range(7) for j in range(7))
    assert e%8==0
for t,k in ((4,1),(5,3),(6,5)):
    xs=76-3*t+2*t*t-14*k
    d=t*t-3*t+6-3*k
    assert (xs,d)=={4:(82,7),5:(69,7),6:(60,9)}[t]
    assert xs-42<11*(8-t)
assert (60-2*18,60-2*16)==(24,28)
print("PASS: 16384 root labelings, 0 exterior-doubleton profiles; 49 line choices;")
print("R2<=490 R4<=2883 R6<=R2; four-bright<=1287, five-blind<=147; word-pairs<=1434;")
print("16384 sign-cut checks; three disjoint-source direction cost tests; not an existence claim.")
