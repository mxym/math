"""Finite exact replay of joint module descent and product cuts in tiny rings."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr, product
from collections import Counter
from math import prod


def phi(v,u):
    return prod(1-F(1,u**i) for i in range(1,v+1))


def beta(k,r,u):
    return prod(1-F(1,u**(k-j)) for j in range(r)) if r<=k else F(0)


def types(ell,L):
    return cwr(range(L+1),ell)


def num(u,L,d):
    B=sum(b-a for i,a in enumerate(d) for b in d[i+1:])
    return u**B*phi(len(d),u)/prod(phi(v,u) for v in Counter(d).values())


def hit(u,L,k,d):
    return F(1,u**(k*sum(d)))*beta(k,sum(i<L for i in d),u)


def explicit(u0,L,u,kap,h,ell,k):
    return sum(num(u0,L,d)*hit(u,h*L,k,[h*x for x in d])**kap for d in types(ell,L))


def dynamic(u0,L,u,kap,h,ell,k):
    V={0:F(1)}
    for t in range(1,L+1):
        V={r:sum(v/phi(r-s,u0) for s,v in V.items() if s<=r) *
             F(u0**(r*(ell-r)),u**(kap*k*h*(ell-r)))
           for r in range(min(k,ell)+1)}
    return phi(ell,u0)*sum(v*beta(k,r,u)**kap/phi(ell-r,u0) for r,v in V.items())


def factor(q):
    v=[]
    p=2
    while p*p<=q:
        e=0
        while q%p==0:
            q//=p
            e+=1
        if e:
            v.append((p,e))
        p+=1
    if q>1:
        v.append((q,1))
    return v


def order(p,m):
    i,x=1,p%m
    while x!=1:
        x=x*p%m
        i+=1
    return i


def descent(q,n,b,ell,k):
    m=n//b
    r=F(1)
    for p,e in factor(q):
        if p==2:
            r*=dynamic(2,e*b,2,1,m,ell,k)
        else:
            f0,f=order(p,2*b),order(p,2*n)
            r*=dynamic(p**f0,e,p**f,m*f0//f,1,ell,k)**(b//f0)
    return r


def row_split(q,n,a1,a2,k):
    ans=F(1)
    for p,a in factor(q):
        f=1 if p==2 else order(p,2*n)
        u=p**f
        L=a*n if p==2 else a
        z=sum(num(u,L,d)*num(u,L,e)*hit(u,L,k,d+e)
              for d in types(a1,L) for e in types(a2,L))
        ans*=z**(1 if p==2 else n//f)
    return ans


def mul(a,b,q):
    n=len(a)
    x=[0]*n
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            x[(i+j)%n] += (-1 if i+j>=n else 1)*v*w
    return tuple(v%q for v in x)


def scalar(a,z,q):
    return sum((mul(row,z,q) for row in a),())


def plus(a,b,q):
    return tuple((x+y)%q for x,y in zip(a,b))


def image(A,R,q):
    ell,n=len(A[0]),len(R[0])
    W={(0,)*(ell*n)}
    for a in A:
        C={scalar(a,x,q) for x in R}
        if W <= C:
            W=C
        elif not C <= W:
            gs=[scalar(a,[int(i==j) for i in range(n)],q) for j in range(n)]
            for g in gs:
                if g not in W:
                    W={plus(x,tuple(h*j%q for j in g),q) for x in W for h in range(q)}
    return frozenset(W)


def mask(W,S):
    return all(tuple(v if keep else 0 for v,keep in zip(x,S)) in W for x in W)


def enumerate_layouts():
    check=0
    for q,n,ell,k in ((2,2,2,2),(2,2,3,1),(3,2,2,1),(5,2,2,1),
                       (6,2,2,1),(4,2,2,1),(2,4,2,1),(2,2,3,2)):
        R=list(product(range(q),repeat=n))
        D=n*ell
        al={b:tuple(i%n%(n//b)==0 for i in range(D))
            for b in (1,2,4) if b<=n}
        rows=[tuple(i//n<a for i in range(D)) for a in range(1,ell)]
        all_rows=[tuple(i//n==0 or j>>(i//n-1)&1 for i in range(D))
                  for j in range(2**(ell-1)-1)]
        parity=[tuple((i%n)%2==off[i//n] for i in range(D))
                for off in product(range(2),repeat=ell)]
        cols=list(product(R,repeat=ell))
        vals=Counter()
        for A in product(cols,repeat=k):
            W=image(A,R,q)
            c={b:mask(W,m) for b,m in al.items()}
            assert sorted(c.values())==list(c.values())
            for b,v in c.items():
                vals['a',b]+=v
            r=[mask(W,m) for m in rows]
            p=[mask(W,m) for m in parity]
            for i,v in enumerate(r):
                vals['r',i]+=v
            for i,v in enumerate(p):
                vals['p',i]+=v
            if D<=6:
                all_masks=(tuple(int(i==0 or j>>(i-1)&1) for i in range(D))
                           for j in range(2**(D-1)-1))
                assert (any(p) or any(mask(W,S) for S in all_rows)) == any(mask(W,S) for S in all_masks)
            check+=1
        M=len(cols)**k
        for b in al:
            assert F(vals['a',b],M)==descent(q,n,b,ell,k)
        for i in range(ell-1):
            assert F(vals['r',i],M)==row_split(q,n,i+1,ell-i-1,k)
        assert all(vals['p',i]==vals['a',n//2] for i in range(len(parity)))
    return check


def check_fixed_orbits():
    count=0
    for q,n,uniformizer,L in ((3,1,(0,),1),(4,1,(2,),2),(2,2,(1,1),2)):
        R=list(product(range(q),repeat=n))
        u=3 if q==3 else 2
        tab={tuple(u**sum(max(0,L-d-j) for d in ds) for j in range(L+1)):ds
             for ds in types(2,L)}
        cols=list(product(R,repeat=2))
        seen=Counter(image(A,R,q) for A in product(cols,repeat=2))
        nmods=Counter()
        for W,hit_count in seen.items():
            sizes=[]
            WW=W
            for j in range(L+1):
                sizes.append(len(WW))
                WW=frozenset(mul(x[:n],uniformizer,q)+mul(x[n:],uniformizer,q) for x in WW)
            d=tab[tuple(sizes)]
            assert F(hit_count,len(cols)**2)==hit(u,L,2,d)
            nmods[d]+=1
            count+=1
        assert all(v==num(u,L,d) for d,v in nmods.items()) and len(nmods)==len(tab)
    return count


def checksums():
    nd=nr=0
    for u,L,k,ell in product((2,3,5),(1,2,5),(1,2,3),(1,2,3,4)):
        h=2
        assert dynamic(u,L,u,1,h,ell,k)==explicit(u,L,u,1,h,ell,k)
        assert dynamic(u,L,u*u,2,1,ell,k)==explicit(u,L,u*u,2,1,ell,k)
        assert dynamic(u,L,u,1,1,ell,k)==1
        nd+=3
    for ell in range(2,21):
        for k in range(1,ell):
            vals=[]
            for a in range(1,ell):
                b=ell-a
                vals += [x*(b-y)+y*(a-x)
                         for x,y in product(range(a+1),range(b+1)) if x+y==k]
            assert min(vals)==min(k,ell-k)
            nr+=1
    return nd,nr


if __name__=='__main__':
    print('PASS complete dyadic public arrays / local submodule orbits / DP and exponent:',
          enumerate_layouts(),check_fixed_orbits(),checksums())
