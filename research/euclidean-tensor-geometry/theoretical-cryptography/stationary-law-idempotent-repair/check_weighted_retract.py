from fractions import Fraction as F
from random import Random
from itertools import product

def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def diff(A,B): return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
def norm(A): return max(sum(map(abs,a)) for a in A)
def wa(A,pi): return sum(p*sum(map(abs,a)) for p,a in zip(pi,A))
def mix(r,A,B): return tuple(tuple((1-r)*x+r*y for x,y in zip(a,b)) for a,b in zip(A,B))
def eye(n): return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def solve(L,b):
    C=[list(row)+[y] for row,y in zip(L,b)]
    n=len(C)
    for j in range(n):
        i=next(i for i in range(j,n) if C[i][j])
        C[j],C[i]=C[i],C[j]
        z=C[j][j]
        C[j]=[x/z for x in C[j]]
        for i in range(n):
            if i==j: continue
            z=C[i][j]
            C[i]=[x-z*y for x,y in zip(C[i],C[j])]
    return tuple(row[-1] for row in C)
def stationary(T):
    n=len(T)
    L=[list(row) for row in zip(*diff(T,eye(n)))]
    L[-1]=[F(1)]*n
    return solve(L,[F(0)]*(n-1)+[F(1)])

def inverse(A):
    L=eye(len(A))
    return tuple(zip(*(solve(A,col) for col in zip(*L))))

rng=Random(51812)
def prob(n):
    raw=[rng.randrange(1,10) for _ in range(n)]
    return tuple(F(x,sum(raw)) for x in raw)
def dot(A,x): return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def mul(x,y): return tuple(a*b for a,b in zip(x,y))
def vs(x): return max(map(abs,x))
def vd(x,y): return tuple(a-b for a,b in zip(x,y))

panels=nonrev=variance=assoc=0
for k in range(2,6):
    for j in range(30):
        n=2*k+3
        e=F(1,2**(6+j%8))
        A=tuple(mix(e,(eye(k)[i%k],),(prob(k),))[0] if i<2*k else prob(k)
                for i in range(n))
        M=tuple(mix(e,(tuple(F(int(i==t or i==t+k),2) for i in range(n)),),(prob(n),))[0]
                for t in range(k))
        T=mm(M,A)
        pi=mm((stationary(T),),M)[0]
        Q=mm(A,M)
        assert mm((pi,),Q)[0]==pi and all(x>0 for x in pi)
        P=mix(e if j%2 else F(0),Q,(pi,)*n)
        u=norm(diff(P,Q))
        v=norm(diff(T,eye(k)))
        delta=norm(diff(mm(P,P),P))
        assert mm((pi,),P)[0]==pi and v<1
        nonrev+=any(pi[i]*P[i][l]!=pi[l]*P[l][i] for i,l in product(range(n),repeat=2))
        g=tuple(max(range(k),key=lambda l:A[i][l]) for i in range(n))
        B=tuple(eye(k)[t] for t in g)
        G=[tuple(i for i,t0 in enumerate(g) if t==t0) for t in range(k)]
        mass=lambda x:sum(pi[i] for i in x)
        N=tuple(tuple(M[t][i]/sum(M[t][l] for l in G[t]) if i in G[t] else F(0) for i in range(n))
                for t in range(k))
        assert mm(N,B)==eye(k)
        Pi=tuple(tuple(pi[i]/mass(G[g[t]]) if g[t]==g[i] else F(0) for i in range(n))
                 for t in range(n))
        assert mm(Pi,Pi)==Pi and mm((pi,),Pi)[0]==pi
        assert wa(diff(A,B),pi)<=u+v
        BN=mm(B,N)
        assert wa(diff(BN,Pi),pi)==norm(diff(mm((pi,),BN),(pi,)))
        assert wa(diff(P,Pi),pi)<=4*u+6*v
        panels+=1
        E=mm(mm(A,inverse(T)),M)
        assert mm(E,E)==E and mm(P,E)==mm(E,P)==P
        a=norm(diff(E,P))
        assert a<=6*delta
        XYZ=[]
        for h in range(5):
            x=dot(A,tuple(F(rng.randrange(-8,9),8) for _ in range(k)))
            assert dot(E,x)==x
            V=vd(dot(P,mul(x,x)),mul(dot(P,x),dot(P,x)))
            assert all(a>=0 for a in V) and vs(dot(P,V))<=delta+2*a
            assert vs(dot(E,mul(x,x)))>=(1-3*a)*vs(x)**2
            variance+=1
            XYZ.append(x)
        for x,y,z in (XYZ[:3],XYZ[2:]):
            st=lambda x,y:dot(E,mul(x,y))
            assert vs(vd(st(st(x,y),z),st(x,st(y,z))))<=2*(delta+4*a+2*a+(1+a)*a)
            assoc+=1
assert nonrev>0
print('Stationary retract panels / nonreversible cases / covariance checks / associators:',panels,nonrev,variance,assoc)
