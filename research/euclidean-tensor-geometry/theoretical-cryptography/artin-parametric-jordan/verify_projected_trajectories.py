#!/usr/bin/env python3
"""Exact projected-support interpolation and formal branches over Q(i)."""
from fractions import Fraction as F
from dataclasses import dataclass
from math import comb
from random import Random

@dataclass(frozen=True)
class I:
    a: F=F(0)
    b: F=F(0)
    def __post_init__(self):
        object.__setattr__(self,"a",F(self.a))
        object.__setattr__(self,"b",F(self.b))
    @staticmethod
    def new(x): return x if isinstance(x,I) else I(F(x))
    def __add__(x,y):
        y=I.new(y);return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return I(-x.a,-x.b)
    def __sub__(x,y):return x+-I.new(y)
    def __rsub__(x,y):return I.new(y)+-x
    def __mul__(x,y):
        y=I.new(y);return I(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=I.new(y); return x*I(y.a/(y.a*y.a+y.b*y.b),-y.b/(y.a*y.a+y.b*y.b))
    def __bool__(x):return bool(x.a or x.b)
    def __pow__(x,n):
        o=I(F(1))
        for k in range(n): o=o*x
        return o

def ev(p,t):
    w=I()
    for a in reversed(p):w=w*t+a
    return w
def mul(a,b,m=None):
    n=len(a)+len(b)-1
    o=[I() for _ in range(n if m is None else min(m,n))]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<len(o):o[i+j]=o[i+j]+x*y
    return o
def plus(a,b):
    o=[I() for _ in range(max(len(a),len(b)))]
    for v in a,b:
        for i,x in enumerate(v):o[i]=o[i]+x
    return o
def prod_roots(roots):
    o=[I(F(1))]
    for x in roots:o=mul(o,[-x,I(F(1))])
    return o
def interp(xy):
    out=[I()]
    for x,y in xy:
        b=[I(F(1))];v=F(1)
        for u,_ in xy:
            if x!=u:b=mul(b,[-u,1]);v*=x-u
        out=plus(out,[q*y/v for q in b])
    return out
def shift(p,s):
    return [sum(p[i]*comb(i,k)*s**(i-k) for i in range(k,len(p)))
            for k in range(len(p))]
def solution(C,s,z,dim):
    U=[shift(a,s) for a in C]
    def g(y,m):
        v=[I()]
        for a in reversed(U):v=plus(mul(v,y,m),a[:m])
        return v+[I()]*(m-len(v))
    Y=[z]
    deriv=ev([i*ev(C[i],s) for i in range(1,len(C))],z)
    assert deriv and not g(Y,1)[0]
    for j in range(1,dim+1):
        r=g(Y+[I()],j+1)[j]
        Y.append(-r/deriv)
        assert not any(g(Y,j+1))
    return tuple(shift(Y,-s))

def recover(raw):
    raw=set(raw); b=max(map(len,raw))-1
    trace=[]; s=0; best=0
    while True:
        v=set(ev(a,s) for a in raw)
        poly=prod_roots(v)
        assert all(not a.b for a in poly)
        trace.append((s,v,poly));best=max(best,len(v));s+=1
        if len(trace)>b*comb(best+1,2):break
    assert best==len(raw)
    while len([x for x,v,p in trace if len(v)==best])<b*best+1:
        v=set(ev(a,s) for a in raw);trace.append((s,v,prod_roots(v)));s+=1
    good=[(x,v,p) for x,v,p in trace if len(v)==best][:b*best+1]
    C=[interp([(x,p[k]) for x,v,p in good]) for k in range(best+1)]
    s,v,_=good[0]
    recovered={solution(C,s,z,b) for z in v}
    assert recovered==raw
    for u in [I(F(-2)),I(F(3,2)),I(F(0),F(1)),I(F(0),F(-1)),I(F(3),F(5,2))]:
        values=[ev(a,u) for a in raw]
        assert [ev(c,u) for c in C]==prod_roots(values)
    return len(trace),len(C)

def conjugate(x):return I(x.a,-x.b)
def main():
    rand=Random(877001);examples=[]
    for j in range(12):
        b=1+j%3
        roots=set()
        for _ in range(2+j%3):
            a=tuple(I(F(rand.randrange(-4,5),2),F(rand.randrange(-2,3))) for k in range(b+1))
            roots.add(a); roots.add(tuple(map(conjugate,a)))
        examples.append(tuple(roots))
    # Multiple affine collisions and a nonreal collision of quadratic trajectories.
    examples.append(((I(0),I(0),I(0)),(I(1),I(0),I(1)),
                     (I(0,1),I(1),I(0)),(I(0,-1),I(1),I(0))))
    examples.append(((I(0),I(0),I(0)),(I(2),I(-3),I(1)),(I(0),I(1),I(0))))
    # Exceptional parameter-field tagging: (lambda,u) for both conjugates.
    paths=examples[-2]
    marker=set()
    for u in (I(0,1),I(0,-1)):
        marker.update((ev(a,u),u) for a in paths)
    assert len(marker)<len(paths)*2
    examples.append(tuple(marker))
    out=[recover(x) for x in examples]
    print(len(out),"support panels,",sum(x for x,y in out),
          "slope calls and",sum(y-1 for x,y in out),
          "formal root branches; nonsplit exceptional tagging PASS")
if __name__=="__main__":main()
