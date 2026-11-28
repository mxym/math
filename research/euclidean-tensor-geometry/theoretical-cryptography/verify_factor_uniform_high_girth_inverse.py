"""Exact checks for uniform high-girth graph inverse intervals."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")
rng=Random(318774)


def polyadd(a,b):
    d=max(len(a),len(b))
    x=a+[F(0)]*(d-len(a))
    for i,c in enumerate(b):
        x[i]+=c
    return x


def scale(a,s):
    return [s*c for c in a]


def prod(a,b):
    x=[F(0)]*(len(a)+len(b)-1)
    for i,c in enumerate(a):
        for j,e in enumerate(b):
            x[i+j]+=c*e
    return x


def ev(a,z):
    x=F(0)
    for c in reversed(a):
        x=z*x+c
    return x


def quot(a,z):
    b=[F(0)]*(len(a)-1)
    for j in range(len(b)-1,-1,-1):
        b[j]=z*(b[j+1] if j+1<len(b) else 0)-a[j+1]
    assert z*b[0]==a[0]
    return b


def monic(d,m):
    p=[[F(1)]]
    if not m:
        return p
    p.append([F(0),F(1)])
    for i in range(1,m):
        p.append(polyadd([0]+p[-1],scale(p[-2],-d if i==1 else 1-d)))
    return p


def norm_squares(d,m):
    return [1]+[d*(d-1)**j for j in range(m)]


def root_mom(d,L):
    x=[1]+[0]*(L+1)
    out=[]
    for t in range(L+1):
        out.append(x[0])
        q=[0]*len(x)
        for j in range(t+1):
            if j>0:
                q[j-1]+=x[j]
            q[j+1]+=x[j]*(d if j==0 else d-1)
        x=q
    return out


def inner(a,b,mom):
    c=prod(a,b)
    return sum(x*y for x,y in zip(c,mom))


def cert(d,m,z,la):
    pol=monic(d,m)
    ns=norm_squares(d,m)
    K=[F(0)]
    for a,h in zip(pol,ns):
        K=polyadd(K,scale(a,ev(a,z)/h))
    k=ev(K,z)
    R=scale(K,1/k)
    m0=root_mom(d,2*m)
    assert ev(R,z)==1 and inner(R,R,m0)==1/k
    P=quot(polyadd([F(1)],scale(prod(R,R),-1)),z)
    lower=sum(x*y for x,y in zip(P,m0))
    return lower,lower+1/(la*k),k


def jac_mom(d,n,last,L):
    # Rational diagonal conjugate of the symmetric Jacobi matrix; root
    # moments are invariant under this diagonal change of basis.
    x=[1]+[0]*(n-1)
    out=[]
    for _ in range(L+1):
        out.append(x[0])
        q=[F(0)]*n
        for i in range(n):
            if i:
                q[i-1]+=x[i]
            if i+1<n:
                q[i+1]+=x[i]*(d if i==0 else d-1)
            else:
                q[i]+=last*x[i]
        x=q
    return out


def j_inverse(d,n,last,z):
    x=z-last
    assert x>0
    for i in reversed(range(n-1)):
        x=z-(d if i==0 else d-1)/x
        assert x>0
    return 1/x


def edge_replay():
    tests=0
    for r in (4,9,16):
        d=r+1
        b=F(2*{4:2,9:3,16:4}[r])
        for m in range(2,14):
            p=monic(d,m)
            h=norm_squares(d,m)
            k0=cert(d,m,b,F(1))[2]
            formula=1+sum(F(((d-2)*j+d)**2,d*(d-1)) for j in range(1,m+1))
            assert k0==formula
            for q in (1,3,81):
                lam=b/(64*q*(m+1)**2)
                u=b-lam
                s=[ev(x,u) for x in p]
                assert all(x>0 for x in s)
                alpha=u-r*s[-2]/s[-1]
                assert alpha>=0
                # Nonnegative uI−J_tilde: the exact final pivot is zero.
                assert u-alpha-r*s[-2]/s[-1]==0
                assert all(s[i]/s[i-1]>0 for i in range(1,m+1))
                a=jac_mom(d,m,F(0),2*m-1)
                c=jac_mom(d,m+1,alpha,2*m-1)
                assert a==c==root_mom(d,2*m-1)
                w=1/sum(x*x/hh for x,hh in zip(s,h))
                fac=s[-1]/ev(p[-1],b)
                lo=j_inverse(d,m,F(0),b)
                hi=j_inverse(d,m+1,alpha,b)
                assert hi-lo>=w*fac*fac/lam>=F(4,9*(m+2)**3)/lam
                x,y,_=cert(d,m-1,b,lam)
                assert x<=lo<=hi<=y
                assert y-x<=1/(lam*(m-1)**3)*6
                tests+=1
    return tests


def solve(A,v):
    n=len(A)
    a=[row[:]+[F(int(i==v))] for i,row in enumerate(A)]
    for i in range(n):
        assert a[i][i]>0
        for j in range(i+1,n):
            x=a[j][i]/a[i][i]
            if x:
                for k in range(i,n+1):
                    a[j][k]-=x*a[i][k]
    rhs=[F(0)]*n
    for j in range(n-1,-1,-1):
        rhs[j]=(a[j][-1]-sum(a[j][k]*rhs[k] for k in range(j+1,n)))/a[j][j]
    return rhs[v]


def signed_graphs():
    blocks=[list(range(0,3)),list(range(3,6))]
    E1=[(u,v) for u in blocks[0] for v in blocks[1]]
    # The order-two projective-plane incidence graph has girth six.
    E2=[(u-1,v+6) for u in range(1,8) for v in range(1,8)
        if (u&v).bit_count()%2==0]
    checks=0
    for E,n,g in ((E1,6,4),(E2,14,6)):
        m=(g-1)//2
        for _ in range(10):
            H=[[F(0)]*n for _ in range(n)]
            for i,j in E:
                H[i][j]=H[j][i]=F(rng.choice((-1,1)))
            assert all(sum(map(abs,row))==3 for row in H)
            for v in (0,n//2,n-1):
                x=[F(int(i==v)) for i in range(n)]
                mu=[]
                for _ in range(g):
                    mu.append(x[v])
                    x=[sum(a*b for a,b in zip(row,x)) for row in H]
                assert mu==root_mom(3,g-1)
                z=rng.choice((F(4),F(7,2),F(301,100)))
                l,h,_=cert(3,m,z,z-3)
                A=[[(z if i==j else 0)-a for j,a in enumerate(row)]
                   for i,row in enumerate(H)]
                y=solve(A,v)
                assert l<=y<=h
                checks+=1
    return checks


if __name__=="__main__":
    print("exact Jacobi edge ambiguity cases:",edge_replay())
    print("signed regular graph inverse intervals:",signed_graphs())
    print("PASS uniform high-girth inverse")
