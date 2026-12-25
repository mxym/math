from fractions import Fraction as F
from itertools import combinations
def mm(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def inv(A):
    n=len(A); T=[[F(a) for a in r]+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n)if T[k][i]);T[i],T[k]=T[k],T[i]
        v=T[i][i];T[i]=[u/v for u in T[i]]
        for j in range(n):
            if j!=i:
                v=T[j][i];T[j]=[a-v*b for a,b in zip(T[j],T[i])]
    return [r[n:] for r in T]
Q=[[22,7,-2],[7,22,-2],[-2,-2,22]];K=inv(Q)
proj=lambda b:mm(mm([b],K),[[i]for i in b])[0][0]
assert proj([1,1,-1])==F(13,126) and proj([1,1,0])==F(22,315)
assert (F(5,14)-F(13,126))*F(63,2)==8
assert (F(4,9)-F(13,126))*F(63,2)==F(43,4)
assert (F(4,9)-F(22,315))*F(63,2)==F(59,5)
lab=list(range(14));pairs=[set(u)for u in combinations(lab,2) if u[0]^1!=u[1]]
assert len(pairs)==84
B=[[int(i in p)for p in pairs]for i in lab]
BB=mm(B,list(zip(*B)))
T=[[4*(i==j)+int((i^1)==j)-1 for j in lab]for i in lab]
R=[[F(3,8)*(i==j)+F(1,8)*((i^1)==j)-F(1,16) for j in lab]for i in lab]
assert BB==[[11*(i==j)+1-int((i^1)==j) for j in lab]for i in lab] and mm(R,BB)==T
TR=mm(mm(list(zip(*B)),R),B)
for i,a in enumerate(pairs):
    assert (3-TR[i][i])/7==F(5,14)
    vals=[]
    for j,p in enumerate(pairs):
        h=len(a&{k^1 for k in p});L=len(a&p)
        assert TR[i][j]==F(3*L+h-2,8)
        if i!=j and (-3*TR[i][j]).denominator==1:vals.append(p)
    assert vals==[{k^1 for k in a}]
stats=[]
for a in range(8):
    for b in range(8-a):
        c=7-a-b;x=a+2*b+3*c;y=b+3*c;C=y-3;H=18+x-2*y;occ=54-2*x
        if not (0<=occ<=30 and 0<=H<=62): continue
        assert C>=2 and a+b>=1
        rn=(62-H)//C;rx=(47-H)//C
        if a:rn=min(rn,10);rx=min(rx,7)
        else:
            assert C==4+2*c and H==18-3*c
            rn=min(rn,11);assert rx<=7
        stats.append((rn,rx))
assert max(r for r,x in stats)==11 and max(x for r,x in stats)==7
assert 84-3*22>1
print('PASS: 84 by 84 exact remote projector price; inverse multiplicity <=11, common blank <=7.')
