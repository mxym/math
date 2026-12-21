#!/usr/bin/env python3
from fractions import Fraction as F

def moore(n,r,g):
    d=2+F(2*r,n)
    if g%2:return 1+d*sum((d-1)**i for i in range(g//2))
    return 2*sum((d-1)**i for i in range(g//2))
def cap(n,g):
    return max(r for r in range(11) if moore(n,r,g)<=n)
def walk(n,r,f):
    k=2*r-2*f
    j=n-k-f
    assert min(j,k,f)>=0
    stubs=[1]*(2*j)+[2]*(3*k)+[3]*(4*f)
    L=len(stubs)
    assert L==2*(n+r)
    S1=sum(stubs)
    S2=sum(a*b for a,b in zip(stubs,reversed(stubs)))
    a,z=divmod(S1,n)
    S3=(n-z)*a*a+z*(a+1)**2-sum(x*x for x in stubs)
    return L,S1,S2,S3
table=[(n,35-n,cap(n,8),cap(35-n,8)) for n in range(11,18)]
assert table==[(11,24,1,9),(12,23,1,8),(13,22,2,8),(14,21,2,7),
               (15,20,3,6),(16,19,3,5),(17,18,4,5)]
assert walk(24,9,2)==(66,124,216,388)
assert 2*sum(walk(24,9,2))==1588>24*66
assert [2*sum(walk(22,8,f)) for f in range(3)]==[1376,1388,1408]
assert min(2*sum(walk(22,8,f)) for f in range(3))>22*60
splits=[(a,b,35-a-b) for a in range(10,16) for b in range(a,16)
        if 35-a-b>=b]
assert splits==[(10,10,15),(10,11,14),(10,12,13),(11,11,13),(11,12,12)]
assert [sum(cap(n,7) for n in S) for S in splits]==[6,7,6,7,6]
assert [cap(n,7)+cap(27-n,7) for n in range(10,14)]==[7,7,6,7]
assert cap(18,7)==7 and cap(19,7)==8
assert [sum(walk(19,8,f)[:3]) for f in range(3)]==[348,350,352]
assert min(sum(walk(19,8,f)[:3]) for f in range(3))>19*18
assert moore(35,10,11)>35
print('all negative-component girth and short-cycle budgets verified')

assert [sum(walk(11,2,f)[:3]) for f in range(3)] == [114,120,126]
assert [sum(walk(14,4,f)[:3]) for f in range(3)] == [192,194,196]
assert [sum(walk(17,6,f)[:3]) for f in range(3)] == [272,274,276]
assert 110<114 and 182<192 and 17*16==272 and 1+2+4+8<17
refined={n:cap(n,7)-(n in (11,14,17)) for n in range(10,18)}
assert list(refined.values())==[1,1,2,3,3,4,5,5]
assert max(sum(refined[n] for n in S) for S in splits)==6
assert [refined[n]+refined[27-n] for n in range(10,14)]==[6,6,6,6]
print('four short cycles in three components: all refined budgets verified')
