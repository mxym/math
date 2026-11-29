#!/usr/bin/env python3
"""Exact finite checks for FactorSingleBusExactCount.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def el(x):
    return x if isinstance(x,tuple) else (F(x),F(0))


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def mul(x,y):
    a,b=x
    c,d=y
    return a*c+3*b*d,a*d+b*c


def mat(rows):
    return tuple(tuple(map(el,r)) for r in rows)


def mv(A,x):
    return tuple((sum(z[0] for z in rr),sum(z[1] for z in rr))
                 for rr in ([mul(a,b) for a,b in zip(row,x)] for row in A))


def trans(A):
    return tuple(zip(*A))


I=mat(((1,0,0),(0,1,0),(0,0,1)))
X=mat(((1,0,0),(0,-1,0),(0,0,-1)))
DEC=mat(((1,0,0),(0,0,0),(0,0,0)))
E=(I,mat(((0,0,-1),(0,1,0),(1,0,0))))
C=(mat(((1,0,0),(0,0,-1),(0,1,0))),
   mat(((0,-1,0),(1,0,0),(0,0,1))))
Z=(mat((((F(0),F(1,2)),-F(1,2),0),
        (F(1,2),(F(0),F(1,2)),0),(0,0,1))),
   mat((((F(0),F(1,2)),F(1,2),0),
        (-F(1,2),(F(0),F(1,2)),0),(0,0,1))))
START=tuple(map(el,(1,0,0)))


def rotations(kind,bits):
    if kind=="eq3":
        a,b,c=bits
        return E[a],C[b],trans(E[c])
    if kind=="eq2":
        a,c=bits
        return E[a],trans(E[c])
    a,b=bits
    return Z[a],Z[b^(kind=="ne")]


def block(kind,bits,w=START):
    for A in rotations(kind,bits):
        w=mv(A,w)
    return w


def tables():
    counts=0
    for g,k in (("eq3",3),("eq2",2),("eq",2),("ne",2)):
        for w in product((0,1),repeat=k):
            xy=block(g,w)[0]
            if g.startswith("eq") and len(g)>2:
                ans=int(len(set(w))==1)
            else:
                penalty=(w[0]==w[1]) if g=="eq" else (w[0]!=w[1])
                ans=F(1,2**penalty)
            assert xy==el(ans)
            counts+=1
    return counts


def layout(t,terms,copies):
    groups=[[] for _ in range(t)]
    next_id=0
    nodes=[]
    for a,b,weight in terms:
        for _ in range(copies*abs(weight)):
            groups[a].append(next_id)
            groups[b].append(next_id+1)
            nodes.append(("eq" if weight>0 else "ne",(next_id,next_id+1)))
            next_id+=2
    for group in groups:
        if len(group)==0:
            next_id+=1
        elif len(group)==2:
            nodes.append(("eq2",tuple(group)))
        elif len(group)>2:
            prev=group[0]
            for idx,bit in enumerate(group[1:-1],1):
                if idx==len(group)-2:
                    nxt=group[-1]
                else:
                    nxt=next_id
                    next_id+=1
                nodes.append(("eq3",(prev,bit,nxt)))
                prev=nxt
    deg=Counter(e for g,sites in nodes for e in sites)
    assert max(deg.values(),default=0)<=2
    return next_id,nodes


def spin_counts(t,terms):
    Fh=Counter()
    for s in product((0,1),repeat=t):
        E=sum(abs(w)*(s[a]==(s[b] if w>0 else 1-s[b])) for a,b,w in terms)
        Fh[E]+=1
    return Fh


def averaged_exact():
    records=0
    cse=0
    for t,terms,j in (
        (3,[(0,1,1),(0,2,-1)],1),
        (2,[(0,1,-1)],3),
        (3,[(0,1,1)],2),
        (2,[(0,1,1),(0,1,-1)],1),
        (1,[],2),
    ):
        n,net=layout(t,terms,j)
        vals=F(0)
        for x in product((0,1),repeat=n):
            weight=F(1)
            y=START
            for typ,ix in net:
                local=tuple(x[i] for i in ix)
                y=mv(DEC,block(typ,local,y))
                weight*=block(typ,local)[0][0]
            assert y[0]==el(weight)
            vals+=y[0][0]
        ans=sum(F(v,2**(j*h)) for h,v in spin_counts(t,terms).items())
        assert vals==ans
        records+=2**n
        cse+=1
    return cse,records


def dephaser_conventions():
    # Explicit average over the once-used dephaser control bits,
    # not replacing them by midpoint projections.
    N=0
    for a,b,c,d in product((0,1),repeat=4):
        true=el(0)
        for k in (I,X):
            y=block("eq",(a,b))
            y=mv(k,y)
            y=block("eq3",(b,c,d),y)
            true=add(true,y[0])
        pred=mv(DEC,block("eq",(a,b)))
        pred=block("eq3",(b,c,d),pred)
        assert el(2*pred[0][0])==true
        N+=1
    return N


def one_query_digits():
    ran=Random(174)
    checks=0
    max_nodes=0
    for t in range(2,8):
        for _ in range(8):
            terms=[(a,b,ran.choice((-2,-1,1,2)))
                   for a in range(t) for b in range(a+1,t) if ran.randrange(3)==0]
            hist=spin_counts(t,terms)
            B=sum(abs(x[2]) for x in terms)
            R=2**(t+1)
            n,net=layout(t,terms,t+1)
            finalp=(1+sum(F(v,R**h) for h,v in hist.items())/2**n)/2
            val=(2*finalp-1)*2**n*R**B
            assert val.denominator==1
            for k in range(B+1):
                assert val.numerator//R**(B-k)%R==hist[k]
                checks+=1
            assert R>max(hist.values())
            max_nodes=max(max_nodes,len(net))
    return checks,max_nodes


if __name__ == "__main__":
    print("EXACT block truth entries",tables())
    print("EXACT conditional networks/assignments",*averaged_exact())
    print("EXACT fresh-leaf averaging cases",dephaser_conventions())
    print("EXACT recovered base digits/max blocks",*one_query_digits())
    print("PASS")
