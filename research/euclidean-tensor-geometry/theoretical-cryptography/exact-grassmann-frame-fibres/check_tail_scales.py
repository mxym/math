from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def clip(poly,a,b):
    out = []
    for u,v in zip(poly,poly[1:]+poly[:1]):
        U = a*u[0]+b*u[1]-1
        V = a*v[0]+b*v[1]-1
        if U<=0:
            out.append(u)
        if (U<0<V) or (V<0<U):
            t = U/(U-V)
            out.append(tuple((1-t)*x+t*y for x,y in zip(u,v)))
    return out


def area(a,b):
    p = [(F(x),F(y)) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]
    p = clip(clip(p,a,b),-a,-b)
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1])))/2


def frame_count(B,a,b):
    rays = Counter()
    for x,y in product(range(-B,B+1),repeat=2):
        if abs(a*x+b*y)>B:
            continue
        h = gcd(x,y)
        if h:
            if x<0 or (x==0 and y<0):
                h=-h
            rays[x//h,y//h] += 1
    return sum(rays.values())**2-sum(q*q for q in rays.values())


capacities = {}
frames = measures = 0
for a,b in ((0,0),(1,0),(0,1),(1,1),(1,2),(2,2),(2,-2),(3,1),(5,2)):
    cap=area(a,b)**2
    assert cap>0
    capacities[a,b]=cap
    for B in (24,48,96,192):
        q=F(frame_count(B,a,b),B**4)
        assert abs(q-cap) <= F(40,B)*cap
        frames += 1
    if (a,b) in ((0,0),(1,0),(0,1)):
        assert cap==16

limit=Counter()
for cap in capacities.values():
    limit[cap]+=cap
for t in (1,5,9,15):
    exact=F(0)
    for (a,b),cap in capacities.items():
        if cap==t:
            break
        w=F(frame_count(192,a,b),192**4)
        assert (w>t)==(cap>t)
        if w>t:
            exact+=w
    else:
        expected=sum(weight for cap,weight in limit.items() if cap>t)
        assert abs(exact-expected)<=F(1,10)*expected
        measures+=1

thresholds = tails = 0
for d,B in product((2,3),range(4,13)):
    hist = Counter()
    for x in product(range(-B,B+1),repeat=d):
        g = gcd(*x)
        if g:
            m = 2*(B//max(abs(y//g) for y in x))
            hist[m]+=1
    for t in range(2,2*B+4):
        Y = B//((t+1)//2)
        size_biased = 0
        for u in product(range(-Y,Y+1),repeat=d):
            if gcd(*u)==1:
                size_biased+=B//max(map(abs,u))
        assert size_biased==sum(w for m,w in hist.items() if m>=t)
        thresholds+=1
    assert sum(hist.values())==(2*B+1)**d-1
    tails+=1

print('graph-plane capacities / frame panels / sampled macro tests / ray panels / exact thresholds:',
      len(limit),frames,measures,tails,thresholds)
