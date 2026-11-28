"""Exact Smith perturbations and a concrete conductor deformation."""
from fractions import Fraction as F
from random import Random


def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]


def mul(A,B):
    return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]


def add(A,B):
    return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]


def scale(A,s): return [[x*s for x in row] for row in A]


def inv(A):
    n=len(A); C=[list(map(F,row+v)) for row,v in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if C[j][i])
        C[i],C[j]=C[j],C[i]
        c=C[i][i]; C[i]=[x/c for x in C[i]]
        for j in range(n):
            if i!=j:
                c=C[j][i]; C[j]=[x-c*y for x,y in zip(C[j],C[i])]
    return [row[n:] for row in C]


def val(x,p):
    z=F(x); n=z.numerator; d=z.denominator
    if not n: return 10**9
    s=0
    while n%p==0: n//=p; s+=1
    while d%p==0: d//=p; s-=1
    return s


def smith(A,p):
    A=[list(map(F,r)) for r in A]
    n=len(A); out=[]
    for k in range(n):
        s,i,j=min((val(A[i][j],p),i,j) for i in range(k,n) for j in range(k,n))
        if not A[i][j]: break
        A[k],A[i]=A[i],A[k]
        for row in A: row[k],row[j]=row[j],row[k]
        u=A[k][k]
        out.append(s)
        for i in range(k+1,n):
            c=A[i][k]/u
            assert val(c,p)>=0
            for j in range(k+1,n): A[i][j]-=c*A[k][j]
    assert out==sorted(out)
    return out


def reduce_mod(z,p,h):
    q=p**h; z=F(z)
    return z.numerator*pow(z.denominator,-1,q)%q


def random_unimodular(n,rng):
    A=eye(n)
    for _ in range(4*n):
        i,j=rng.sample(range(n),2)
        c=rng.randint(-3,3)
        A[i]=[x+c*y for x,y in zip(A[i],A[j])]
    return A


def perturbations():
    rng=Random(808505)
    trials=coordinates=sharp=0
    for _ in range(180):
        n=rng.randint(2,6); p=rng.choice((2,3,5)); c=rng.randint(0,5)
        r=rng.randint(1,n)
        w=sorted(rng.randint(c,c+8) for _ in range(r))
        V=[[p**w[i] if i==j and i<r else 0 for j in range(n)] for i in range(n)]
        V=mul(mul(random_unimodular(n,rng),V),random_unimodular(n,rng))
        assert smith(V,p)==w
        d=[rng.randint(0,c) for _ in range(n)]
        T=mul(mul(random_unimodular(n,rng),
                  [[p**d[i] if i==j else 0 for j in range(n)] for i in range(n)]),
              random_unimodular(n,rng))
        Z=mul(mul(inv(T),V),T)
        s=smith(Z,p)
        assert len(s)==r and all(abs(a-b)<=c for a,b in zip(w,s))
        h=max(s)+1; truncated=[[reduce_mod(x,p,h) for x in row] for row in Z]
        got=smith(truncated,p)
        assert [x for x in got if x<h]==s
        trials+=1; coordinates+=r
        sharp+=int(c>0 and any(abs(a-b)==c for a,b in zip(w,s)))
    assert sharp
    print(f"bounded similarity and exact truncated Smith: {trials} matrices, {coordinates} valuations, {sharp} sharp cases")


def powm(A,n):
    W=eye(len(A))
    for _ in range(n): W=mul(W,A)
    return W


def cubic():
    # varpi^3=2 via its companion; theta=varpi^2 and theta/3 is p-integral.
    Y=[[0,0,2],[1,0,0],[0,1,0]]; theta=mul(Y,Y)
    # T^i in A'=O[eta]: coefficient matrix supplies the actual conductor box.
    cols=[]
    for i in range(6):
        v=[row[0] for row in powm(theta,i)]
        cols.append(v+[F(i,3)*x for x in v])
    Ainc=[list(row) for row in zip(*cols)]
    assert smith(Ainc,2)==[0,0,1,2,2,3]
    assert all(val(x,2)>=0 for row in scale(inv(Ainc),8) for x in row)
    assert any(val(x,2)<0 for row in scale(inv(Ainc),4) for x in row)

    # Basis inclusion L0→L' for the concrete degree-three example.
    cols=[[4,0,0,0,0,0],[0,0,2,0,0,0],[0,2,0,0,0,0]]
    for j in range(3):
        v=[row[0] for row in powm(theta,j)]
        cols.append([F(j,3)*x for x in v]+v)
    T=[list(row) for row in zip(*cols)]
    assert all(val(x,2)>=0 for row in T+scale(inv(T),8) for x in row)
    E=eye(3); nil=[[0,0,0]+row for row in scale(E,4)]+[[0]*6 for _ in range(3)]
    tau=[x+z for x,z in zip(theta,scale(theta,F(1,3)))]+[[0,0,0]+x for x in theta]
    B=mul(mul(inv(T),tau),T); N=mul(mul(inv(T),nil),T)
    assert all(F(x).denominator==1 for row in B for x in row)
    assert add(powm(B,3),scale(eye(6),-4))==N
    assert smith(nil,2)==[2,2,2] and smith(N,2)==[0,1,2]
    print("nonmaximal cubic: exact conductor exponent 3; Smith profile (2,2,2) -> (0,1,2)")


if __name__=="__main__":
    perturbations()
    cubic()
