#!/usr/bin/env python3
"""Exact finite checks for FactorBoundaryBindingCertificate.md."""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import product
from random import Random


def bit(x, i):
    return (x >> i) & 1


def dot(x, y):
    return (x & y).bit_count() & 1


def on_word(n, basis, word):
    d=1<<n
    state=[int(x==basis) for x in range(d)]
    count=0
    for gate,*ix in word:
        out=[0]*d
        for x, v in enumerate(state):
            if gate=="h":
                stem=x & ~(1<<ix[0])
                out[stem]+=v
                out[stem | (1<<ix[0])]+=v*(-1)**bit(x,ix[0])
            elif gate=="x":
                out[x^(1<<ix[0])]+=v
            elif gate=="cx":
                out[x^(bit(x,ix[0])<<ix[1])]+=v
            elif gate=="z":
                out[x]+=v*(-1)**bit(x,ix[0])
            elif gate=="ccz":
                out[x]+=v*(-1)**(bit(x,ix[0])&bit(x,ix[1])&bit(x,ix[2]))
            else:
                raise AssertionError(gate)
        count+=gate=="h"
        state=out
    assert sum(x*x for x in state)==1<<count
    return state,1<<count


def test_wrong_input():
    rng=Random(20261201)
    for n in [2,3,4]:
        alphabet=[("h",i) for i in range(n)] + [("cx",i,j) for i in range(n)
                    for j in range(n) if i!=j] + [("x",i) for i in range(n)]
        if n>=3:
            alphabet.append(("ccz",0,1,2))
        for a in range(15):
            C=[rng.choice(alphabet) for _ in range(10)]
            pvector,norm=on_word(n,0,C)
            true_p=F(sum(v*v for i,v in enumerate(pvector) if i&1),norm)
            fake,den=on_word(n,1,list(reversed(C)))
            check,nd=on_word(n,1,list(reversed(C))+C)
            assert check==[norm*int(x==1) for x in range(1<<n)]
            assert nd==norm**2
            overlap=F(fake[0]**2,den)
            discrepancy=1-true_p
            assert discrepancy**2 <= 1-overlap
            disp=[F(sum(v*v*(-1)**dot(s,x) for x,v in enumerate(fake)),den)
                  for s in range(1<<n)]
            assert sum(disp)/(1<<n)==overlap
            assert 1-overlap<=sum(1-disp[1<<j] for j in range(n))/2
            heavy=sum(1-t>=(discrepancy**2)/2 for t in disp)
            assert F(heavy,1<<n) >= discrepancy**2/4
    print("exact wrong pure input and both transported-generator deficit identities")


def symplectic_group_2():
    n=2
    d=1<<n
    labels=list(range(d*d))
    ID=tuple(labels)

    def gen(g,i,j=0):
        out=[]
        for x in labels:
            a,b=x%d,x//d
            if g=="h":
                c=bit(a^b,i)<<i
                a,b=a^c,b^c
            elif g=="s":
                b^=bit(a,i)<<i
            else:
                assert g=="cx"
                a^=bit(a,i)<<j
                b^=bit(b,j)<<i
            out.append(a+d*b)
        return out
    gens=[gen("h",i) for i in range(n)]+[gen("s",i) for i in range(n)]
    gens+=[gen("cx",0,1),gen("cx",1,0)]
    q=deque([ID])
    seen={ID}
    while q:
        cur=q.popleft()
        for g in gens:
            ob=tuple(g[i] for i in cur)
            if ob not in seen:
                seen.add(ob)
                q.append(ob)
    assert len(seen)==720
    return seen


def pauli(v,den,a,b):
    y=(a&b).bit_count()
    num=sum(w*v[x^a]*(-1)**dot(x,b) for x,w in enumerate(v))
    if y%2:
        assert num==0
        return F(0)
    return F(num*(-1)**(y//2),den)


def test_variance():
    n,d=2,4
    group=symplectic_group_2()
    for label in range(1,d*d):
        assert Counter(g[label] for g in group)=={i:48 for i in range(1,d*d)}
    tests=[
        ([1,1,-1,1],4),
        ([0,1,0,0],1),
        ([1,-1,0,0],2),
    ]
    for v,den in tests:
        Ds=[pauli(v,den,a,b)-int(a==0) for b in range(d) for a in range(d)]
        H2=2*(1-F(v[0]**2,den))
        var=F(d,d*d-1)*H2
        assert Ds[0]==0 and sum(a*a for a in Ds)==d*H2
        for label in range(1,d*d):
            assert sum(Ds[g[label]]**2 for g in group)/len(group)==var
        for S in [{1,4,5},{2,8,10}]:
            averaged_squared_trace_norm=sum(sum(Ds[g[l]]**2 for l in S) for g in group)/len(group)
            assert averaged_squared_trace_norm==3*var
    print("full two-qubit symplectic orbit, exact Pauli variance and fixed marginal factors")


if __name__ == "__main__":
    test_wrong_input()
    test_variance()
