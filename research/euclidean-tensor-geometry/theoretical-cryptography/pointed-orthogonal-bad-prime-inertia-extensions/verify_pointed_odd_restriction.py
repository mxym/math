from itertools import product, permutations
from functools import lru_cache
from collections import Counter

def ident(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def trans(A):return tuple(zip(*A))
def parity(a):return sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))&1

class R:
    def __init__(self,mixed):self.mixed=mixed
    def a(self,x,y):return (x+y)&3 if self.mixed else x^y
    def m(self,x,y):
        return x*y&3 if self.mixed else ((x&1)&(y&1))^((x&2) if y&1 else 0)^((y&2) if x&1 else 0)
    def n(self,x):return (-x)&3 if self.mixed else x
    def s(self,L):
        t=0
        for x in L:t=self.a(t,x)
        return t
    def dot(self,v,w):return self.s(self.m(x,y) for x,y in zip(v,w))
    def mm(self,A,B):
        C=trans(B)
        return tuple(tuple(self.dot(a,b) for b in C) for a in A)
    def mulv(self,A,x):return tuple(self.dot(a,x) for a in A)
    def det(self,A):
        def term(p):
            a=1
            for i,x in enumerate(p):a=self.m(a,A[i][x])
            return self.n(a) if parity(p) else a
        return self.s(term(p) for p in permutations(range(len(A))))

V=tuple(product(range(2),repeat=4))
Q=lambda v: v[0]*v[1]^v[2]*v[3]
B=lambda v,w: v[0]*w[1]^v[1]*w[0]^v[2]*w[3]^v[3]*w[2]
J=tuple(tuple(int(j==i^1) for j in range(4)) for i in range(4))
U0=(0,0,1,1)
E=(0,0,1,0)
L=((1,0,0,0),(0,1,0,0),(0,0,1,1))
def rb(A):return tuple(tuple(a&1 for a in r) for r in A)
def rank(A):
    v={}
    for r in A:
        z=sum(x<<i for i,x in enumerate(r))
        while z:
            b=z.bit_length()
            if b in v:z^=v[b]
            else:v[b]=z;break
    return len(v)
def minusI(A):return tuple(tuple(int(i==j)^a for j,a in enumerate(row)) for i,row in enumerate(A))
T=[]
for e,f in product(V,repeat=2):
    if Q(e) or Q(f) or B(e,f)!=1:continue
    W=[v for v in V if not (Q(v) or B(v,e) or B(v,f))]
    for g,h in product(W,repeat=2):
        if B(g,h)==1:T.append(trans((e,f,g,h)))
assert len(T)==len(set(T))==72
res=tuple(A for A in T if tuple(sum(x*y for x,y in zip(r,U0))&1 for r in A)==U0)
assert len(res)==12
res=tuple(A for A in res if rank(minusI(A))%2==0)
assert len(res)==6
IJ=ident(4)
I3=ident(3)

def check(mixed):
    r=R(mixed)
    us=(0,0,1,r.n(1))
    def q2(v):return r.a(r.m(v[0],v[1]),r.m(v[2],v[3]))
    def q3(v):return r.a(r.m(v[0],v[1]),r.m(v[2],v[2]))
    def b2(v,w):return r.dot(v,r.mulv(J,w))
    def b3(v,w):return r.s((r.m(v[0],w[1]),r.m(v[1],w[0]),r.m(r.a(1,1),r.m(v[2],w[2]))))
    def tensor(v,w):
        return tuple(tuple(r.a(r.m(a,d),r.m(b,c)) for c,d in zip(v,w)) for a,b in zip(v,w))
    def add(A,B):return tuple(tuple(r.a(a,b) for a,b in zip(x,y)) for x,y in zip(A,B))
    def lift(A):
        F=trans(A)
        C=tuple(tuple((q2(F[i])>>1) if j==i else
                      (r.a(b2(F[i],F[j]),r.n(J[i][j]))>>1) if j>i else 0
                     for j in range(4)) for i in range(4))
        CJ=r.mm(J,C)
        Z=tuple(tuple(2*(x&1) for x in row) for row in CJ)
        M=r.mm(A,add(IJ,Z))
        w=r.mulv(M,us)
        delta=tuple(r.a(y,r.n(x)) for x,y in zip(w,us))
        M=r.mm(add(IJ,r.mm(tensor(delta,E),J)),M)
        assert rb(M)==A and r.mulv(M,us)==us
        assert r.mm(r.mm(trans(M),J),M)==J and all(q2(v)==0 for v in trans(M))
        return M

    K=[IJ]
    for i,j in ((0,1),(0,2),(1,2)):
        X=r.mm(tensor(tuple(2*a for a in L[i]),L[j]),J)
        K+= [add(a,X) for a in K]
    assert len(set(K))==8
    def restrict(M):
        W=tuple(r.mulv(M,v) for v in L)
        assert all(v[2]==v[3] for v in W)
        return trans(tuple(v[:3] for v in W))
    presented={restrict(r.mm(k,lift(A))) for k,A in product(K,res)}
    allv=tuple(product(range(4),repeat=3))
    sv=[v for v in allv if q3(v)==0];av=[v for v in allv if q3(v)==1]
    direct=set()
    for e,f in product(sv,repeat=2):
        if b3(e,f)!=1:continue
        for z in av:
            if b3(e,z) or b3(f,z):continue
            A=trans((e,f,z))
            if r.det(A)==1:direct.add(A)
    assert presented==direct and len(direct)==48
    G=tuple(sorted(direct)); idx={a:i for i,a in enumerate(G)}; i0=idx[I3]
    @lru_cache(None)
    def p(a,b):return idx[r.mm(G[a],G[b])]
    inv=tuple(next(b for b in range(len(G)) if p(a,b)==i0) for a in range(len(G)))
    Kx=tuple(idx[restrict(a)] for a in K)
    assert len(set(Kx))==8 and all(rb(G[a])==I3 for a in Kx)
    kii={a:i for i,a in enumerate(Kx)}
    total=0
    for k in range(1,8):
        def chi(a):return (k&kii[a]).bit_count()&1
        H=[g for g in range(len(G)) if all(chi(a)==chi(p(p(g,a),inv[g])) for a in Kx)]
        C={p(p(p(a,b),inv[a]),inv[b]) for a,b in product(H,repeat=2)}
        D={i0}; A=[i0]
        for x in A:
            for c in C:
                y=p(x,c)
                if y not in D:D.add(y);A.append(y)
        assert all(chi(x)==0 for x in D if x in kii)
        total+=len(H)
    print("mixed" if mixed else "split", "O4 residual / point / connected / SO3 / kernel / inertia-size sum:",
          len(T),12,len(res),len(direct),len(Kx),total)
check(False)
check(True)
