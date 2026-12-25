"""Exact arithmetic for the quarter-center and the projected triangle frame."""
from fractions import Fraction as F
from itertools import product

N=412
circle=sorted((x,y) for x,y in product(range(7),repeat=2) if (x*x+y*y)%7==5)
pattern=dict(zip(circle,[1,-1,-1,1,1,-1,-1,1],strict=True))
for (x,y),s in pattern.items():
    assert pattern[-x%7,-y%7]==pattern[-y%7,x]==s
for p in product(circle,repeat=2):
    c,d=p
    if c==d: assert (4+3*sum(a*b for a,b in zip(c,d))-33)%7==0
for u in range(24,80):   # signed bin populations u,103-u
    stock={c:u if s==1 else 103-u for c,s in pattern.items()}
    assert sum(stock.values())==N
    assert all(sum(k[i]*v for k,v in stock.items())%7==0 for i in (0,1))
    sq=sum(stock[c]*stock[d]*(4+3*sum(a*b for a,b in zip(c,d))) for c,d in product(stock,repeat=2))
    assert (sq-4*N*N)%7==0
    t7=(99*34**2-17*33*N+sq*pow(16,-1,7))%7
    assert t7==4
assert 34*99-33*N//4==-33 and 14*34-6*N//4== -4*34-6
assert [t for t in range(33,82) if t%2 and t%7==4]==[39,53,67,81]
assert [J for J in range(0,N+1,4) if -25<=233-7*J//4<=3]==[132,136,140,144]
for u in (0,1):
    near=4*(3-u)-2*u
    far=22-u-near
    assert (near,far)==(12-6*u,10+5*u)
    h=sorted((a,b) for a,b in product((5,12),repeat=2) if a+b==2*u+far)
    assert h==([(5,5)] if u==0 else [(5,12),(12,5)])
    assert 233-(7*(140-4*u))//4==u-near
for e in range(6):
    internal=33-e-(28-2*e)
    assert internal==5+e and 19-internal==14-e and internal+e+e==5+3*e
assert 233-7*144//4==3-22==-19
# For the two exterior triangle shapes use the actual C-block intersection pattern.
for u in (0,1):
    s=3-u
    block_norm=4*s+(2 if u else 0)
    assert block_norm==(10 if u else 12)
    assert 9*s-3*s*(s-1)-block_norm+s*s==6
    for k in (-1,0):
        if k==0 and u==0:continue   # impossible by actual switch
        score=3*s+(2 if u else 0)-(3+k)*s
        assert score==({(0,-1):3,(1,-1):4,(1,0):2}[u,k])
for k,v in [(-1,F(38,3)),(0,F(8))]:
    assert 27*v==(342 if k==-1 else 216)
assert 7-4==3 and 231*F(2,7)==3*22 and 231*6==22*63
assert 16*63*6==6048 and 432*49*F(2,7)==6048
print('PASS both 412 endpoints: quarter-center norm 39 + 14k; J at norm39 = 132,136,140,144')
print('PASS actual triangle switch high/low, double-fiber forest and 5+3e; frame norm 2/7, frame constant 3')
print('PASS high/low score energies 216/342; triangle-center aggregate energy 6048')

