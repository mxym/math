"""Exact structural tests for FactorHartreeMovingProductSimulation.md (Python stdlib)."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run in normal mode, not with -O")


# A Laurent coefficient indexed by its integer frequency. Coefficients in this
# fixture are real; conjugation reverses the frequency.
def P(x=0,w=0):
    return {w:F(x)} if x else {}


def add(*xs):
    h={}
    for x in xs:
        for k,a in x.items():
            z=h.get(k,F(0))+a
            if z:
                h[k]=z
            else:
                h.pop(k,None)
    return h


def sc(p,x):
    return {k:x*y for k,y in p.items() if x*y}


def mul(a,b):
    return add(*(P(x*y,i+j) for i,x in a.items() for j,y in b.items()))


def prod(xs):
    z=P(1)
    for x in xs:
        z=mul(z,x)
    return z


def star(a):
    return {-k:x for k,x in a.items()}


def pm(a,b):
    return [[add(*(mul(x,y) for x,y in zip(row,col))) for col in zip(*b)]
            for row in a]


def tr(a):
    return [list(r) for r in zip(*a)]


def db(x,i):
    return (x>>i)&1


def mr(m):
    return [[P(x) for x in row] for row in m]


IP=mr(((1,0),(0,1)))
SITES=3
N=1<<SITES

I4=((1,0),(0,1),(-1,0),(0,-1))


def ev(a,t):
    return tuple(sum(c*I4[(k*t)%4][j] for k,c in a.items()) for j in (0,1))


def avg(a,l,r):
    # Output in Q*pi + Q + i Q; physical endpoints l*pi/2, r*pi/2.
    p=a.get(0,0)*F(r-l,2)
    x=y=F(0)
    for k,c in a.items():
        if k:
            ar,ai=I4[(k*r)%4]
            br,bi=I4[(k*l)%4]
            x+=c*F(ai-bi,k)
            y-=c*F(ar-br,k)
    return p,x,y


def times_i(t):
    a,b=t
    return -b,a


def l2gs(x):
    a,b=x
    return a*a+b*b


def subtractg(a,b):
    return a[0]-b[0],a[1]-b[1]


def rz(a):
    return [[{k:x for k,x in y.items()} for y in row] for row in a]


def embedded(terms,x,y):
    return prod(terms.get(i,IP)[db(x,i)][db(y,i)] for i in range(SITES))


def identities():
    rng=Random(145)
    band=phase=exact_order=near=matrixcount=0
    big=1<<110
    q=2
    for fixture in range(12):
        hdiag=([0,big+2*fixture],[0,big+2*fixture+1],[0,-big+fixture-3])
        A=[]
        V=[]
        Valt=[]
        pre=[]
        for i in range(SITES):
            a,b=rng.choice(((3,4),(5,12),(7,24),(20,21)))
            d={3:5,5:13,7:25,20:29}[a]
            V.append(mr(((F(a,d),F(-b,d)),(F(b,d),F(a,d)))))
            Valt.append(tr(V[-1]))
            Z=[]
            for j in range(q):
                x,y,z=[F(rng.randrange(-12,13),13) for _ in range(3)]
                re=[[x,y],[y,z]]
                Z.append([[P(re[r][c],hdiag[i][r]-hdiag[i][c]) for c in (0,1)]
                          for r in (0,1)])
            A.append([pm(pm(tr(V[-1]),M),V[-1]) for M in Z])
            pre.append(Z)
        means=[[M[0][0] for M in row] for row in A]
        C=[]
        for row in A:
            R=[]
            for m in row:
                k=rz(m)
                for j in (0,1):
                    k[j][j]=add(k[j][j],sc(m[0][0],-1))
                R.append(k)
            C.append(R)
        E=[(i,j,a,c,F(rng.randrange(-4,5),9))
           for i in range(SITES) for j in range(i+1,SITES)
           for a,c in product(range(q),repeat=2)]
        scalar=add(*(sc(mul(means[i][a],means[j][c]),v) for i,j,a,c,v in E))
        vv=[{} for _ in range(N)]
        for x,y in product(range(N),repeat=2):
            raw=add(*(sc(embedded({i:A[i][a],j:A[j][c]},x,y),v) for i,j,a,c,v in E))
            res=add(*(sc(embedded({i:C[i][a],j:C[j][c]},x,y),v) for i,j,a,c,v in E))
            linear=add(*(sc(add(mul(means[i][a],embedded({j:A[j][c]},x,y)),
                                 mul(means[j][c],embedded({i:A[i][a]},x,y))),v)
                        for i,j,a,c,v in E))
            assert add(raw,sc(linear,-1)) == add(res,sc(scalar,-int(x==y)))
            if y==0:
                vv[x]=res
            assert abs(x.bit_count()-y.bit_count())<=2 or not res
            if x==y:
                assert res==star(res)
            matrixcount+=1
            phase+=len(raw)+len(linear)+len(res)
            near+=sum(0<abs(w)<=3 for w in res)
            # FTC and additivity for signed frequencies across three periods.
            for l,m,r in ((0,1,3),(-2,0,1),(-3,2,6)):
                v0=avg(res,l,r)
                assert v0 == tuple(x+y for x,y in zip(avg(res,l,m),avg(res,m,r)))
                dres={k:k*x for k,x in res.items() if k}
                z,dp,dq=avg(dres,l,r)
                assert z==0 and times_i((dp,dq))==subtractg(ev(res,r),ev(res,l))
                assert avg(star(res),l,r)==(v0[0],v0[1],-v0[2])
                exact_order+=1
        # Independent per-site column formula for the moving vacuum pair sector.
        Q={}
        for i,j,a,c,v in E:
            zi=1<<i
            zj=1<<j
            output=zi|zj
            term=mul(A[i][a][1][0],A[j][c][1][0])
            Q[output]=add(Q.get(output,{}),sc(term,v))
        assert vv==[Q.get(x,{}) for x in range(N)]
        v1=add(*(mul(x,star(x)) for x in vv))
        v2=add(*(mul(x,star(x)) for x in Q.values()))
        assert v1==v2
        assert all(l2gs(ev(v1,t))==l2gs(ev(v2,t)) and ev(v1,t)[1]==0
                   and ev(v1,t)[0]>=0 for t in range(4))
        for t in range(-1,4):
            other=[[pm(pm(tr(Valt[i]),M),Valt[i])[0][0]
                    for M in pre[i]] for i in range(SITES)]
            l2=sum(l2gs(ev(add(means[i][a],sc(other[i][a],-1)),t))
                   for i,a in product(range(SITES),range(q)))
            d2=sum(add(V[i][r][c],sc(Valt[i][r][c],-1)).get(0,0)**2
                   for i,r,c in product(range(SITES),range(2),range(2)))
            # Generated directions have operator norm <= 2; use 2 in the
            # expectation sensitivity bound, rather than normalizing data.
            assert l2<=16*q*d2
            band+=1
        assert any(abs(k) >= 1<<109 for val in vv for k in val)
    assert matrixcount==768 and exact_order==2304 and band==60 and near>0
    return matrixcount,phase,exact_order,band,near


def first_average():
    # Work in real formal Taylor parameter x: first-average error at order
    # two is half the commutator, independent of a derivative estimate.
    fields=[mr(((a,b),(b,c))) for a,b,c in [(0,1,0),(2,0,-1),(2,1,-3),(0,0,1)]]
    def madd(*ms):
        return [[add(*(m[i][j] for m in ms)) for j in (0,1)] for i in (0,1)]
    def msc(a,x):
        return [[sc(u,x) for u in row] for row in a]
    ct=0
    for a,b in product(fields,repeat=2):
        h=madd(a,b)
        time_m2=madd(msc(pm(a,a),F(1,2)),pm(b,a),msc(pm(b,b),F(1,2)))
        single_m2=msc(pm(h,h),F(1,2))
        assert madd(time_m2,msc(single_m2,-1))==msc(madd(pm(b,a),msc(pm(a,b),-1)),F(1,2))
        ct+=1
    assert ct==16
    return ct


if __name__=="__main__":
    print("exact residual entries, Fourier terms, FTC intervals, stability, near resonances:",
          *identities())
    print("time-ordered first-average comparisons:",first_average())
    print("PASS")
