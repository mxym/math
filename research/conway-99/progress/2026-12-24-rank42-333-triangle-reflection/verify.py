"""Triangle-reflection arithmetic; synthetic minors test the dimension identity, not existence."""
from fractions import Fraction as F
from itertools import product

def rank(H):
    A=[list(map(F,r)) for r in H];i=0
    for j in range(len(A[0])):
        p=next((p for p in range(i,len(A)) if A[p][j]),None)
        if p is None: continue
        A[i],A[p]=A[p],A[i];v=A[i][j]
        for k in range(i+1,len(A)):
            if A[k][j]:
                b=A[k][j]/v
                A[k]=[y-b*x for y,x in zip(A[k],A[i])]
        i+=1
        if i==len(A):break
    return i

def minor(parts):
    A=[[0]*39 for _ in range(39)]
    def connect(i,j):
        assert i!=j and not A[i][j]
        A[i][j]=A[j][i]=1
    def n(i,v):return 3+12*i+v
    for i in range(3):
        connect(i,(i+1)%3)
        for k in range(12):connect(i,n(i,k))
        for k in range(0,12,2):connect(n(i,k),n(i,k+1))
    offset=0
    for p in parts:
        for k in range(p):
            v=offset+k
            connect(n(0,v),n(1,v));connect(n(1,v),n(2,v))
            connect(n(2,v),n(0,offset+(k+2)%p))
        offset+=p
    assert offset==12
    return [[27*(i==j)-9*A[i][j]+1 for j in range(39)]for i in range(39)]

C=((1,2),(1,5),(2,1),(2,6))
allC=set(C)|{tuple(-x%7 for x in a)for a in C}
assert allC=={a for a in product(range(7),repeat=2) if sum(x*x for x in a)%7==5}
J3={3,10,16,17,18,19,20}
J={j for j in J3 if 36-j in J3}
assert J==set(range(16,21))
B=[[next(j-18 for j in J if (j-4-3*sum(x*y for x,y in zip(a,b)))%7==0)for b in C]for a in C]
assert B==[[1,-2,-2,0],[-2,1,0,-2],[-2,0,1,2],[0,-2,2,1]]
def parts(k,lo=1):
    if k==0:yield ();return
    for a in range(lo,k+1):
        for r in parts(k-a,a):yield (2*a,)+r
for p in parts(6):
    r=rank(minor(p))
    assert r==37-len(p)
    print('fiber components',p,'rank',r,'remote dimension',44-r)
for b in range(13):
    a3=b;a2=36-3*b;a1=144+3*b;a0=32-b
    assert a0+a1+a2+a3==212 and a1+2*a2+3*a3==216 and a2+3*a3==36
assert 231*32//2==3696 and F(3696+10*412,4*412)<F(4743,1000) and F(3696+10*524,4*524)<F(4264,1000)
print('PASS')
