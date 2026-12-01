#!/usr/bin/env python3
"""Exact small checks for the passive compositional gap bound."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial, prod


def bit(x, i):
    return (x >> i) & 1


def one_gate(state, gate):
    name,*ix = gate
    out = [0]*len(state)
    for x,v in enumerate(state):
        if v == 0:
            continue
        if name == "h":
            i = ix[0]
            y = x & (~(1 << i))
            out[y] += v
            out[y | (1 << i)] += v*(-1)**bit(x,i)
        elif name == "cx":
            i,j = ix
            out[x ^ (bit(x,i) << j)] += v
        elif name == "ccx":
            i,j,k = ix
            out[x ^ ((bit(x,i) & bit(x,j)) << k)] += v
        elif name == "x":
            out[x ^ (1 << ix[0])] += v
        elif name == "z":
            out[x] += v*(-1)**bit(x,ix[0])
        else:
            raise AssertionError(gate)
    return out


def make_middle(n, addresses, table):
    dummy = 2*n-1
    word = []
    for j,addr in enumerate(addresses):
        compute = [("x",i) for i in range(n) if not bit(addr,i)]
        prev = 0
        for i in range(1,n):
            nw = n+i-1
            compute.append(("ccx",prev,i,nw))
            prev = nw
        phase = ("z",prev) if bit(table,j) else ("x",dummy)
        word += compute+[phase]+list(reversed(compute))
    return word


def context(n, addr):
    dummy = 2*n-1
    W = [("h",dummy), ("h",0)]
    W += [("cx",0,i if bit(addr,i) else dummy) for i in range(1,n)]
    return W


def test_addresses():
    for n in [2,3,4]:
        addresses = list(range(1,min(2**n,9),2))
        all_words = [make_middle(n,addresses,a) for a in range(1 << len(addresses))]
        assert len({len(w) for w in all_words}) == 1
        assert len({len(context(n,j)) for j in addresses}) == 1
        for a,j in product(range(len(all_words)),range(len(addresses))):
            W = context(n,addresses[j])
            state = [1]+[0]*((1 << (2*n))-1)
            for g in W+all_words[a]+list(reversed(W)):
                state = one_gate(state,g)
            assert state == [4*int(x == bit(a,j)) for x in range(len(state))]
    print("exact same-length native phase dictionaries and both output-bit values in all contexts")


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def rot(t):
    p, q = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    return [[p,-q],[q,p]]


def law2(U, x, y):
    states = {(0,0):F(1)}
    for j,num in enumerate([x,y]):
        for _ in range(num):
            out = defaultdict(F)
            for (a,b),v in states.items():
                out[a+1,b] += U[0][j]*v
                out[a,b+1] += U[1][j]*v
            states = out
    law = {(a,b):v*v*F(factorial(a)*factorial(b),factorial(x)*factorial(y))
           for (a,b),v in states.items()}
    assert sum(law.values())==1
    return law


def tv_bound_tests():
    for n in [1,2,5,8,12]:
        x,y=n//3,n-n//3
        for diff in [F(1,3),F(1,16),F(1,400),F(1,27000)]:
            A,B = rot(F(1,7)),rot(F(1,7)+diff)
            original_distance_sq = sum((z-w)**2 for az,bz in zip(A,B) for z,w in zip(az,bz))
            prefix,suffix=rot(F(2,3)),rot(F(4,9))
            P,Q = (matmul(suffix,matmul(U,prefix)) for U in [A,B])
            assert sum((z-w)**2 for az,bz in zip(P,Q) for z,w in zip(az,bz)) == original_distance_sq
            Aout,Bout=law2(P,x,y),law2(Q,x,y)
            choices = [lambda r: r[0]%2==1, lambda r:r[0]>=n//2, lambda r:r[0]==0]
            for herald,pick in product(choices,repeat=2):
                ha,hb=(sum(v for r,v in law.items() if herald(r)) for law in [Aout,Bout])
                pa,pb=(sum(v for r,v in law.items() if herald(r) and pick(r)) for law in [Aout,Bout])
                assert 0 <= pa <= ha <= 1 and 0 <= pb <= hb <= 1
                assert (pa-pb)**2 <= 4*n*n*original_distance_sq
                if ha and hb:
                    bound_sq = 16*n*n*original_distance_sq/min(ha,hb)**2
                    assert (pa/ha-pb/hb)**2 <= bound_sq
    print("exact Fock occupation normalization, common-context rotation and joint/conditional stability")


if __name__ == "__main__":
    test_addresses()
    tv_bound_tests()
