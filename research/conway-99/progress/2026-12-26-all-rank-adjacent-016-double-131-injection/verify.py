from itertools import product
assert 36+23-2*14==31 and (31-11)//2==10
assert 2*23-2*2==42 and (36+36-42)//2==15
for i,j in product(range(2),repeat=2):
    constrained={(a,b) for a,b in product(range(2),repeat=2) if a==i or b==j}
    assert len(constrained)==3
    assert sum(2 if (a,b) in constrained else 8 for a,b in product(range(2),repeat=2))==14<15
assert 24+23-28<21
print("PASS: each source gives two real 131s, and 15>14 rules out reuse at a different negative edge.")
