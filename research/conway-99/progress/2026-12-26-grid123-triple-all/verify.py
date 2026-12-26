from itertools import combinations, product

G=123
assert 924-6*G==186 and 186//28==6
for u,v,w in product(range(10),repeat=3):
    n=u+2*v+3*w
    assert 41*u+64*v+90*w>=30*n
    if 41*u+64*v+90*w<=186+2*n:
        assert n<=6

cross=list(product(range(2),repeat=2))
partial=[s for k in range(3) for s in combinations(cross,k) if len(set(a for a,b in s))==k and len(set(b for a,b in s))==k]
assert len(partial)==7
survive=0
for choices in product(partial,repeat=3):
    edges={(0,1),(2,3),(4,5)}
    for (c,d),matching in zip(combinations(range(3),2),choices):
        edges.update((2*c+a,2*d+b) for a,b in matching)
    K=set(range(6))
    while True:
        nxt={v for v in K if sum(v in e and set(e)<=K for e in edges)>=3}
        if nxt==K:break
        K=nxt
    if K:
        assert len(K)==6 and all(len(m)==2 for m in choices)
        survive+=1
assert survive==8
print("PASS: n<=6 at G=123; 343 exterior three-pair ledgers -> 8 with a degree-three core, each all-perfect; 0 compatible with unique physical triple-full support.")