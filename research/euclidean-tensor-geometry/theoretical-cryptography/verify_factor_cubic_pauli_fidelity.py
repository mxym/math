"""Exact cubic-code Weyl sampling and fidelity replay over fixed prime fields."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from verify_factor_path_gowers_acceptance import plus, root, ze, zprod, zstar, zsum, solve
if not __debug__:
    raise RuntimeError("Run without -O.")
rng=Random(2817957)
zero=(0,0,0,0)


def par(x):
    return x.bit_count()&1


def lin(y,B):
    v=0
    for i,w in enumerate(B):
        if y>>i&1:
            v^=w
    return v


def masks(n,r):
    return [sum(1<<i for i in s) for s in combinations(range(n),r)]


def phase(n,degree):
    terms={w:(rng.randrange(8>>(j-1))<<(j-1+int(degree==2)))%8
          for j in range(1,degree+1) for w in masks(n,j)}
    terms[0]=rng.randrange(8)
    return lambda x:sum(c for w,c in terms.items() if w&x==w)%8


def change(n):
    B=[1<<i for i in range(n)]
    if n>1:
        for _ in range(2*n):
            i,j=rng.sample(range(n),2)
            B[i]^=B[j]
    return B


def norm2(a):
    q=zprod(a,zstar(a))
    assert q[1:]==(0,0,0)
    return q[0]


def clad_code(n,k,ell):
    B=change(n)
    a=rng.randrange(1<<n)
    r=k+ell
    D=1<<n
    f=phase(n,3)
    q=phase(n,2)
    g=lambda x:(f(x)+q(x))%8
    support=[a^lin(j,B) for j in range(1<<r)]
    shifts=[lin(j,B) for j in range(1<<ell)]
    # Independent generator sum on the untransformed code, then transport
    # by the affine monomial Clifford and phase-dress its bands.
    mats=[[zero for _ in range(D)] for _ in range(D)]
    for u,z,x in product(range(1<<ell),range(1<<(n-r)),range(D)):
        sign=(-1)**par((x>>r)&z)
        xx=a^lin(x,B)
        yy=a^lin(x^u,B)
        mats[yy][xx]=plus(mats[yy][xx],root(g(yy)-g(xx)+4*(sign<0)))
    # mats are over denominator 2^n rather than the band scale 2^(k+ell).
    st=set(shifts)
    cnt=0
    for u in range(D):
        bands=[x for x in range(D) if mats[x^u][x]!=zero]
        assert set(bands)==(set(support) if u in st else set())
        if u not in st:
            continue
        qq=lambda z:((g(support[z]^u)-g(support[z])-
                      g(support[0]^u)+g(support[0]))%8)//2
        qrows=[]
        for i in range(r):
            b=1<<i
            qrows.append(sum((((qq(b^(1<<j))-qq(b)-qq(1<<j))%4)//2)<<j
                             for j in range(r)))
        kernel=solve(r,[(x,0) for x in qrows])[1]
        assert all(qq(h)%2==0 for h in kernel)
        count=0
        total=0
        for v in range(D):
            wt=(u&v).bit_count()
            raw=zsum(root(g(x^u)-g(x)+4*par(v&x)-2*wt) for x in support)
            formula=zsum(ze(mats[x^u][x],4*par(v&x)-2*wt) for x in range(D))
            assert formula==tuple(c<<(n-r) for c in raw)
            hit=all(qq(h)==2*par(v&lin(h,B)) for h in kernel)
            sq=norm2(raw)
            expect=1<<(r+len(kernel))
            assert sq==(expect if hit else 0)
            count+=bool(sq)
            total+=sq
            cnt+=1
        assert count*expect==total==1<<(n+r)
    return mats,cnt


def apply_h(M,j):
    D=len(M)
    one=1<<j
    N=[]
    for x in range(D):
        row=[]
        for y in range(D):
            row.append(zsum(ze(M[(x&~one)|(a*one)][(y&~one)|(b*one)],
                                4*(a*(x>>j&1)+b*(y>>j&1)))
                            for a,b in product((0,1),repeat=2)))
        N.append(row)
    return N  # denominator multiplied by two


def chi_list(M):
    D=len(M)
    return {
        (u,v):zsum(ze(M[x^u][x],4*par(v&x)-2*(u&v).bit_count())
                    for x in range(D))
        for u,v in product(range(D),repeat=2)
    }


def fidelity_case(n):
    D=1<<n
    k=rng.randrange(n+1)
    rr,ct1=clad_code(n,0,rng.randrange(n+1))
    ss,ct2=clad_code(n,k,rng.randrange(n-k+1))
    j=rng.randrange(n)
    H=apply_h(ss,j)
    ca=chi_list(rr)
    cb=chi_list(H)
    cb0=chi_list(ss)
    K=1<<k
    trace=zsum(zprod(rr[x][y],H[y][x]) for x,y in product(range(D),repeat=2))
    bypauli=zsum(zprod(zstar(a),cb[uv]) for uv,a in ca.items())
    assert bypauli==tuple(D*x for x in trace)
    for (u,v),b in cb.items():
        u1=(u&~(1<<j))|((v>>j&1)<<j)
        v1=(v&~(1<<j))|((u>>j&1)<<j)
        old=cb0[u1,v1]
        assert b==tuple((-1 if u&v&(1<<j) else 1)*2*a for a in old)
    A={p:norm2(x) for p,x in ca.items()}
    B={p:norm2(x) for p,x in cb.items()}
    assert F(sum(A.values()),D**3)==1
    assert F(K*sum(B.values()),4*D**3)==1
    gamma=F(K*sum(b for p,b in B.items() if A[p]),4*D**3)
    second=F(K*K*sum(b for p,b in B.items() if A[p]),4*D**3)
    assert second==K*gamma
    cnt=0
    for p in A:
        a,b=F(A[p],D**2),F(B[p],4*D**2)
        if a+b:
            assert 4*K*K*a*b <= K*(a+K*b)**2
            cnt+=1
    return ct1+ct2,cnt


def field_rank(rows,p):
    a=[row[:] for row in rows]
    n=len(a[0])
    h=0
    for j in range(n):
        w=next((i for i in range(h,len(a)) if a[i][j]),None)
        if w is None:
            continue
        a[w],a[h]=a[h],a[w]
        b=pow(a[h][j],-1,p)
        a[h]=[b*x%p for x in a[h]]
        for i,row in enumerate(a):
            if i!=h:
                a[i]=[(x-row[j]*y)%p for x,y in zip(row,a[h])]
        h+=1
    return h


def odd_check():
    checks=0
    for p in (3,5):
        n=3
        pts=list(product(range(p),repeat=n))
        for _ in range(12):
            terms=[(e,rng.randrange(p)) for e in product(range(4),repeat=n)
                   if sum(e)<=3]
            def f(x):
                r=0
                for a,c in terms:
                    for e,w in zip(a,x):
                        c=c*pow(w,e,p)%p
                    r+=c
                return r%p
            a=rng.choice(pts)
            add=lambda x,y:tuple((u+v)%p for u,v in zip(x,y))
            q={x:(f(add(x,a))-f(x))%p for x in pts}
            base=[tuple(int(i==j) for j in range(n)) for i in range(n)]
            N=[[(q[add(b,c)]-q[b]-q[c]+q[pts[0]])%p for c in base] for b in base]
            r=field_rank(N,p)
            hits=0
            for z in pts:
                h=[0]*p
                for x in pts:
                    h[(q[x]+sum(u*v for u,v in zip(x,z)))%p]+=1
                sq=[sum(h[i]*h[(i-j)%p] for i in range(p)) for j in range(p)]
                assert all(x==sq[-1] for x in sq[1:])
                value=sq[0]-sq[-1]
                assert value in (0,p**(2*n-r))
                hits+=bool(value)
                checks+=1
            assert hits==p**r
    return checks


if __name__=="__main__":
    f=[fidelity_case(n) for n in (2,3,4) for _ in range(14)]
    print("code band/frequency tests; exact variance comparisons:",
          sum(x for x,_ in f),sum(y for _,y in f))
    print("odd-prime finite quadratic responses:",odd_check())
    print("PASS cubic Pauli fidelity sampling")
