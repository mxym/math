#!/usr/bin/env python3
"""Direct enumeration versus exact finite count for small cyclic complexes."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

@lru_cache(None)
def g(q, u):
    z = F(1)
    for a in range(1, u+1):
        z *= 1-F(1, q**a)
    return z

def admissible(n):
    l = len(n)
    for r in product(*(range(min(n[i], n[(i+1)%l])+1) for i in range(l))):
        h = tuple(n[i]-r[i]-r[i-1] for i in range(l))
        if min(h)>=0:
            yield r,h

def prod(xs):
    z = F(1)
    for x in xs: z *= x
    return z

def s(n): return sum(a*a for a in n)
def e(n): return sum(a*n[i-1] for i,a in enumerate(n))

def field_count(q,n,r,h):
    o2=s(n)-s(h)
    assert o2%2==0
    z=q**(o2//2)*prod(g(q,a) for a in n)/prod(g(q,a) for a in r+h)
    assert z.denominator==1
    return int(z)

@lru_cache(None)
def count(q,n,l):
    if l==0: return 1
    total=0
    for r,h in admissible(n):
        v=field_count(q,n,r,h)
        if l>1:
            v*=q**((l-1)*((s(n)-s(h))//2)+e(h))*count(q,h,l-2)
        total+=v
    return total

def tables(q,l,kind):
    order=q**l
    if kind=='Z':
        return [[(a+b)%order for b in range(order)] for a in range(order)], [[a*b%order for b in range(order)] for a in range(order)]
    assert q in (2,3,4)
    if q==4:
        def fadd(a,b): return a^b
        def fmul(a,b):
            v=(a if b&1 else 0)^((a<<1) if b&2 else 0)
            return v^7 if v&4 else v
    else:
        def fadd(a,b): return (a+b)%q
        def fmul(a,b): return a*b%q
    c=[[a//q**i%q for i in range(l)] for a in range(order)]
    def add(a,b): return sum(fadd(c[a][i],c[b][i])*q**i for i in range(l))
    def mul(a,b):
        vals=[0]*l
        for i in range(l):
            for j in range(l-i):
                vals[i+j]=fadd(vals[i+j],fmul(c[a][i],c[b][j]))
        return sum(v*q**i for i,v in enumerate(vals))
    return [[add(a,b) for b in range(order)] for a in range(order)],[[mul(a,b) for b in range(order)] for a in range(order)]

def field_rank(flat,rows,cols,add,mul):
    a=[list(flat[i*cols:(i+1)*cols]) for i in range(rows)]
    rank=0; q=len(add)
    for j in range(cols):
        k=next((k for k in range(rank,rows) if a[k][j]),None)
        if k is None: continue
        a[k],a[rank]=a[rank],a[k]
        inv=next(b for b in range(q) if mul[a[rank][j]][b]==1)
        for k in range(rank+1,rows):
            u=mul[a[k][j]][inv]
            neg=next(b for b in range(q) if add[u][b]==0)
            a[k]=[add[v][mul[neg][w]] for v,w in zip(a[k],a[rank])]
        rank+=1
    return rank

def enumerate_ring(q,n,l,kind):
    add,mul=tables(q,l,kind)
    order=q**l; h=len(n)
    cuts=[0]
    for i in range(h): cuts.append(cuts[-1]+n[(i+1)%h]*n[i])
    entries=tuple((i,a,b,[(cuts[(i+1)%h]+a*n[(i+1)%h]+j,cuts[i]+j*n[i]+b) for j in range(n[(i+1)%h])])
                  for i in range(h) for a in range(n[(i+2)%h]) for b in range(n[i]))
    a0,m0=tables(q,1,kind)
    seen={}
    total=0
    for x in product(range(order),repeat=cuts[-1]):
        good=True
        for i,a,b,js in entries:
            z=0
            for s1,s2 in js: z=add[z][mul[x[s1]][x[s2]]]
            if z: good=False; break
        if not good: continue
        total+=1
        r=tuple(field_rank([a%q for a in x[cuts[i]:cuts[i+1]]],n[(i+1)%h],n[i],a0,m0) for i in range(h))
        seen[r]=seen.get(r,0)+1
    assert total==count(q,n,l)
    predicted={}
    for r,k in admissible(n):
        z=field_count(q,n,r,k)
        if l>1: z*=q**((l-1)*((s(n)-s(k))//2)+e(k))*count(q,k,l-2)
        if z: predicted[r]=z
    assert seen==predicted
    return order**cuts[-1],total,len(seen)

def main():
    tests=[]
    for q in (2,3):
        for kind in ('Z','T'):
            for n,l in (((1,),4),((2,),2),((1,1),3),((1,2),2),((1,1,1),3),((2,1,1),2),((0,1,1,1),3),
                        ((1,2,0,2),2),((0,0,0),4)):
                tests.append((q,n,l,kind))
    for kind in ('Z','T'):
        tests += [(2,(2,),4,kind),(2,(3,),2,kind),(2,(2,2),2,kind),(2,(2,1,1),3,kind)]
    tests += [(4,(2,),2,'T'),(4,(1,1,1),2,'T'),(4,(1,2),2,'T')]
    stats=[enumerate_ring(*t) for t in tests]
    print("Mixed/equal characteristic residue-rank panels / matrices / solutions / nonempty strata:",len(tests),*(sum(v[i] for v in stats) for i in range(3)))
    print("n=2 square-zero (q=2, L=0..8):",*[count(2,(2,),l) for l in range(9)])
    print("two-cycle (1,1), (q=3, L=0..6):",*[count(3,(1,1),l) for l in range(7)])

if __name__=="__main__": main()
