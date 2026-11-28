"""Exact modular recovery on small algebraic examples, including huge degrees."""
from fractions import Fraction as Q
from random import Random

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def mul(x,y): return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def reduce(x,p):
    return tuple(q.numerator*pow(q.denominator,-1,p)%p for q in map(Q,x))
def gm(x,y,p): return tuple(t%p for t in mul(x,y))
def av(x,p):
    k=(x[0]**2-2*x[1]**2)%p
    return None if not k else (x[0]*pow(k,-1,p)%p,-x[1]*pow(k,-1,p)%p)
def pw(x,k):
    y=(1,0)
    for _ in range(k): y=mul(y,x)
    return y

def solve(A,b,p):
    """View the matrix over F_p[t]/(t^2-2) as an F_p-linear map."""
    H=[]
    for r,z in zip(A,b):
        H.append([a for x,y in r for a in (x,2*y%p)]+[z[0]])
        H.append([a for x,y in r for a in (y,x)]+[z[1]])
    n=len(H)
    for j in range(n):
        i=next((i for i in range(j,n) if H[i][j]),None)
        if i is None: return None
        H[j],H[i]=H[i],H[j]
        R=H[j]; inv=pow(R[j],-1,p)
        for i in range(j+1,n):
            S=H[i]
            if S[j]:
                c=S[j]*inv%p
                S[j]=0
                for k in range(j+1,n+1): S[k]=(S[k]-c*R[k])%p
    v=[0]*n
    for j in range(n-1,-1,-1):
        R=H[j]
        v[j]=(R[-1]-sum(R[i]*v[i] for i in range(j+1,n)))*pow(R[j],-1,p)%p
    return list(zip(v[::2],v[1::2]))

def recover(p,lib,factors):
    # Inputs are positive in the +sqrt(2) embedding; inverse monomial
    # factors are never expanded in a dense coefficient array.
    pol={0:(1,0)}; want={}
    for a,q,m in factors:
        new={}
        for x,c in pol.items():
            for j in range(m):
                xj=x+j*a
                new[xj]=add(new.get(xj,(0,0)),mul(c,pw(q,j)))
        pol=new
        u=(a,q); v=(m*a,pw(q,m))
        want[u]=want.get(u,0)-1
        want[v]=want.get(v,0)+1
    N=len(pol)
    E=sorted({a+b for a in pol for b in pol}-{0})
    U=sorted({pw(q,j) for q in lib for j in range(1,N+1)})
    dic=[(s,w) for s in E for w in U]
    assert set(want)<=set(dic)
    reduced=[(s,reduce(w,p)) for s,w in dic]
    obs=[(s,reduce(w,p)) for s,w in pol.items()]
    rng=Random(2341+len(dic)+p%10000)

    def panel(z):
        powers={s:pow(z,s,p) for s in E+[0]}
        terms=[(x*powers[s]%p,y*powers[s]%p) for s,(x,y) in reduced]
        units=[av(((1-x)%p,(-y)%p),p) for x,y in terms]
        if None in units:return None
        row=[]
        for (s,_),(x,y),w in zip(reduced,terms,units):
            row.append(gm((s*x%p,s*y%p),w,p))
        V=[(s,x*powers[s]%p,y*powers[s]%p) for s,(x,y) in obs]
        v=(sum(x for s,x,y in V)%p,sum(y for s,x,y in V)%p)
        iv=av(v,p)
        if iv is None:return None
        return row,gm((sum(-s*x for s,x,y in V)%p,sum(-s*y for s,x,y in V)%p),iv,p)
    missed=0
    for _ in range(20):
        mat=[]; rhs=[]
        while len(mat)<len(dic):
            rr=panel(rng.randrange(1,p))
            if rr:
                r,b=rr; mat.append(r); rhs.append(b)
        sol=solve(mat,rhs,p)
        if sol is None:
            missed+=1
            continue
        assert sol==[(want.get(k,0)%p,0) for k in dic]
        return len(dic),sum(v!=0 for v in want.values()),missed
    raise AssertionError("no invertible finite test panel")

A=(Q(1,3),Q(1,3)); B=(Q(1,2),0); C=(0,Q(1,2))
# First tests use split and nonsplit small finite algebras; the last has
# 101-bit positions, but sparse storage has only four possible exponents.
assert pow(2,(1009-1)//2,1009)==1 and pow(2,(1013-1)//2,1013)==1012
checks=[recover(1009,[B,C],[(1,C,2),(3,B,2)]),
        recover(1013,[A,pw(A,2)],[(2,A,2),(4,pw(A,2),2)]),
        recover(2**127-1,[A],[(2**100+5,A,4)])]
# This invertible matrix has no unit entry, so ring scalar pivoting fails.
p=7; e=(4,6); d=(4,1)
assert gm(e,e,p)==e and gm(d,d,p)==d and gm(e,d,p)==(0,0)
assert av(e,p) is None and av(d,p) is None
assert solve([[e,d],[d,e]],[(1,0),(0,1)],p)==[tuple(v%p for v in add(e,gm(d,(0,1),p))),tuple(v%p for v in add(d,gm(e,(0,1),p)))]
# Over the nonreduced quotient at 2, 1+t is also invertible.
p=2
assert solve([[(1,1)]],[(1,0)],p)==[(1,1)]
print("algebraic panels / listed columns / nonzero net atoms / singular retries:",len(checks),sum(x[0] for x in checks),sum(x[1] for x in checks),sum(x[2] for x in checks))
print("split no-unit-entry matrix / nonreduced ring:",1,1)

# Sum disjoint conjugate columns in the base field, as the main algorithm
# does when individual odds need not belong to the observation field.
def lifted_orbit_sample(a,p):
    q=(3,1); qc=(3,-1)
    poly={}
    for i in range(4):
        for j in range(4):
            x=(i+j)*a
            poly[x]=add(poly.get(x,(0,0)),mul(pw(q,i),pw(qc,j)))
    assert all(y==0 for x,y in poly.values())
    dic=[(j*a,(pw(q,k),pw(qc,k))) for j,k in [(1,1),(4,4),(2,2),(3,1),(1,4),(2,1)]]
    target=[-1,1,0,0,0,0]
    rng=Random(393)
    fail=0
    for tr in range(20):
        Mat=[]; rhs=[]
        while len(Mat)<len(dic):
            z=rng.randrange(1,p)
            row=[]
            try:
                for s,weights in dic:
                    zpow=pow(z,s,p)
                    # D=norm(1−wZ^s), written in the rational base field.
                    t=add(*weights)[0]; n=mul(*weights)[0]
                    D=(1-t*zpow+n*zpow*zpow)%p
                    row.append(((s*t*zpow-2*s*n*zpow*zpow)*pow(D,-1,p)%p,0))
                aa=[(s,c[0]*pow(z,s,p)%p) for s,c in poly.items()]
                g=sum(b for s,b in aa)%p
                r=sum(-s*b for s,b in aa)*pow(g,-1,p)%p
            except ValueError:continue
            Mat.append(row);rhs.append((r,0))
        ans=solve(Mat,rhs,p)
        if ans is None:
            fail+=1; continue
        assert ans==[(x%p,0) for x in target]
        return fail
    raise AssertionError("no orbit panel")
orbits=[lifted_orbit_sample(a,p) for a,p in [(7,1013),(2**100+5,2**127-1)]]
print("base-field orbit panels / signed nonzero entries / singular retries:",len(orbits),4,sum(orbits))
