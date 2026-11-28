"""Recover Euler imbalance from sparse lists, using only exact integers."""
from collections import defaultdict
from functools import reduce
from math import gcd
from random import Random

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(x,m):return tuple(m*a for a in x)
def gvec(x):return reduce(gcd,x,0)

def primesum(P,a,m):
    Q=defaultdict(int)
    for x,c in P.items():
        for r in range(m):Q[add(x,scale(a,r))]+=c
    return dict(Q)

def reconstruct(P,L):
    form=lambda a:sum(x*y for x,y in zip(a,L))
    E={add(x,y) for x in P for y in P if any(add(x,y))}
    order=sorted(E,key=form)
    assert len(set(map(form,order)))==len(order)
    rays=defaultdict(list)
    for b in order:
        g=gvec(b);u=tuple(x//g for x in b)
        rays[u].append((g,b))
    h={};count=0
    for e in order:
        v=-form(e)*P.get(e,0)
        for x,c in P.items():
            w=add(e,scale(x,-1))
            if form(w)<=0:continue
            g=gvec(w);u=tuple(z//g for z in w)
            for r,b in rays[u]:
                if b in h and g%r==0:
                    v-=h[b]*c;count+=1
        h[e]=v
    if any(v%form(e) for e,v in h.items()):return None,len(E),count
    d={e:v//form(e) for e,v in h.items() if v}
    if sum(d.values()) or sum(v for v in d.values() if v>0)>len(P)-1:return None,len(E),count
    return d,len(E),count

def main():
    rng=Random(552921);pts=ends=ops=cancel=0
    for i in range(100):
        d=1+i%3;L=tuple((10**58)**j for j in range(d));P={(0,)*d:1};want=defaultdict(int)
        factors=[]
        for j in range(1+i%4):
            if j and i%5==0:
                a,m0=factors[-1];a=scale(a,m0)
            else:
                a=tuple(rng.randrange(-2,4) for _ in range(d));a=a if any(a) else (1,)+(0,)*(d-1)
                if i%7==0:a=scale(a,10**49+93)
                if sum(x*y for x,y in zip(a,L))<0:a=scale(a,-1)
            m=rng.randrange(2,5);factors.append((a,m))
            P=primesum(P,a,m);want[a]-=1;want[scale(a,m)]+=1
        after,n,q=reconstruct(P,L)
        assert after=={b:v for b,v in want.items() if v}
        pts+=len(P);ends+=n;ops+=q;cancel+=sum(not v for v in want.values())
    for P in ({(0,):1,(1,):2},{(0,):1,(2,):1,(9,):5}):assert reconstruct(P,(1,))[0] is None
    print("products / support / candidates / coefficient hits / canceled vertices:",
          100,pts,ends,ops,cancel)
main()
