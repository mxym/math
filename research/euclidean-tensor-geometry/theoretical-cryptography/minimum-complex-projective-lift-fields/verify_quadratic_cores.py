#!/usr/bin/env python3
"""Cyclotomic fixed-field verification of signed and Gaussian core classes."""
from collections import Counter, deque
from math import gcd


def F2(k):
    start=frozenset((0,))
    q=deque([start])
    seen={start}
    while q:
        T=q.popleft()
        yield T
        for x in range(1<<k):
            if x not in T:
                A=T|frozenset(x^y for y in T)
                if A not in seen:
                    seen.add(A)
                    q.append(A)


N=120
U=tuple(u for u in range(1,N) if gcd(u,N)==1)
# Coordinate labels: -1, 2, 3, 5 in a signed square-class basis.
sign={u:(int(u%4==3) | (int(u%8 in (3,5)) << 1) |
         (int(u%12 in (5,7)) << 2) | (int(u%5 in (2,3)) << 3)) for u in U}


def parity(x):
    return x.bit_count()%2


C_count=Counter()
roots=Counter()
cores=0
all_fields=0
for T in F2(4):
    H=tuple(u for u in U if all(not parity(sign[u]&x) for x in T))
    assert len(T)*len(H)==len(U)
    available=[]
    for c in range(8):
        if any(all(((u-1)*a+N//2*parity(sign[u]&(c<<1)))%N==0 for u in H)
               for a in range(N)):
            available.append(c)
    C=frozenset(available)
    mu=sum(all((u-1)*a%N==0 for u in H) for a in range(N))
    all_fields+=1
    assert len(C)<=len(T)
    # The equality criterion is absence of primitive eighth roots.
    assert (len(C)==len(T))==(mu%8!=0)
    if len(C)==len(T):
        image={t>>1 for t in T}
        if 1 in T:
            assert 1 not in image and C==image|{x^1 for x in image}
        else:
            assert C==image
        C_count[C]+=1
        roots[mu]+=1
        cores+=1
for C,num in C_count.items():
    assert num==len(C)+(len(C)//2 if 1 in C else 0)
assert set(roots)<={2,4,6,12}
print("degree-bounded multiquadratic fields / saturated cores / distinct magnitude spaces:",
      all_fields,cores,len(C_count))
print("saturated core counts by roots-of-unity order:",sorted(roots.items()))


def primes(n):
    p=2
    out=[]
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        out.append(n)
    return out


good=[]
for M in range(2,4097,2):
    ps=primes(M)
    phi=M
    for p in ps:
        phi-=phi//p
    ram=len(ps)-(M%4==2)
    # If phi=2^t and t<=#possible ramified primes, degree saturation
    # can occur in the roots-of-unity cyclotomic part.
    if phi&(phi-1)==0 and (phi.bit_length()-1)<=ram:
        good.append(M)
assert good==[2,4,6,12]
print("saturation roots-of-unity orders via finite totient checks:",good)
