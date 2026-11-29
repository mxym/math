"""Exact toy replay of ideal cells and binary recursion; no density evaluator."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def grid(q,n):
    return product(range(q),repeat=n)


def negacyc(a,b,q):
    n=len(a)
    r=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<n:
                r[i+j] += x*y
            else:
                r[i+j-n] -= x*y
    return tuple(x%q for x in r)


def image(q,*a):
    n=len(a[0])
    C={(0,)*n}
    for aa in a:
        new={negacyc(aa,x,q) for x in grid(q,n)}
        if C <= new:
            C=new
        elif not new <= C:
            for j in range(n):
                g=negacyc(aa,tuple(int(i==j) for i in range(n)),q)
                if g in C:
                    continue
                old=C
                C={tuple((v+k*w)%q for v,w in zip(x,g)) for x in old for k in range(q)}
        if len(C)==q**n:
            break
    return C


def sizes(n):
    b=1
    while b<=n:
        yield b
        b*=2


def cells(C,n,b):
    m=n//b
    if not all(tuple(x[j] if j%m==0 else 0 for j in range(n)) in C for x in C):
        return None
    D={x[::m] for x in C}
    # Check equality, not just a dimension consequence.
    assert len(D)**m==len(C)
    assert all(x[j::m] in D for x in C for j in range(m))
    return D


def least(C,n):
    for b in sizes(n):
        D=cells(C,n,b)
        if D is not None:
            return b,D


def transpoly(n,r,q):
    out=[0]*n
    for j in range(r+1):
        out[j%n] += (-1 if j>=n else 1)*comb(r,j)
    return tuple(u%q for u in out)


def code(n,r):
    return image(2,transpoly(n,r,2))


def fold(W,n,b,r):
    if n==1:
        return W[0][(0,)]+W[0][(1,)] if r==0 else W[0][(0,)]
    h=n//2
    if b>1:
        K=list(grid(2,b//2))
        if r>=h:
            G=[{c:w[c+c] for c in K} for w in W]
        else:
            G=[{c:sum(w[z+tuple(x^y for x,y in zip(z,c))] for z in K)
                for c in K} for w in W]
        return fold(G,h,b//2,r-h if r>=h else r)
    if r>=h:
        G=[{(c,):W[j][(c,)]*W[j+h][(c,)] for c in (0,1)} for j in range(h)]
    else:
        G=[{(c,):sum(W[j][(z,)]*W[j+h][(z^c,)] for z in (0,1))
            for c in (0,1)} for j in range(h)]
    return fold(G,h,1,r-h if r>=h else r)


def weights(x):
    return prod(1+(11*j+31*v)%17 for j,v in enumerate(x))


def mixed_cases():
    ncases=terms=0
    for n,q in ((2,4),(2,6),(2,8),(2,12),(2,20),(4,2),(4,4),(4,6),(4,10)):
        two=q&-q
        Q=q//two
        e=two.bit_length()-1
        a0=(0,)*n
        a1=tuple((j*j+2*j)%q for j in range(n))
        a2=transpoly(n,min(3,n),q)
        for row in ((a0,),(a1,),(a2,),(a1,a2)):
            C=image(q,*row)
            odd=image(Q,*row)
            ev=image(two,*row)
            b,D=least(odd,n)
            m=n//b
            assert len(ev)&(len(ev)-1)==0
            depth=e*n-(len(ev).bit_length()-1)
            if depth==e*n:
                reconstructed={x for x in grid(q,n)
                               if all(v%two==0 for v in x)
                               and all(tuple(v%Q for v in x[j::m]) in D for j in range(m))}
                assert reconstructed==C
            else:
                l,r=divmod(depth,n)
                hi=2**l
                binary=code(n,r)
                W=[]
                for j in range(m):
                    w={z:0 for z in grid(2,b)}
                    for x in grid(q,b):
                        if any(v%hi for v in x) or tuple(v%Q for v in x) not in D:
                            continue
                        z=tuple((v//hi)%2 for v in x)
                        w[z]+=prod(1+(11*(j+m*t)+31*v)%17 for t,v in enumerate(x))
                    W.append(w)
                reconstructed={x for x in grid(q,n)
                               if all(v%hi==0 for v in x)
                               and tuple((v//hi)%2 for v in x) in binary
                               and all(tuple(v%Q for v in x[j::m]) in D for j in range(m))}
                assert reconstructed==C
                assert fold(W,n,b,r)==sum(weights(x) for x in C)
            ncases+=1
            terms+=len(C)
    return ncases,terms


def order(p,m):
    f,y=1,p%m
    while y!=1:
        y=y*p%m
        f+=1
    return f


def cdf(n,b,factorization,k):
    z=F(1)
    for p,a in factorization:
        f,f0=order(p,2*n),order(p,2*b)
        h=(n//b)*f0
        assert h%f==0 and b%f0==0
        h//=f
        lam=F(1,p**(k*f))
        group=(1-lam)**h*sum(lam**(h*j) for j in range(a))+lam**(h*a)
        z*=group**(b//f0)
    return z


def random_cases():
    count=0
    for n,factors in ((2,((5,1),)),(2,((5,2),)),(2,((3,1),(5,1))),
                      (4,((3,1),)),(4,((5,1),))):
        q=prod(p**a for p,a in factors)
        tally={j:0 for j in sizes(n)}
        for a in grid(q,n):
            b,D=least(image(q,a),n)
            tally[b]+=1
            count+=1
        for b in sizes(n):
            assert F(sum(v for j,v in tally.items() if j<=b),q**n)==cdf(n,b,factors,1)
    for n in (1,2):
        q=5
        tally={b:0 for b in sizes(n)}
        for a,c in product(grid(q,n),repeat=2):
            b,D=least(image(q,a,c),n)
            tally[b]+=1
            count+=1
        for b in sizes(n):
            assert F(sum(v for j,v in tally.items() if j<=b),q**(2*n))==cdf(n,b,((q,1),),2)
    return count


def independent_binary():
    count=0
    for n in (2,4,8):
        for r,b in product(range(n+1),sizes(n)):
            m=n//b
            W=[{x:1+(5*j+7*sum((i+1)*z for i,z in enumerate(x)))%23
                for x in grid(2,b)} for j in range(m)]
            C=code(n,r)
            assert fold(W,n,b,r)==sum(prod(W[j][eta[j::m]] for j in range(m)) for eta in C)
            count+=1
    return count


if __name__=='__main__':
    print('PASS fixed/mixed supports, complete random rows, independent positive recursions:',
          mixed_cases(),random_cases(),independent_binary())
