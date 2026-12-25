"""Canonical 016 deck and its green/032 root choices."""
from itertools import combinations, combinations_with_replacement
from collections import Counter,defaultdict
R=(53,77,83,106,154,166,169,212);L,H=255,65280;ALL=L|H
nb=[x<<8 for x in R]+[sum(1<<i for i,q in enumerate(R) if q>>j&1) for j in range(8)]
xs=lambda m:[i for i in range(16) if m>>i&1]
mask=lambda xs:sum(1<<j for j in xs)
cnt=int.bit_count
gr={}
for p,q in combinations(range(8),2):
    nv=H&~(nb[p]|nb[q])
    if cnt(nv)==2:
        r=(1<<p)|(1<<q)|nv
        gr[r]=mask(i for i in range(16) if cnt(nb[i]&r)==2)
assert len(gr)==20
sel=[mask((0,1,2,7,9,11,13,15))];sel.append(ALL^sel[0])
assert all(sum(cnt(nb[i]&s) for i in xs(s))==8 for s in sel)
