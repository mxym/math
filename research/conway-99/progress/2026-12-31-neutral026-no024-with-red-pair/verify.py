"""All nonzero off-diagonal entries have magnitude three modulo seven."""
from itertools import combinations, product
from collections import Counter

def feasible(A):
    # Symmetric rank and nonzero discriminant by congruence.
    A=[list(r) for r in A]
    r=0;d=1
    while A:
        i=next((i for i,row in enumerate(A) if row[i]%7),None)
        if i is None:
            z=next(((i,j) for i,j in combinations(range(len(A)),2) if A[i][j]%7),None)
            if z is None:break
            i,j=z
            A[i]=[(u+v)%7 for u,v in zip(A[i],A[j])]
            for row in A:row[i]=(row[i]+row[j])%7
        r+=1
        if r>5:return False
        w=A.pop(i);a=w.pop(i)
        d=d*a%7
        b=pow(a,-1,7)
        for row in A:
            t=b*row.pop(i)%7
            if t:
                for j,x in enumerate(w):row[j]=(row[j]-t*x)%7
    return r<5 or d in (3,5,6)

def counts(t,e,n):
    # Consecutive disjoint blocks; singletons first, then pairs and triangles.
    typ=[1]*(n-3*t-2*e)+[2]*e+[3]*t
    col=[i for i,k in enumerate(typ) for _ in range(k)]
    assert n==len(col)
    L=[()];out=[]
    for i in range(n):
        new=[]
        nz=[j for j in range(i) if col[j]!=col[i]]
        for signs in product((3,-3),repeat=max(0,len(nz)-1)):
            u=[0]*i
            for j,a in zip(nz,(3,)+signs):u[j]=a
            for M in L:
                A=tuple(row+(v,)for row,v in zip(M,u))+(tuple(u)+(2,),)
                if feasible(A):new.append(A)
        L=new;out.append(len(new))
    return out
if __name__=='__main__':
    assert __debug__
    for t in range(3):
        for e in range((7-3*t)//2+1):
            if not t+e:continue
            z=counts(t,e,7)
            print(t,e,z,flush=True)
            assert not z[-1]
    z=counts(0,0,9)
    print('independent',z)
    assert not z[-1]
    for n in range(9):
        for t in range(min(1,n//3)+1):
            for e in range((n-3*t)//2+1):
                b=3*t+e
                if b and n>=7:continue
                assert 2*b<=n+3 and 2*n+b<=16 and b<=4
    print("PASS: eight overall, six with a red pair, both linear counts")
