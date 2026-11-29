"""Exact replays for FactorWeakAngleCalibration.md; standard library only."""
from collections import Counter, deque
from itertools import combinations, product


def require(c):
    if not c:
        raise RuntimeError("certificate failed")


ZERO = (0,) * 8
ONE = (1,) + (0,) * 7


def scale(a, k):
    return tuple(k * x for x in a)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def zpower(a, r):
    ans = [0] * 8
    for i, v in enumerate(a):
        j = (i + r) % 16
        ans[j % 8] += -v if j >= 8 else v
    return tuple(ans)


def multiply(a, b):
    ans = [0] * 8
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            k = i + j
            ans[k % 8] += u * (-v if k >= 8 else v)
    return tuple(ans)


def conj(a):
    return (a[0],) + tuple(-a[8 - i] for i in range(1, 8))


COS = add(zpower(ONE, 1), zpower(ONE, -1))
ISIN = add(zpower(ONE, 1), scale(zpower(ONE, -1), -1))


def pivot(P, n):
    return P & ((1 << n) - 1), P >> n


def symp(a, b, n):
    x, z = pivot(a, n)
    y, w = pivot(b, n)
    return ((x & w) ^ (y & z)).bit_count() & 1


def trans(a, b, n):
    return a ^ b if symp(a, b, n) else a


def pauli(A, P, n):
    x, z = pivot(P, n)
    i = (x & z).bit_count()
    out = [ZERO] * len(A)
    for v, a in enumerate(A):
        out[v ^ x] = zpower(a, 4 * i + 8 * ((v & z).bit_count() & 1))
    return out


def rot(A, P, sign, n):
    return [add(multiply(a, COS), scale(multiply(b, ISIN), sign))
            for a, b in zip(A, pauli(A, P, n))]


def no_state(n):
    return [ONE] + [ZERO] * ((1 << n) - 1)


def state(n, axes, signs):
    out = no_state(n)
    for j, P in enumerate(axes):
        out = rot(out, P, -1 if signs >> j & 1 else 1, n)
    return out


def square(a):
    return multiply(a, a)


def norm(a):
    return multiply(a, conj(a))


def total(A):
    out = ZERO
    for a in A:
        out = add(out, a)
    return out


def expectation(A, P, n):
    a = total(multiply(conj(x), y) for x, y in zip(A, pauli(A, P, n)))
    require(a == conj(a))
    return a


from fractions import Fraction as F
from random import Random


def alphabet(n):
    # Bit zero is the output o; data sites 1..n-1.
    q=1<<n
    A=[1]+[1|(1<<i) for i in range(1,n)]
    for k in range(3):
        for S in combinations(range(1,n),k):
            A.append(1|q|sum(1<<(n+i) for i in S))
    return A


def forward_conj(P, A, n):
    a,b=pivot(A,n)
    x,z=pivot(P,n)
    if not symp(P,A,n):
        return P,1
    h=(a&b).bit_count()+(x&z).bit_count()+2*((b&x).bit_count()&1)+1
    y,w=pivot(A^P,n)
    chi=(h-(y&w).bit_count())%4
    require(chi in (0,2))
    return A^P,(-1 if chi else 1)


def shot(a,n):
    A=[ZERO]*(1<<n)
    A[a]=ONE
    return A


def synthesis(n, target, angle_sign):
    A=alphabet(n)
    all={a:(a,(),1) for a in A}
    q=deque(A)
    while q and target not in all:
        v=q.popleft()
        ini,path,sg=all[v]
        for j in A:
            u,eps=forward_conj(v,j,n)
            if u not in all:
                all[u]=(ini,path+(j,),sg*eps)
                q.append(u)
    require(target in all)
    ini,path,sg=all[target]
    gates=[(a,-1) for a in reversed(path) for _ in range(2)]+[(ini,sg*angle_sign)]+[
            (a,1) for a in path for _ in range(2)]
    return gates


def exact_rebit():
    comp=0
    for m in range(1,4):
        n=m+1
        P=[0]+[u for i in range(m) for u in (1<<i,1<<(m+i),(1<<i)|(1<<(m+i)))]
        P += [(1<<(m+i)) | (1<<(m+j)) for i,j in combinations(range(m),2)]
        for p in P:
            x,z=pivot(p,m)
            real=(x&z).bit_count()%2==0
            Q=(x<<1)|(z<<(n+1))
            Q ^= ((1<<n)|1) if real else 0
            sc=-1 if real else 1
            synth=synthesis(n,Q,sc)
            for v in range(1<<m):
                for phase in range(2):
                    vec=shot(v,m)
                    if phase:
                        vec=[zpower(a,4) for a in vec]
                    amp=rot(vec,p,1,m)
                    M=[]
                    for a in amp:
                        M.extend((add(a,conj(a)),zpower(add(a,scale(conj(a),-1)),-4)))
                    V=shot(v*2+phase,n)
                    L=rot(V,Q,sc,n)
                    require(M==[scale(a,2) for a in L])
                    B=V
                    for q,s in synth:
                        B=rot(B,q,s,n)
                    require(B==[scale(a,1<<(len(synth)-1)) for a in L])
                    comp+=1
    return comp


