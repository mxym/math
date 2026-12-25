"""All-rank extreme coclique/Fano arithmetic. Pure Python, no graph samples."""
from fractions import Fraction as F
from itertools import combinations

for k in range(1,23):
    exterior=77-k
    su=10*k; pairs=k*(k-7)
    assert 2*pairs-2*su+2*exterior==2*(k-7)*(k-11)
assert all((k-7)*(k-11)<0 for k in (8,9,10))
# k=11 profile, totals in the two outside classes
n1,n2=22,44
assert n1+n2==66 and n1+2*n2==110 and n2==11*(11-7)
for h,counts in ((1,(1,8)),(2,(4,4))):
    nx,ny=counts
    assert nx+ny==10-h and nx+2*ny==22-5*h
assert 6+8==14 and 6+2*8==22
assert 4+31==35 and 4+2*31==66
assert max(32-(8+a-2*e) for a in range(4,9) for e in range(3))==24<2*(44-31)
print("PASS global Hoffman gap; k11 profile X22/Y44; at most 24 vs at least 26")

def solve(mat,vec):
    n=len(mat); m=[list(map(F,row))+[F(b)] for row,b in zip(mat,vec)]
    for i in range(n):
        p=next(j for j in range(i,n) if m[j][i]); m[i],m[p]=m[p],m[i]
        piv=m[i][i]; m[i]=[q/piv for q in m[i]]
        for j in range(n):
            if i!=j: m[j]=[x-m[j][i]*y for x,y in zip(m[j],m[i])]
    return [row[-1] for row in m]

rows=[]
for a in [10,9,8]:
    caps=[]
    for ell in range(8):
        u=[98,-112,84]
        M=[[406,-392,168],[-392,1960-126*ell,168],[168,168,234]]
        p=sum(x*y for x,y in zip(u,solve(M,u)))/9
        assert p==F(14*(6492-665*ell),9*(1932-265*ell))
        den=p+F(44,9)-a; assert den>0
        caps.append((22-a)//den)
    rows.append(caps)
assert rows[0]==[103,36,19,11,6,3,1,0]
assert rows[2]==[6,6,5,4,3,2,1,0]
print('PASS all actual +2 444 and 222 caps, l=0..7:', rows)

# Complement of lines of PG(2,2). Both orientations and every square/triple.
G=[[int((j-i)%7 not in [0,1,3]) for j in range(7)] for i in range(7)]
for M in (G,list(zip(*G))):
    for pair in combinations(range(7),2):
        caps={j for j in range(7) if all(M[i][j] for i in pair)}
        blindT={j for j in range(7) if not any(M[i][j] for i in pair)}
        blindS={i for i in range(7) if not any(M[i][j] for j in caps)}
        assert len(caps)==2 and len(blindS)==len(blindT)==1
        s,=blindS; t,=blindT; assert not M[s][t]
    for tri in combinations(range(7),3):
        X=set(tri); Y=set()
        while True:
            Y2=Y|{j for j in range(7) if sum(M[i][j] for i in X)>=2}
            X2=X|{i for i in range(7) if sum(M[i][j] for j in Y2)>=2}
            if (X,Y)==(X2,Y2): break
            X,Y=X2,Y2
        assert len(X)==len(Y)==7
for bad in (1,2):
    assert 28-2*(4-bad)+23-28<21
assert 7*(3*4+8)==140
def w2(s): return s*14+s*(s-1)*4+140-2*s*28
assert w2(5)==10 and w2(4)==20
assert 14+3*4-28==-2
assert w2(4)+14-2*2==30 and 30+42-56==16
assert 20%7 and -2+4==2
print("PASS all 70 triple closures and 42 oriented square far pairs; 5 excluded, 4 needs 4 distinct 016, 7 distinct 020")
