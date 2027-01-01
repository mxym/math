"""Exact necessary tests for the 52 by 52 endpoint intersection table.
With no input, run the arithmetic checks and regression cases.
With one JSON matrix path, read endpoints as consecutive pairs.
A pass is NOT an existence result.
"""
from fractions import Fraction
from itertools import product
import sys,json
if not __debug__:raise RuntimeError("run without -O")

def pivot_indices(G,p):
    # Schur steps of order one or two on a symmetric matrix over F_p.
    a=[[v%p for v in r]for r in G];ids=list(range(len(a)));I=[];d=1
    while ids:
        i=next((k for k in ids if a[k][k]),None)
        if i is not None:
            ids.remove(i);I.append(i);d=d*a[i][i]%p
            u=pow(a[i][i],-1,p)
            for x in ids:
                f=a[x][i]*u
                for y in ids:a[x][y]=(a[x][y]-f*a[i][y])%p
        else:
            ij=next(((x,y) for x in ids for y in ids if a[x][y]),None)
            if ij is None:break
            i,j=ij;ids.remove(i);ids.remove(j);I.extend((i,j))
            d=-d*a[i][j]**2%p;u=pow(a[i][j],-1,p)
            for x in ids:
                for y in ids:a[x][y]=(a[x][y]-u*(a[x][i]*a[j][y]+a[x][j]*a[i][y]))%p
    return I,d

def second(G,p):
    I,d=pivot_indices(G,p)
    J=[i for i in range(len(G)) if i not in I];r=len(I);q=p*p
    # Eliminate the first principal block modulo p^2 by ordinary row operations.
    a=[[G[i][j]%q for j in I+J]for i in I+J]
    for j in range(r):
        t=next(i for i in range(j,r)if a[i][j]%p)
        a[t],a[j]=a[j],a[t]
        v=pow(a[j][j],-1,q);a[j]=[z*v%q for z in a[j]]
        for i in range(j+1,len(G)):
            v=a[i][j];a[i]=[(z-v*w)%q for z,w in zip(a[i],a[j])]
    b=[u[r:] for u in a[r:]]
    assert all(x%p==0 for u in b for x in u) and all(list(u)==v for u,v in zip(zip(*b),b))
    K,e=pivot_indices([[v//p for v in u]for u in b],p)
    return r,len(K),d*e%p

def centered(B):
    return [[B[i][j]-B[i][0]-B[0][j]+B[0][0] for j in range(1,len(B))]for i in range(1,len(B))]

def rational_test(G,cap,squareclass):
    # Positive semidefinite elimination; d is an actual principal determinant.
    a=[[Fraction(x) for x in row] for row in G]
    keep=list(range(len(G)))
    d=Fraction(1);r=0
    while keep:
        if any(a[i][i]<0 or (a[i][i]==0 and any(a[i][j] for j in keep)) for i in keep):
            return False
        k=next((i for i in keep if a[i][i]),None)
        if k is None:break
        r+=1
        if r>cap:return False
        keep.remove(k);d*=a[k][k]
        for i in keep:
            f=a[i][k]/a[k][k]
            for j in keep:a[i][j]-=f*a[k][j]
    if r<cap:return True
    from math import isqrt
    return d.denominator==1 and squareclass*isqrt(int(d)//squareclass)**2==d

def analyze(B):
    if not (isinstance(B,list) and len(B)==52 and all(isinstance(t,list)and len(t)==52 for t in B)
      and all(type(B[i][j]) is int and 0<=B[i][j]<=22 and B[i][j]==B[j][i]
          for i,j in product(range(52),repeat=2))):raise ValueError("symmetric 52 by 52 integer table required")
    fail=[]
    if any(B[i][i]!=22 or B[i][i^1]!=15 or sum(B[i])!=304 for i in range(52)):
        fail.append("size, mate or row sum")
    A=centered(B)
    if not rational_test(A,36,13) or not rational_test(B,37,19):fail.append('rational rank, sign or square class')
    r,s,d=second(A,7)
    if r>6 or r+s>36 or (r+s==36 and (r%2 or pow(d,3,7)!=6)):
        fail.append("seven-adic ranks or discriminant")
    for mat,p,cap in [(A,13,35),(B,19,36)]:
        I,d=pivot_indices(mat,p)
        if len(I)>cap or (len(I)==cap and pow(d,(p-1)//2,p)!=p-1):
            fail.append("rank or discriminant modulo "+str(p))
    return fail

def det(M):
    a=[[Fraction(v) for v in row] for row in M];d=1
    for j in range(len(a)):
        t=next((i for i in range(j,len(a)) if a[i][j]),None)
        if t is None:return 0
        if t!=j:a[t],a[j]=a[j],a[t];d=-d
        d*=a[j][j]
        for i in range(j+1,len(a)):
            h=a[i][j]/a[j][j];a[i]=[x-h*y for x,y in zip(a[i],a[j])]
    return d
def checks():
    H=[[27*(i==j)+1-9*(i==(j^1))for j in range(8)] for i in range(8)]
    assert det(H)==36**4*18**3*26==13*(36**2*18*6)**2
    assert int(det([r[:7]for r in H[:7]]))%13==36**4*18**3*pow(8,-1,13)%13
    assert all(sum(row)==26 for row in H)
    assert 13*8==104 and 2*(2*28-4)+104==208
    assert Fraction(4*91+4*104+208,169)==Fraction(76,13)
    assert 52*76==304*13 and 13*Fraction(76,13)==4*19
    assert 37+5*9+5*16+14*9+16==304
    def char(x,p):return pow(x%p,(p-1)//2,p)
    assert char(13,7)==6 and char(13,19)==18
    assert char(-int(det([r[:7]for r in H[:7]]))*pow(63,-7,13),13)==12
    assert len(pivot_indices(H,13)[0])==7
    # On small symmetric matrices, test the p^2 step against rational determinants.
    assert rational_test([[13,0],[0,4]],2,13) and not rational_test([[13,1],[1,4]],2,13)
    assert not rational_test([[0,1],[1,0]],2,1)
    for a,b,c in product((0,1,2,7,14,49),repeat=3):
        M=[[a,b],[b,c]]
        D=a*c-b*b
        for p in (7,13,19):
            r,s,d=second(M,p)
            if r+s==2:assert D%p**(2-r)==0 and D//p**(2-r)%p==d
            else:assert D%p**(3-r)==0
    print('PASS: punctured determinant classes 13 and 19, row sum 304, quotient signs and second-layer checks')
if __name__=='__main__':
    if len(sys.argv)==1:checks()
    else:
        with open(sys.argv[1])as f:bad=analyze(json.load(f))
        if bad:raise SystemExit('REJECT: '+', '.join(bad))
        print('Passed necessary arithmetic tests only.')

