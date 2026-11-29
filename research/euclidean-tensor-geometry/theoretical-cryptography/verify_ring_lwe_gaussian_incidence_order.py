#!/usr/bin/env python3
"""Small exact algebra checks, not a sampler for conditioning or a security test."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


class Ring:
    def __init__(self, name, size, q, d, mul, add, coords, locals_):
        self.name, self.size, self.q, self.d = name, size, q, d
        self.mul, self.add, self.coords = mul, add, coords
        self.locals = locals_

    def dot(self, x, y):
        out = 0
        for a, b in zip(x, y):
            out = self.add(out, self.mul(a, b))
        return out

    def card_image(self, T, n, k):
        return len({
            tuple(self.dot(T[i*k:(i+1)*k], v) for i in range(n))
            for v in product(range(self.size), repeat=k)
        })


def zmod(q, locals_):
    return Ring(f'Z/{q}', q, q, 1, lambda a,b:a*b%q, lambda a,b:(a+b)%q,
                lambda v:(v,), locals_)


def dual_binary():
    return Ring('F2[u]/u^2', 4, 2, 2,
                lambda a,b: ((a&1)*(b&1)) | ((((a>>1)*(b&1)) ^ ((a&1)*(b>>1)))<<1),
                lambda a,b:a^b, lambda v:(v&1,v>>1), (2,))


def conv_weights(q, asymmetric):
    # Convolving an integer table with its reversal gives nonnegative Fourier
    # coefficients on the scalar additive group. All entries remain positive.
    a = [((i+2)**(2 if asymmetric else 1)+3) for i in range(q)]
    w = [sum(a[i]*a[(i-j)%q] for i in range(q)) for j in range(q)]
    assert sum(w) == sum(a)**2
    assert w[0] == max(w)
    return w


def incidence(ring, n, M, k, flag):
    elts = range(ring.size)
    width_modes = [conv_weights(ring.q,j%2==0) for j in range(M*k*ring.d)]
    den = prod(map(sum, width_modes))
    matrix_a = list(product(elts, repeat=n*M))
    matrix_x = list(product(elts, repeat=M*k))
    assert len(matrix_a)*len(matrix_x) <= 300000

    def weights(X):
        digits = tuple(z for v in X for z in ring.coords(v))
        shift = tuple((2*j+1+flag*(j//2))%ring.q for j in range(len(digits)))
        centered = prod(w[z] for w,z in zip(width_modes,digits))
        shifted = prod(w[(z-s)%ring.q] for w,z,s in zip(width_modes,digits,shift))
        return centered,shifted

    def hit(A, X):
        return all(ring.dot(A[a*M:(a+1)*M], X[b::k]) == 0
                   for a in range(n) for b in range(k))

    WX = list(map(weights,matrix_x))
    NW = len(matrix_a)
    B = ring.size**(n*k)
    assert sum(u for u,_ in WX) == sum(v for _,v in WX) == den
    fibers = [tuple(j for j,X in enumerate(matrix_x) if hit(A,X)) for A in matrix_a]
    a0 = [sum(WX[j][0] for j in J) for J in fibers]
    a1 = [sum(WX[j][1] for j in J) for J in fibers]
    deg = [0]*len(matrix_x)
    for J in fibers:
        for j in J:
            deg[j] += 1
    for h0,h1 in zip(a0,a1):
        assert abs(B*h1-den) <= B*h0-den
    for i,X in enumerate(matrix_x):
        c = sum(all(ring.dot(X[j*k:(j+1)*k], v)==0 for j in range(M))
                for v in product(elts,repeat=k))
        assert B*deg[i] == NW*c**n and c>=1
    ex = F(sum(B*h-den for h in a0),den*NW)
    assert ex == F(sum((B*c-NW)*u for c,(u,_) in zip(deg,WX)), NW*den)
    L1 = sum(abs(F(WX[j][1],NW*a1[i])-F(WX[j][1],den*deg[j]))
             for i,J in enumerate(fibers) for j in J)
    assert L1 <= 2*ex
    target = tuple(1 if j%2==0 else ring.size-1 for j in range(n*k))
    def hit_nonzero(A, X):
        return tuple(ring.dot(A[a*M:(a+1)*M],X[b::k])
                     for a in range(n) for b in range(k)) == target
    edges = [tuple(j for j,X in enumerate(matrix_x) if hit_nonzero(A,X)) for A in matrix_a]
    vmass = [sum(WX[j][1] for j in J) for J in edges]
    vd = [0]*len(matrix_x)
    for J in edges:
        for j in J:
            vd[j] += 1
    assert all(abs(B*v-den)<=B*h-den for v,h in zip(vmass,a0))
    assert all(abs(NW-B*v)<=B*h-NW for v,h in zip(vd,deg))
    l1v = sum(abs(F(WX[j][1],NW*vmass[i])-F(WX[j][1],den*vd[j]))
              for i,J in enumerate(edges) for j in J)
    l1v += F(sum(not v for v in vmass),NW)+F(sum(y for v,(_,y) in zip(vd,WX) if not v),den)
    assert l1v<=2*ex
    return len(matrix_a), len(matrix_x), sum(map(len,fibers)),sum(map(len,edges))


def local_counts(ring,n,k):
    Q, = ring.locals
    D = Counter(ring.card_image(T,n,k) for T in product(range(ring.size),repeat=n*k))
    assert D[1]==1
    for s,c in D.items():
        t,v=0,s
        while v>1:
            assert v%Q==0
            t,v=t+1,v//Q
        if t:
            assert c<=2**(t-1)*Q**((n+k)*t)
    return sum(D.values())


def uniform_case(p,n,M,k):
    ring=zmod(p,(p,))
    A=list(product(range(p),repeat=n*M))
    X=list(product(range(p),repeat=M*k))
    aw=[0]*len(A)
    xw=[0]*len(X)
    edges=[]
    for i,a in enumerate(A):
        for j,x in enumerate(X):
            if all(ring.dot(a[l*M:(l+1)*M],x[h::k])==0 for l in range(n) for h in range(k)):
                edges.append((i,j))
                aw[i]+=1
                xw[j]+=1
    ov=sum(min(F(1,len(A)*aw[i]),F(1,len(X)*xw[j])) for i,j in edges)
    def pfull(a,b):
        return prod(1-F(p**j,p**b) for j in range(a)) if a<=b else 0
    g=pfull(k,M)*pfull(n,M-k)
    assert 0<=ov-g<=2-pfull(n,M)-pfull(k,M)
    return len(edges)


def main():
    total=[0,0,0,0]
    tests=[(zmod(2,(2,)),2,2,2),(zmod(3,(3,)),1,3,1),
           (zmod(4,(2,)),1,2,2),(zmod(4,(2,)),2,2,1),
           (zmod(6,(2,3)),1,2,1),(zmod(8,(2,)),1,2,1),
           (dual_binary(),2,2,2),(dual_binary(),1,3,1)]
    for i,(R,n,M,k) in enumerate(tests):
        for j,v in enumerate(incidence(R,n,M,k,i%2)):
            total[j] += v
    ct=sum(local_counts(R,n,k) for R in [zmod(4,(2,)),zmod(8,(2,)),zmod(9,(3,)),dual_binary()]
           for n,k in [(1,1),(1,3),(2,2),(3,1)])
    uc=sum(uniform_case(p,n,M,k) for p,n,M,k in
           [(2,1,1,1),(2,1,2,1),(2,1,3,1),(2,2,3,2),(2,2,4,2),(3,1,2,1)])
    r=F(0)
    for g in [1,2,4,7,19]:
        for inv_delta in [1,2,9,10000]:
            delta=F(1,inv_delta)
            x=delta/(4*g)
            f=(1-x)**(-g)-1
            assert f<=delta
            r+=f
    assert r>0
    print('PASS incidence matrices / coefficient arrays / zero pairs / prescribed pairs =',*total)
    print('PASS local image-type matrices / uniform benchmark pairs =',ct,uc)
    print('PASS rational geometric-series budget =',20)


if __name__=='__main__':
    main()