def event_proof():
    checked=0
    for n in range(2,5):
        A=alphabet(n)
        for q in range(2,1<<n,2):
            for k in range(4):
                for axes in product(A,repeat=k):
                    w=q
                    for p in axes:
                        w=trans(w,p,n)
                    require(pivot(w,n)[0])
                    checked+=1
    n=2
    seq=[13,1,5,3]
    require(all(a in alphabet(n) for a in seq))
    w=2
    for p in seq:
        a=w
        w=trans(w,p,n)
        require(w!=a)
    require(w==8)
    for L in range(1,18):
        prob=F(1,2*L*L)  # A rational small-angle proxy for the binomial identity.
        odd=(1-(1-2*prob)**L)/2
        expect=sum(F(comb_coeff(L,j))*prob**j*(1-prob)**(L-j)
                   for j in range(1,L+1,2))
        require(odd==expect and F(1,8*L)<odd<=F(1,2*L))
    return checked


def comb_coeff(n,k):
    v=1
    for r in range(k):
        v=v*(n-r)//(r+1)
    return v


def sample_order_graph(n, rng):
    r=rng.randrange(1,1<<n)
    e=[(rng.randrange(2) if r>>i&1 else 0) for i in range(n)]
    F=[e[i] if r>>i&1 else 1 for i in range(n)]
    B=[e[i]<<i for i in range(n)]
    for i,j in combinations(range(n),2):
        if F[i] and r>>j&1:
            B[i]|=1<<j;B[j]|=1<<i
    return r,e,B


def amplitude_brute(n, B, y):
    full=ZERO
    for x in range(1<<n):
        p=0
        for i in range(n):
            if x>>i&1:
                p+=(B[i]>>i)&1
                p+=2*((x&B[i]&((1<<i)-1)).bit_count())
        w=zpower(ONE,-4*p+8*((x&y).bit_count()&1))
        for j in range(n):
            w=multiply(w,ISIN if x>>j&1 else COS)
        full=add(full,w)
    return full


def transfers():
    rng=Random(261)
    c=0
    for n in range(1,8):
        for _ in range(9):
            r,e,B=sample_order_graph(n,rng)
            y=rng.randrange(1<<n)
            a,b=shot(0,1),shot(1,1)
            for i in range(n):
                s=-1 if y>>i&1 else 1
                if r>>i&1:
                    axis=3 if e[i] else 2
                    if e[i]: s=-s
                else:
                    axis=1
                a=rot(a,axis,s,1)
                b=rot(b,axis,s,1)
            x0,x1=total(a),total(b)
            require(x0==amplitude_brute(n,B,y))
            require(x1==amplitude_brute(n,B,y^r))
            require(add(norm(x0),norm(x1))==scale(ONE,2*4**n))
            c+=2
    return c


def overlap():
    # Q(sqrt(2)) coordinates with common denominator 2.
    u=[[(2,0),(0,0),(0,0)], [(-2,0),(0,0),(0,0)]]
    u+=[[(0,0),(0,a),(0,b)] for a,b in product((1,-1),repeat=2)]
    v=[[z,y,x] for x,y,z in u]
    dots=[]
    for A,B in product(u,v):
        a=sum(x*w+2*y*z for (x,y),(w,z) in zip(A,B))
        b=sum(x*z+y*w for (x,y),(w,z) in zip(A,B))
        req=(a*a+2*b*b,2*a*b)
        require(req[1]==0)
        dots.append(F(req[0],16))
    require(max(dots)==F(1,2))
    return len(dots)


def main():
    print("exact realification/signed allowed-axis basis tests:",exact_rebit())
    print("zero-to-three transvection checks and sharp four-step example:",event_proof())
    print("independent one-logical prefix amplitudes:",transfers())
    print("two-cap cross-axis angular products:",overlap())
    print("weak-angle calibration and rigid branch resource arithmetic: exact checks pass")


if __name__=="__main__":
    main()
