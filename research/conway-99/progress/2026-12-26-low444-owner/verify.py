from itertools import combinations, product

pure = ((20,6,6),(6,20,6),(6,6,20))
mixed = ((16,7,7),(7,20,6),(7,6,20))

def test(A):
    B = pure
    rows = []
    for i in range(3):
        n=A[i][i]
        alphabet = ([7,8,10,11] if n==16 else [5,6,7,8,9,10,12,13])
        rows.append(set(r for r in product(alphabet,repeat=3) if sum(r)==sum(A[i])))
    total=kept=0
    for u,v in product(*rows[:2]):
        w=tuple(sum(B[i])-u[i]-v[i] for i in range(3))
        if w not in rows[2]: continue
        total+=1; M=(u,v,w)
        edges=[(i,j,A[i][i]+B[j][j]-2*M[i][j]) for i,j in product(range(3),repeat=2)]
        short=[e for e in edges if e[2] in (14,16)]
        good=True
        for (i,j,c),(k,l,d) in combinations(short,2):
            t=A[i][k]+B[j][l]-M[i][l]-M[k][j]
            if (c,d)==(14,14) and t==0: good=False
            if abs(t)>(4 if c==d else 6): good=False
        kept+=good
    return total, kept
assert test(pure)==(159,0) and test(mixed)==(18,0)
print("PASS: pure/pure 159 -> 0; mixed/pure 18 -> 0")
