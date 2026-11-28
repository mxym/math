#!/usr/bin/env python3
"""Exact clique passing-role, invertible interpolation and dummy padding checks."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial
from random import Random
rng=Random(120829)
profiles=tuples=colored=0
for n in range(1,7):
    edges=list(combinations(range(n),2))
    graphs=[]
    for mask in range(1<<len(edges)) if n<=4 else range(25):
        g={e for i,e in enumerate(edges) if (mask>>i&1 if n<=4 else rng.randrange(2))}
        graphs.append(g)
    for g in graphs:
        for k in range(1,min(n,4)+1):
            readout=[(-1)**(i-1)*comb(k+1,i) for i in range(1,k+2)]
            for b in range(k+1):
                assert sum(c*i**b for i,c in enumerate(readout,start=1))==int(b==0)
            def edge(a,b): return tuple(sorted((a,b))) in g
            count=Counter()
            for xs in product(range(n),repeat=k):
                trace=eval_inv=0
                for i,u in product(range(k),range(n)):
                    bad=sum(not (v==u if i==j else edge(u,v)) for j,v in enumerate(xs))
                    trace+=int(bad==0)
                    eval_inv+=sum(c*l**bad for l,c in enumerate(readout,start=1))
                assert trace==eval_inv==sum(all(i==j or edge(u,v) for j,v in enumerate(xs))
                                             for i,u in enumerate(xs))
                assert 0<=trace<=k
                count[trace]+=1;tuples+=1
            expected=sum(all(e in g for e in combinations(s,2)) for s in combinations(range(n),k))
            assert count[k]==factorial(k)*expected
            # Unweighted inactive block: each dummy choice t has exactly t
            # selected identity coordinates for every old role tuple.
            padded=count.copy()
            for t in range(k+1):
                padded[sum(i<t for i in range(k))]+=n**k
            assert set(padded)==set(range(k+1))
            assert padded[k]-n**k==factorial(k)*expected
            profiles+=1
            # Disjoint colour domains give one assignment per coloured clique.
            C=[tuple(u for u in range(n) if u%k==i) for i in range(k)]
            exact=0
            for xs in product(*C):
                passed=sum(all(i==j or edge(u,v) for j,v in enumerate(xs))
                           for i,u in enumerate(xs))
                exact+=passed==k
            expected_col=sum(len({u%k for u in s})==k and all(e in g for e in combinations(s,2))
                             for s in combinations(range(n),k))
            assert exact==expected_col;colored+=1
print(f"PASS: {profiles} exact graph profiles, {tuples} ordered assignments and {colored} coloured counting panels")
