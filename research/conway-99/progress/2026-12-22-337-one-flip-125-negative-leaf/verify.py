"""Exact arithmetic for the two-color weighted 337 one-flip bound."""
from math import comb, lcm

def admissible(x, y, a, b, c, g):
    if (x<2 and a) or (y<2 and b) or (x*y==0 and c):
        return False
    dx=max(1,x*(x-1)); dy=max(1,y*(y-1)); dm=max(1,x*y)
    d=lcm(dx,dy,dm)
    for k in range(max(0,5-y), min(5,x)+1):
        h=5-k
        target=(13,6,g)[min(k,h)]
        if a*k*(k-1)*(d//dx)+b*h*(h-1)*(d//dy)+c*k*h*(d//dm)<target*d:
            return False
    return True

for g,expected in [(1,[0,0,0,0,0,1,2,6,12,19,26]),
                   (2,[0,0,0,0,0,2,3,7,12,19,26]),
                   (3,[0,0,0,0,0,3,5,8,12,19,26])]:
    for n,m in enumerate(expected):
        def possible(w):
            return any(admissible(x,n-x,a,b,w-a-b,g) for x in range(n//2+1)
                       for a in range(w+1) for b in range(w-a+1))
        assert not any(possible(w) for w in range(m))
        assert possible(m) and m>=4*n-20-(3-g)
    assert expected[10]>=4*10-20 and expected[10]*10>=4*comb(10,2)
    print(g, expected)
assert 8*99381-554400-4*3==240636
