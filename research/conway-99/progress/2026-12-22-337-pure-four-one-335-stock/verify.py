"""Exact arithmetic for the two-color weighted 337 one-flip bound."""
from math import comb, lcm

def admissible(x, y, a, b, c, g):
    if (x<2 and a) or (y<2 and b) or (x*y==0 and c):
        return False
    dx=max(1,x*(x-1)); dy=max(1,y*(y-1)); dm=max(1,x*y)
    d=lcm(dx,dy,dm)
    for k in range(max(0,5-y), min(5,x)+1):
        h=5-k
        target=g[min(k,h)]
        if a*k*(k-1)*(d//dx)+b*h*(h-1)*(d//dy)+c*k*h*(d//dm)<target*d:
            return False
    return True

TABLE={
 (14,7,1):[0,0,0,0,0,1,2,7,14,21,28],
 (14,7,2):[0,0,0,0,0,2,3,8,14,21,28],
 (14,7,3):[0,0,0,0,0,3,5,9,14,21,28],
 (13,6,1):[0,0,0,0,0,1,2,6,12,19,26],
 (13,6,2):[0,0,0,0,0,2,3,7,12,19,26],
 (13,6,3):[0,0,0,0,0,3,5,8,12,19,26],
}
for g,expected in TABLE.items():
    loss335=2*(g[0]==13)
    for n,m in enumerate(expected):
        def possible(w):
            return any(admissible(x,n-x,a,b,w-a-b,g) for x in range(n//2+1)
                       for a in range(w+1) for b in range(w-a+1))
        assert not any(possible(w) for w in range(m))
        assert possible(m)
        if g[2]<=2: assert m>=6*n-34-loss335-int(g[2]==1)
        assert m>=5*n-26-loss335-(3-g[2])
    assert expected[10]>=5*10-26 and expected[10]*10>=5*comb(10,2)
    assert expected[10]>=6*10-34-loss335
    assert expected[10]*10>=6*comb(10,2) or expected[10]==26 and expected[10]*11>=6*comb(10,2)
    if expected[10]==26:
        assert expected[10]*comb(11,2)>=(6*11-34-loss335)*comb(10,2)
    print(g,expected)
assert 12*99381-942480-2*3-2*3==250080
assert 10*99381-720720-2*3-4*3==273072
