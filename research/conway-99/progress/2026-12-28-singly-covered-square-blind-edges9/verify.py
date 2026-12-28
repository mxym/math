from itertools import combinations,product
from fractions import Fraction
S=tuple(range(4));L=(4,6);U=(5,7)
edges={tuple(sorted(ij))for i in S for ij in [(i,(i+1)%4),(i,i+4),((i+1)%4,i+4)]}|{L}
def adj(i,j):return tuple(sorted((i,j)))in edges
def short(n,e,r,l,u,b):
    x=[r]*4+[l,u]*2;old=n+sum(x);q=old-9*b
    y=[sum(a*(3*(j==i)-adj(i,j))for i,a in enumerate(x))+b for j in range(8)]
    norm=(21*n+2*n*n-14*e+4*n*sum(x)+99*b*b-22*b*old+
        sum(a*h*(23 if i==j else 2-7*adj(i,j))for i,a in enumerate(x)for j,h in enumerate(x)))
    return q,norm,y
layers=[(n,e)for n in range(17)for e in range(10,n*(n-1)//2+1)if 2*e<=3*n-2*Fraction(n*n,19)]
assert layers==[(n,10)for n in range(11,17)]
for n,no in zip(range(11,16),(25,32,43,58,57)):
    q,N,y=short(n,10,-4,-3-(n==15),-2,-2)
    assert N==no and N<11*q+sum(h*(h+1)for h in y)
assert short(16,10,-5,-4,-3,-2)==(0,14,[0]*4+[0,-1,0,-1])
assert short(16,10,-4,-3,-2,-1)==(-1,23,[0]*4+[1]*4)
assert len(edges)==13 and (21*8+2*8**2-14*13)+99-22*8==37
assert [(a,b)for a in range(17)for b in range(17)if a+b==16 and a+2*b==20]==[(12,4)]
for m in range(4):
    for rows in product(range(1<<m),repeat=4):
        if not all((i&j).bit_count()==2 for i,j in combinations(rows,2)): continue
        assert any(sum((x>>i&1)*(x>>j&1)for x in rows)>2 for i,j in combinations(range(m),2))
print('PASS exact layers 11..16, 5 strict mass obstructions, last 014+123 and Fano intersection obstruction')
