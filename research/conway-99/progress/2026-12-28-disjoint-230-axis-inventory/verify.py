"""Finite invoice bookkeeping; inputs are the cited geometric lemmas."""
from itertools import product
f,g,h,k=( (1,1,-1,0),(1,1,0,-1),(-1,0,1,1),(0,-1,1,1) )
def neg(a):return tuple(-x for x in a)
for name,first,second,roles in (('020',(f,neg(h)),(k,neg(g)),(0,2,3,1)),
                               ('022',(f,neg(k)),(h,neg(g)),(1,2,3,0))):
    p,q,r,s=roles
    assert all((u[p],u[q])==(1,-1) for u in first)
    assert all((u[r],u[s])==(1,-1) for u in second)
    assert [u for u in first if u[s]==1 and u[r]==0]==[f]
    assert [neg(u) for u in second if u[p]==-1 and u[q]==0]==[g]
    print('PASS',name,'two tickets reconstruct the physical ps parents')
for j in (1,2):
    assert all(2+j+7*(1-c)>8 for c in (-1,0))
    assert 2+j-14 < -8
    assert 18+2*j+36-28==26+2*j
for h,expected in ((0,25),(1,24),(2,25)):
    m=(20+h)//2
    assert (5*m-2*h)//2==expected
    if h==0: assert 5*9//2==22
    else: assert expected <=22+2*h
for e,expect in ((0,33),(1,29),(2,26)):
    totals=[]
    for bits in product(range(2),repeat=11):
        if any(bits[2*i] and bits[2*i+1] for i in range(e)):continue
        total=sum((6-int(i<2*e))*bits[i] for i in range(11))
        totals.append(total//2)
    assert max(totals)==expect
    assert 2*expect==66-7*e-int(e==1)
print('PASS per-axis 020: 25,24,25; edged h=0:22; 022:33,29,26')

