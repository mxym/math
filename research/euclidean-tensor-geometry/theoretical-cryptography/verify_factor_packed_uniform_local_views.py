#!/usr/bin/env python3
"""Independent finite tests for packed addresses and overlapping rotations."""
from itertools import combinations, product
from random import Random
from verify_factor_coherent_uniform_local_views import (
    Code, dot, reroute, walks, xor_many,
)
from verify_factor_stabilizer_seeded_uniform_local_views import change_basis
from verify_factor_recycled_uniform_hadamard_resource import fixed_trace_basis, ExcludeCenter

if not __debug__:
    raise RuntimeError("run without -O")


def conv(F,A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            C[i+j]^=F.M[a][b]
    return C


def peval(F,P,t):
    y=0
    for p in P[::-1]:
        y=F.M[y][t]^p
    return y


class Punctured(Code):
    def center(self,s,t):
        P=self.decode(s|t,self.k-1)
        if P is None or any(peval(self.F,P,h) for h in self.T):
            return None
        v=self.eval(P)
        if not v&t:
            return None
        c=v^t
        return c if (s^c).bit_count()<self.k else None


def change_puncture(A,T,U,h,k):
    F=A.F
    A.T=T
    A.ret=[z for z in range(F.q) if z not in T]
    A.n=A.a*len(A.ret)
    A.pows=[]
    A.poly_T=[1]
    for t in T:
        A.poly_T=conv(F,A.poly_T,[t,1])
    for t in A.ret:
        y=1; p=[]
        for _ in range(F.q+1):
            p.append(y); y=F.M[y][t]
        A.pows.append(p)
    change_basis(A,U,U,h,k)
    A.G=[A.eval([0]*i+[F.M[u][p] for p in A.poly_T])
         for i in range(h-len(T)) for u in U]
    reps={}
    for t in T:
        pol=[1]
        for v in T:
            if v!=t:
                pol=conv(F,pol,[v,1])
        c=F.inv[peval(F,pol,t)]
        for j,b in enumerate(U):
            reps[t,j]=A.eval([F.M[F.M[b][c]][x] for x in pol])
    A.rep=reps
    return A


def basic():
    X,Z=Punctured(37),Punctured(37)
    T=list(range(4))  # a genuine additive subset, not a subfield of F32
    F=X.F
    U=fixed_trace_basis(F,8)
    assert F.tr[F.M[F.M[U[0]][U[0]]][U[0]]]==1
    q=X.q
    b=(q-2)//3
    d=b+2-len(T)
    k=(d-1)//2
    X=change_puncture(X,T,U,b+1,k)
    Z=change_puncture(Z,T,U,q-b-1,k)
    assert X.rep==Z.rep
    R=X.rep
    assert all(dot(x,z)==0 for x in X.G for z in Z.G+list(R.values()))
    assert all(dot(x,z)==0 for z in Z.G for x in X.G+list(R.values()))
    assert len(X.G)+len(R)+len(Z.G)==X.n
    assert all(dot(v,w)==(i==j) for i,v in R.items() for j,w in R.items())
    for p in range(3*b+1):
        P=[0]*p+[1]
        assert xor_many(peval(F,P,t) for t in X.ret)==xor_many(peval(F,P,t) for t in T)
    conjugates=0
    for tau,(t,j) in product(T,R):
        y=R[t,j]
        want=R[t^tau,j]
        actual=0
        for i,u in enumerate(X.ret):
            at=X.ret.index(u^tau)
            actual|=((y>>(at*X.a))&(q-1))<<(i*X.a)
        assert actual==want
        conjugates+=1
    print("dual/rep equations, %d power sums, %d translated labels" %(3*b+1,conjugates))
    # Overlapping physical representatives are actually present.
    pair=next((i,j) for i,j in combinations(R,2) if R[i]&R[j])
    return X,Z,pair


def routes(X,Z,pair):
    cnt=det=dec=0
    rng=Random(938813)
    for key in pair:
        r=X.rep[key]
        t=r&-r
        for A in (Z,X,ExcludeCenter(Z,r)):
            B=A.code if hasattr(A,"code") else A
            c=next(v for v in B.G if v&t)^t
            path,di=reroute(A,t,walks(0,c)+walks(c,r^t)[1:])
            assert path[-1]==r^t and path[0]==0 and di>0
            assert all(A.center(s,t) is None for s in path)
            assert all((x^y).bit_count()==1 for x,y in zip(path,path[1:]))
            cnt+=len(path); det+=di
        for A in (X,Z):
            for _ in range(4):
                P=[rng.randrange(X.q) for _ in range(A.h)]
                v=A.eval(P)
                for i in rng.sample(range(A.n),A.k-1):
                    v^=1<<i
                assert A.decode(v,A.k-1)==P
                dec+=1
    print("6 packed safe paths, %d checkpoints, %d detours, %d threshold decodes" %(cnt,det,dec))


def gates(T):
    m=len(T)
    def translate(x,t):
        return tuple(x[T.index(u^t)] for u in T)
    X=list(product(range(2),repeat=m))
    tested=0
    for x,y,i,j in product(X,X,range(m),range(m)):
        xx=translate(x,T[i]); yy=translate(y,T[j])
        mask=(1,)+(0,)*(m-1)
        assert sum(a*b*c for a,b,c in zip(xx,yy,mask))==x[i]*y[j]
        tested+=1
    # Phase ancilla eigenvector (1,-i): applying XZ gives (i,1)=i(1,-i).
    def gi_add(a,b):
        return (a[0]+b[0],a[1]+b[1])
    def gi_mul(a,b):
        return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    I=(0,1); negI=(0,-1)
    one=(1,0); zero=(0,0); minus=(-1,0)
    assert [I,one]==[gi_mul(I,x) for x in [one,negI]]
    S=[[one,zero],[zero,I]]
    H=[[one,one],[one,minus]]
    def mm(A,B):
        return [[gi_add(*(gi_mul(A[i][k],B[k][j]) for k in range(2)))
                 for j in range(2)] for i in range(2)]
    assert mm(mm(mm(mm(S,H),S),H),S)==[[gi_mul((1,1),x) for x in row] for row in H]
    assert mm(H,H)==[[(2,0),zero],[zero,(2,0)]]
    scratch=0
    for x in X:
        for i,j,k in combinations(range(m),3):
            aux=[0,0,0]
            for h,u in enumerate((i,j,k)):
                aux[h]^=x[u]
            ph=aux[0]*aux[1]*aux[2]
            for h,u in enumerate((i,j,k)):
                aux[h]^=x[u]
            assert aux==[0,0,0] and ph==x[i]*x[j]*x[k]
            scratch+=1
    print("addressed CZ=%d, scratch restoration=%d, Gaussian H/S identities PASS" %(tested,scratch))


if __name__=="__main__":
    X,Z,pair=basic()
    routes(X,Z,pair)
    gates(X.T)
    print("PASS")
