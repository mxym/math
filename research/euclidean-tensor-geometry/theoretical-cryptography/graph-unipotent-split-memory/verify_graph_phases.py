#!/usr/bin/env python3
"""Exact finite graph-phase counts, checked against literal affine steps."""
from itertools import product
from math import isqrt


def powers(n, reverse):
    e=[int((j%2==0) if reverse else (j%2==1)) for j in range(n)]
    acc=sum(e)
    out=[]
    for h in e:
        if reverse:
            out.append(-acc)
            acc-=h
        else:
            acc-=h
            out.append(acc)
    return out


def interval_oracle(w,R):
    ws=sorted(w)
    cap=2*R
    pref=[0]
    rev=[0]
    for a,b in zip(ws,ws[::-1]):
        pref.append(pref[-1]+a)
        rev.append(rev[-1]+b)
    span=len(w)*R
    base=-R*sum(w)
    def endpoints(y):
        q,r=divmod(y+span,cap)
        return (base+cap*pref[q]+(r*ws[q] if r else 0)-span,
                base+cap*rev[q]+(r*ws[-q-1] if r else 0)+span)
    return endpoints


def closed_count(n,R):
    plus=interval_oracle(powers(n,False),R)
    minus=interval_oracle(powers(n,True),R)
    hits=0
    for y in range(-n*R,n*R+1):
        a,b=plus(y)
        c,d=minus(y)
        hits+=max(0,min(b,d)-max(a,c)+1)
    return (1+n%2)*hits+1


def literal_sets(n,R,reverse):
    vals=list(product(range(-R,R+1),repeat=2))
    # The digit graph, including both middle vertices, is traversed directly.
    E=[(0,1,0),(0,2,0),(1,0,1),(2,0,1)]
    states={(0,0,0)}
    for _ in range(n):
        if reverse:
            states={(v,x+a-h*(y+b),y+b) for u,x,y in states for v,end,h in E if end==u for a,b in vals}
        else:
            states={(v,x+h*y+a,y+b) for u,x,y in states for start,v,h in E if start==u for a,b in vals}
    return states


def literal_check():
    graph_cases=slice_cases=0
    for R in (1,2):
        for n in range(1,8):
            P=literal_sets(n,R,False)
            Q=literal_sets(n,R,True)
            sets=[P,Q]
            for i,T in enumerate(sets):
                for u in ((1,2) if n%2 else (0,)):
                    bound=interval_oracle(powers(n,bool(i)),R)
                    for y in range(-n*R,n*R+1):
                        xs={x for v,x,j in T if v==u and j==y}
                        a,b=bound(y)
                        assert xs==set(range(a,b+1))
                        slice_cases+=1
            assert len(P&Q)+1==closed_count(n,R)
            graph_cases+=1
    return graph_cases,slice_cases


print("literal graph counts and signed slice checks:",*literal_check())
R=6
# All inequalities here are exact rational enclosures of the explicit leading coefficient.
D=10**18
s2=isqrt(2*D*D)
assert s2*s2<=2*D*D<(s2+1)*(s2+1)
out=[]
for n in (12,23,46,125,256,511):
    v=closed_count(n,R)
    a=R*R*(4*s2-5*D)*(1+n%2)
    b=a+4*R*R*(1+n%2)
    assert max(abs(6*D*v-a*n**3),abs(6*D*v-b*n**3))<6*D*100*R*R*n*n
    out.append(v)
print("exact R=6 phases, n=12/23/46/125/256/511:",out)
