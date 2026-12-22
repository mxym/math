"""Exact arithmetic for the two-color weighted 337 one-flip bound."""
from math import comb, lcm

def admissible(x, y, a, b, c, eps):
    if (x<2 and a) or (y<2 and b) or (x*y==0 and c):
        return False
    dx=max(1,x*(x-1)); dy=max(1,y*(y-1)); dm=max(1,x*y)
    d=lcm(dx,dy,dm)
    for k in range(max(0,5-y), min(5,x)+1):
        h=5-k
        target=(13,6,2-eps)[min(k,h)]
        if a*k*(k-1)*(d//dx)+b*h*(h-1)*(d//dy)+c*k*h*(d//dm)<target*d:
            return False
    return True

def minimum(n, eps):
    # These finite bounds are enough even without producing a minimizer.
    expect=[0,0,0,0,0,2-eps,3-eps,7-eps,12,19,26][n]
    for x in range(n//2+1):
        y=n-x
        for m in range(expect):
            assert not any(admissible(x,y,a,b,m-a-b,eps)
                           for a in range(m+1) for b in range(m-a+1))
    assert any(admissible(x,n-x,a,b,expect-a-b,eps) for x in range(n//2+1)
               for a in range(expect+1) for b in range(expect-a+1))
    return expect

for eps in (0,1):
    m=[minimum(n,eps) for n in range(11)]
    assert all(w>=5*n-28-eps for n,w in enumerate(m))
    print(eps,m)
    # For n>=10, average the ten-subset bound:
    # W >= 26*binom(n,2)/binom(10,2).
    assert 26>=5*10-28-eps
    assert 26*10>=5*comb(10,2)  # successive increments grow

B=99381; pools=99*comb(7,4)*8
assert pools==27720 and 2*B-4*pools==87882
for P, want in [(5,217640),(3,217644)]:
    assert 10*B-28*pools-2*P==want
print("PASS: exact capped two-color averages and graph-wide arithmetic")
