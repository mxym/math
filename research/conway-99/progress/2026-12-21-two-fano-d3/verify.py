from fractions import Fraction as F
from itertools import product

def q(z):
    n=len(z)
    return sum(F(min(i,j)*(n+1-max(i,j)),n+1)*a*b
               for i,a in enumerate(z,1) for j,b in enumerate(z,1))
def invert(M):
    n=len(M); M=[list(r)+[F(i==j) for j in range(n)] for i,r in enumerate(M)]
    for i in range(n):
        k=next(j for j in range(i,n) if M[j][i]);M[i],M[k]=M[k],M[i]
        a=M[i][i];M[i]=[x/a for x in M[i]]
        for j in range(n):
            if j!=i:
                c=M[j][i];M[j]=[x-c*y for x,y in zip(M[j],M[i])]
    return [r[n:] for r in M]
def edge(i,j):
    if not 0<=i<5 or not 5<=j<10:return False
    return (j-i)%5 in (2,3,4)
H=[[F(3*(i==j)-edge(i,j)-edge(j,i))+F(1,10) for j in range(10)]for i in range(10)]
a=invert(H)[0][0]-F(1,10)
R=F(28,9)-F(1,2)-F(1,900)-3*a
assert a==F(227,660) and R==F(434,275)
for parts in [(1,1,1,1),(1,1,2),(1,3),(2,2)]:
    rows=[]
    for j in (0,1,2):
        row=[]
        for p in product(range(2),repeat=4):
            v=R-(F(8,25)+F(4,15)*(2-j)); i=0
            for l in parts:
                v-=q([F(1,5)-b for b in p[i:i+l]]);i+=l
            if v>=0 and v.numerator%7==0:row.append(p)
        rows.append(row)
    ok=sum(all(sum(c)==1 for c in zip(*rs)) for rs in
           product(rows[0],rows[1],rows[1],rows[2],rows[2]))
    print(parts,[len(r) for r in rows],ok)
    assert ok==0
