#!/usr/bin/env python3
"""Exact finite sanity checks for marked spines and tensor-basis erasure."""
from functools import lru_cache
from itertools import product
from fractions import Fraction
from random import Random

I = (1, 0, 0, 1)
Z = (0, 0, 0, 0)
LOW = (1, 0, 1, 1)
UP = (1, 1, 0, 1)
SWAP = (0, 1, 1, 0)
P = (1, 0, 0, 0)

def mm(x, y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)

def conv(x, y):
    return tuple(mm(a,b) for a,b in zip(x,y))

def rankbasis(items, lift):
    piv = {}
    out = []
    for item in sorted(items):
        z = [Fraction(a) for a in lift(item)]
        for j, row in sorted(piv.items()):
            if z[j]:
                a = z[j]
                z = [x-a*y for x, y in zip(z,row)]
        j = next((j for j,x in enumerate(z) if x), None)
        if j is not None:
            a = z[j]
            piv[j] = [x/a for x in z]
            out.append(item)
    return tuple(out)

def tens2(x):
    return (1,)+x+tuple(a*b for a in x for b in x)

rng = Random(20160817)
totals = [0]*5
for trial in range(144):
    k = 2+trial%3
    zero = (I,)*(k+1)
    vis = {j for j in range(k+1) if j%2 == 0}
    hid = set(range(k+1))-vis
    types = []
    prods = []
    levels = { (i,j):[] for i in range(k+1) for j in range(i,k+1)}
    # A typed CNF DAG with repeated state pairs and genuinely variable split
    # rules. A terminal yield is a phase-coloured matrix or marker identity.
    for h in range(4):
        for i in range(k+1):
            for j in range(i,k+1):
                key = len(types)
                types.append((i,j))
                levels[i,j].append(key)
                rules = []
                if i == j:
                    pool = (I,LOW,UP,SWAP) if i in vis else (Z,I,P,SWAP,(1,-1,0,1))
                    for a in (rng.sample(pool, rng.randint(1,3)) if i in vis else rng.sample(pool, rng.randint(1,2))+[(a,0,0,a) for a in range(1,5)]):
                        rules.append(("leaf",a))
                elif j==i+1:
                    rules.append(("leaf",I))
                if h:
                    for u in rng.sample(range(i,j+1),min(j-i+1,2)):
                        left = [x for x in levels[i,u] if x < key and x//((k+1)*(k+2)//2)<h]
                        right = [x for x in levels[u,j] if x < key and x//((k+1)*(k+2)//2)<h]
                        rules.append(("bin",rng.choice(left),rng.choice(right)))
                prods.append(rules)
    root = levels[0,k][-1]

    @lru_cache(None)
    def brute(n):
        i,j = types[n]
        ans = set()
        for r in prods[n]:
            if r[0] == "leaf":
                ans.add(zero[:i]+(r[1],)+zero[i+1:] if i==j else zero)
            else:
                ans.update(conv(x,y) for x,y in product(brute(r[1]),brute(r[2])))
        return ans

    @lru_cache(None)
    def spines(n, mask):
        i,j=types[n]
        assert i<j
        # Each record is two ordered blocks and either a terminal or a fork.
        todo=[(n,zero,zero)]
        paths=set()
        while todo:
            a,L,R=todo.pop()
            for r in prods[a]:
                if r[0]=="leaf":
                    assert j==i+1
                    paths.add((L,R,()))
                    continue
                b,c=r[1:]
                lmid,rmid=types[b][1],types[c][0]
                assert lmid==rmid
                if i<lmid<j:
                    paths.add((L,R,(b,c)))
                else:
                    side,child,left=(b,c,True) if lmid==i else (c,b,False)
                    phase=types[side][0]
                    vals=brute(side)
                    if mask and phase in hid:
                        keep=rankbasis({x[phase] for x in vals},tens2)
                        assert set(keep)<={x[phase] for x in vals}
                        vals={zero[:phase]+(v,)+zero[phase+1:] for v in keep}
                    for x in vals:
                        todo.append((child,conv(L,x),R) if left else (child,L,conv(x,R)))
        ans=set()
        for L,R,fork in paths:
            mid={zero} if not fork else {conv(x,y) for x,y in product(spines(fork[0],mask),spines(fork[1],mask))}
            ans.update(conv(conv(L,y),R) for y in mid)
        return ans

    B=brute(root)
    U=spines(root,False)
    C=spines(root,True)
    assert U==B and C<=B
    coeff = [rng.randrange(-1,2) for j in range(5)]
    def open_test(x):
        # Product of two spans, plus linear and quadratic hidden
        # terms. Multidegree <= 2 in each hidden phase.
        h=sorted(hid)
        V=x[0]
        e=x[h[0]]
        f=x[h[-1]]
        return coeff[0]*e[0]**2*f[3]**(len(h)-1)+coeff[1]*e[1]*V[2]+coeff[2]*f[0]*f[3]+coeff[3]*e[3]*f[0]+coeff[4]
    def proj(xs):
        return {tuple(x[j] for j in sorted(vis)) for x in xs if open_test(x)!=0}
    assert proj(B)==proj(C)
    totals[0]+=len(B)
    totals[1]+=len(C)
    totals[2]+=len(proj(B))
    totals[3]+=len({tuple(x[j] for j in sorted(vis)) for x in B}-proj(B))
    totals[4]+=sum(len(level) for level in levels.values())
assert totals[3]>0 and totals[1]<totals[0]
print("typed skeletons:", 144, *totals)

def powers(a,n):
    v=I
    for _ in range(n):
        v=mm(v,a)
    return v
for i,j in product(range(13),range(9)):
    A,B=powers(LOW,i),powers(UP,i)
    H=powers(SWAP,2*j)
    good=mm(mm(mm(mm(A,P),H),P),B)
    assert good==(1,i,i,i*i) and good[0]*good[3]==good[1]**2
    Bbad=powers(UP,i+1)
    Ybad=mm(mm(A,P),Bbad)
    assert Ybad[1]-Ybad[2]==Ybad[0]==1 and Ybad[0]*Ybad[3]==Ybad[1]*Ybad[2]
    assert mm(mm(mm(mm(A,P),powers(SWAP,2*j+1)),P),Bbad)==Z
sample={(1,i,i,i*i) for i in range(13)}
assert len(rankbasis(sample,lambda x:x))==3
print("guarded conic:", 2*13*9, "visible-span-dimension", 3)
