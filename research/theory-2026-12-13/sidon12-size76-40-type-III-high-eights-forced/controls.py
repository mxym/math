"""Literal low-list lifts, two ordinary positive W characters, and the half signs."""
from itertools import combinations
from functools import reduce
from operator import xor

def dot(x,t):
    return (x&t).bit_count()%2
def chi(x,t):
    return 1-2*dot(x,t)
def bit(mask,i):
    return mask>>i&1
def F(X,t,f=0):
    return sum(chi(x,t)*(1-2*bit(f,i)) for i,x in enumerate(X))

N=(0,1,18,19)
Y=(0,8,4,13,2,10,6,15,32,33,48,49)
xi=17
controls=[(1283,4177),(1285,4145),(1286,4145),(1289,4145),
          (1290,4145),(1292,4177),(1298,4177),(1300,4145),
          (1303,4145),(1304,4145),(1307,4145),(1309,4177)]
assert [(i,j) for i,j in combinations(range(12),2) if Y[i]^Y[j]==2]==[(i,i+4) for i in range(4)]
assert [x&12 for x in Y]==[0,8,4,12]*2+[0]*4
assert not any(bit(xi,i)^bit(xi,i+4) for i in range(4))

def test(f):
    assert f.bit_count()%2==0
    b=f.bit_count()//2%2
    k=3^reduce(xor,[y for i,y in enumerate(Y) if bit(f,i)],0)
    neg=[Y[i]&12 for i in range(4) if bit(f,i)^bit(f,i+4)]
    assert len(neg)==2 and k&12==neg[0]^neg[1]!=0
    for t in range(64):
        plane=F(N,t)
        twelve=F(Y,t,f)
        assert plane**2+twelve**2<=64
        assert (plane+F(Y,t))%8==4*dot(3,t)
        assert (plane+twelve)%8==4*(b^dot(k,t))
    # Each of the sixteen residual shear frequencies gives the same k.
    for u in range(64):
        if any(dot(x,u) for x in N): continue
        for c in (0,1):
            e=f^sum((c^dot(y,u))<<i for i,y in enumerate(Y))
            assert 3^reduce(xor,[y for i,y in enumerate(Y) if bit(e,i)],0)==k
            assert e.bit_count()//2%2==b^dot(k,u)
    half=[t for t in range(64) if b^dot(k,t)]
    assert len(half)==32
    for x in range(64):
        assert sum(chi(x,t) for t in half)==32*((x==0)+(2*b-1)*(x==k))
    return b,k,tuple(neg)
cases=set()
for eta,lift in controls:
    V=list(N)+[y+64+(bit(xi,i)<<7)+(bit(eta,i)<<8) for i,y in enumerate(Y)]
    true=[x+(bit(lift,i)<<9) for i,x in enumerate(V)]
    assert len(set(true))==16 and len({x^y for x,y in combinations(true,2)})==120
    a,b=test(eta),test(eta^xi)
    cases.update([a[0],b[0]])
    print('eta,lift',eta,lift,'(b,k,negative pair labels)',a,b)
assert cases=={0,1}
for b in (0,1):
    req=5*(1-2*b)
    assert 32*(24+2+2*(2*b-1)*req)==16*32
    assert all(p-n!=req for p in range(5) for n in range(5))
    print('b',b,'required signed count',req,'infeasible')
for d in range(5):
    groups=1<<(6-d)
    if d<4: assert 12%groups
    else:
        assert groups==4
        assert sum((x&1)*(x>>1) for x in range(4) for i in range(3))%2==1
print('OK')

