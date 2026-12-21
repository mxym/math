from itertools import product,combinations_with_replacement,combinations
D=(5,6,9,10,12)
def margins(t):
 a,b,c=t
 return (20+a+b,20+a+c,20+b+c)
opts={i:[p for p in product(D,repeat=3) if sum(p)==i] for i in range(61)}
def tables(a,b):
 return [x for x in product(*(opts[r] for r in margins(a))) if tuple(map(sum,zip(*x)))==margins(b)]
for q in range(18,25):
 t=[p for p in combinations_with_replacement(D,3) if sum(p)==q]
 n=sum(len(tables(a,b)) for a,b in combinations_with_replacement(t,2))
 print(q,n)
 assert n=={18:6,19:3}.get(q,0)
t=(5,5,9);g=tables(t,t)
assert all(any(x[i][j]==y[i][k]==z[j][k]==12 for i,j,k in product(range(3),repeat=3)) for x,y,z in product(g,repeat=3))
print('PASS')

