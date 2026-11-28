"""Independent big-integer formula checks and an expanding boundary case."""
from itertools import combinations, product
from math import gcd
from random import Random


def c2(k):
    return k*(k-1)//2


def op(a,b):
    x,y,t=a
    u,v,s=b
    return x+u,y+v+t*u,t+s


def pole(a,n):
    x,y,t=a
    return (n*x,n*y+t*x*c2(n), n*t)


def square(a,n):
    if n<0:
        x,y,t=a
        return square((-x,-y+t*x,-t),-n)
    z=(0,0,0)
    while n:
        if n&1:
            z=op(z,a)
        a=op(a,a)
        n//=2
    return z


def egcd(a,b):
    r0,r1=a,b
    x0,x1=1,0
    y0,y1=0,1
    while r1:
        q,r=divmod(r0,r1)
        r0,r1=r1,r
        x0,x1=x1,x0-q*x1
        y0,y1=y1,y0-q*y1
    return r0,x0,y0


def index(vs):
    return gcd(*(abs(a*d-b*c) for (a,b),(c,d) in combinations(vs,2)))


rng=Random(71311461)
fixtures=power_checks=witnesses=0
pairs=[(2,3),(1,1),(4,2),(10,1)]
pairs += [(rng.getrandbits(115)+1,rng.getrandbits(126)+1)
          for i in range(45)]
pairs += [(17*(2**120+3*i+1), 17*(2**129+5*i+1)) for i in range(12)]
for A,B in pairs:
    g,u,v=egcd(A,B)
    assert g==gcd(A,B) and A*u+B*v==g
    h0=op(square((0,0,A),u),square((1,0,B),v))
    assert h0[2]==g
    a=A//g
    known=[(a,B*c2(a)),(0,A)]
    computed=[]
    for x,y,t in ((0,0,A),(1,0,B)):
        k=op((x,y,t),square(h0,-t//g))
        assert k[2]==0
        computed.extend((k[:2],(k[0],k[1]+g*k[0])))
    assert index(known)==index(computed)==index(known+computed)==A*a
    for k in (u,v,-(2**129),0,2**119+7):
        assert pole(h0,k)==square(h0,k)
        power_checks+=1
    for _ in range(6):
        bits=[rng.randrange(2) for __ in range(18)]
        actual=(0,0,0)
        for bit in bits:
            actual=op(actual,(1,0,B) if bit else (0,0,A))
        h=actual[2]//g
        c=pole(h0,h)
        delta=(actual[0]-c[0],actual[1]-c[1])
        assert index(known+[delta])==A*a
        witnesses+=1
    fixtures+=1

for n in range(1,13):
    vals={sum(x<<i for i,x in enumerate(bits)) for bits in product((0,1),repeat=n)}
    assert vals==set(range(1<<n))
    assert {x for x in vals if not x%2}.isdisjoint({x for x in vals if x%2})
print(f"binary-duration closed-form lattice comparisons: {fixtures}; huge signed powers: {power_checks}")
print(f"actual short words with compressed time: {witnesses}; expanding case checked at 12 lengths")
