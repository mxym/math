#!/usr/bin/env python3
"""Check finite cardinality and collision lemmas on artificial tables only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


class Ring:
    def __init__(self, q, residues, add, mul):
        self.q = q
        self.residues = residues
        self.add, self.mul = add, mul

    def dot(self, x, y):
        z = 0
        for a, b in zip(x, y):
            z = self.add(z, self.mul(a,b))
        return z


def exact_cardinalities():
    gen = Random(5)
    checks = 0
    for r in (Ring(2,(2,),lambda a,b:(a+b)%2,lambda a,b:a*b%2),
              Ring(4,(2,),lambda a,b:(a+b)%4,lambda a,b:a*b%4),
              Ring(6,(2,3),lambda a,b:(a+b)%6,lambda a,b:a*b%6),
              Ring(4,(2,2),lambda a,b:a^b,lambda a,b:a&b)):
        q = r.q
        for d,t in ((2,1),(3,2)):
            X = tuple(product(range(q),repeat=d))
            Y = tuple(product(range(q),repeat=t))
            unit = tuple(b for b in Y if len({r.dot(b,y) for y in Y})==q)
            rho = F(len(unit),len(Y))
            law = F(1)
            for Q in r.residues:
                law*=1-F(1,Q**t)
            assert rho==law>=F(1,q)
            assert F(q**t-1,q**d)<rho
            for case in range(5):
                labels = list(Y)*(q**(d-t))
                if case in (1,2,3):
                    gen.shuffle(labels)
                if case==4:
                    labels=list(Y)+[Y[0]]*(q**d-q**t)
                    gen.shuffle(labels)
                fibers=defaultdict(list)
                for i,y in enumerate(labels):
                    fibers[y].append(X[i])
                L={x:labels[i] for i,x in enumerate(X)}
                J=set()
                for bucket in fibers.values():
                    neg=tuple(next(z for z in range(q) if r.add(z,j)==0)
                              for j in bucket[0])
                    for x in bucket:
                        J.add(tuple(r.add(a,b) for a,b in zip(neg,x)))
                annih={a for a in X if all(r.dot(a,j)==0 for j in J)}
                # Compute double annihilator as an independent way to count
                # the span of the difference generators.
                span={x for x in X if all(r.dot(a,x)==0 for a in annih)}
                assert len(span)*len(annih)==q**d
                assert len(annih)<=q**t
                samerows=0
                for a in X:
                    # Check one arbitrary unimodular target row per table.
                    b=unit[case%len(unit)]
                    target=defaultdict(set)
                    for x in X:
                        target[r.dot(a,x)].add(r.dot(b,L[x]))
                    if max(map(len,target.values()))==1:
                        assert a in annih and any(a) and len(target)==q
                        samerows+=1
                    checks+=1
                assert samerows<=q**t-1
    return checks


def field_checks():
    gen = Random(12)
    collision=0
    reciprocal=0
    averaged=0
    for q,d,t in ((2,2,1),(2,3,1),(2,3,2),(3,2,1),(3,3,2),(5,2,1)):
        X=tuple(product(range(q),repeat=d))
        Y=tuple(product(range(q),repeat=t))
        R=lambda a,b:sum(x*y for x,y in zip(a,b))%q
        num=q**(d-t)
        for case in range(20):
            labels=list(Y)*num
            if case:
                gen.shuffle(labels)
            L=dict(zip(X,labels))
            p,coll,mins=[],[],[]
            for a in X:
                camps=defaultdict(Counter)
                for s in X:
                    camps[L[s]][R(a,s)]+=1
                ca=sum(F(sum(x*x for x in row.values()),num*num)
                       for row in camps.values())/len(Y)
                pa=sum(F(max(row.values()),num)
                       for row in camps.values())/len(Y)
                assert (pa-F(1,q))**2<=(1-F(1,q))*(ca-F(1,q))
                p.append(pa)
                coll.append(ca)
                e=[]
                for b in Y[1:]:
                    # Conditional tables for fully declared independent labels.
                    table=defaultdict(Counter)
                    for s in X:
                        table[R(a,s)][R(b,L[s])]+=1
                    err=1-F(sum(max(row.values()) for row in table.values()),len(X))
                    if any(a):
                        assert err>=(1-pa)/2
                        reciprocal+=1
                    else:
                        assert err==1-F(1,q)
                    e.append(err)
                mins.append(min(e))
                collision+=1
            assert sum(coll)/len(X)-F(1,q)==(1-F(1,q))*F(q**t,q**d)
            assert (sum(coll[1:])-F(len(X)-1,q))/len(X)==(
                1-F(1,q))*F(q**t-1,q**d)
            rho=1-F(1,q**t)
            # Any probability mass rho allocated to nonzero b is bounded
            # below by the least costs from that many uniform input rows.
            e_low=sum(sorted(mins)[:int(rho*len(X))])/len(X)
            B=(1-F(1,q))*rho/2
            assert e_low>=B or (B-e_low)**2<=B**2/q**(d-t)
            averaged+=1
    return collision,reciprocal,averaged


if __name__=="__main__":
    print("PASS: exact CRT annihilator and fibre-cardinality rows:",exact_cardinalities())
    print("PASS: field collision / reciprocity / averaged-bound tables:",*field_checks())
