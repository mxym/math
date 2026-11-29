from fractions import Fraction as Q
from itertools import product


def phi(p, j):
    return (p-1)*p**(j-1)


def ceil(n):
    return -(-n.numerator // n.denominator)


def j_boundary(p, a, ell, e):
    # Inversion by walking from small to large distance, one slope change
    # at each distinct cyclotomic radius. No floating-point comparisons.
    x=y=Q(0)
    slope=p**a
    b=a
    for j in range(a,0,-1):
        z=Q(e,phi(p,j))
        end=y+slope*(z-x)
        if ell <= end:
            return x+(ell-y)/slope,b
        x,y=z,end
        slope-=phi(p,j)
        b-=1
    assert slope==1 and b==0
    return x+(ell-y),0


def counts_formula(p, q, ell, a, e, depths):
    rad,b=j_boundary(p,a,ell,e)
    eligible=max((j for j in range(1,a+1) if depths(j) is None or depths(j)>=rad),default=0)
    return q**(ell-ceil(rad))*p**max(0,eligible-b)


def power(u,k,one,times):
    ans=one
    while k:
        if k&1:
            ans=times(ans,u)
        k>>=1
        if k:
            u=times(u,u)
    return ans


def scan(principals, p, A, one, times):
    # Compute each p-step on the actual residue rings, trimming only when
    # the powering is already one. Counts persist thereafter.
    counts=[0]*A
    for x in principals:
        for j in range(A):
            x=power(x,p,one,times)
            if x==one:
                for k in range(j,A):
                    counts[k]+=1
                break
    return counts


def quadratic_ring(p, ell, const, lin, unramified=False):
    q0=p**(ell if unramified else (ell+1)//2)
    q1=p**(ell if unramified else ell//2)
    def times(x,y):
        a,b=x;c,d=y
        return ((a*c+const*b*d)%q0,(a*d+b*c+lin*b*d)%q1)
    b_digits=range(0,q1,p) if unramified else range(q1)
    return product(range(1,q0,p),b_digits),(1,0),times


def fpoly_mul(p,ell):
    q=p**ell
    def times(x,y):
        out=[0]*ell
        for i in range(ell):
            u=x%p;x//=p
            if not u:
                continue
            y1=y
            for j in range(ell-i):
                out[i+j]=(out[i+j]+u*(y1%p))%p
                y1//=p
        return sum(v*p**i for i,v in enumerate(out))%q
    return times


def unramified():
    n=0
    for p,L,A in [(2,12,6),(3,8,5),(5,6,4)]:
        for ell in range(1,L+1):
            mod=p**ell
            r=range(1,mod,p)
            mixed=scan(r,p,A,1,lambda x,y:x*y%mod)
            equal=scan(r,p,A,1,fpoly_mul(p,ell))
            for a in range(1,A+1):
                expected_mixed=(2*p**a if ell>a+1 else p**(ell-1)) if p==2 else p**min(a,ell-1)
                assert mixed[a-1]==expected_mixed
                assert equal[a-1]==p**(ell-(ell+p**a-1)//p**a)
                n+=1
    for ell in range(1,8):
        vals=scan(quadratic_ring(2,ell,-1,-1,True)[0],2,6,(1,0),
                  quadratic_ring(2,ell,-1,-1,True)[2])
        for a in range(1,7):
            assert vals[a-1]==counts_formula(2,4,ell,a,1,
                     lambda j: None if j==1 else Q(1,phi(2,j)))
            n+=1
    return n


def quadratic_examples():
    n=0
    out={}
    # K d1,d2, with each deeper root lying at the subunit radius.
    for label,p,c,l,d1,d2,L in [
        ('sqrt(-2)',2,-2,0,None,Q(3,2),12),
        ('sqrt(2)',2,2,0,None,Q(3,2),12),
        ('sqrt(3)',2,2,-2,None,Q(2),12),
        ('i',2,-2,-2,None,None,12),
        ('zeta3',3,-3,-3,None,Q(1,3),9),
    ]:
        def dep(j):
            return d1 if j==1 else d2 if j==2 else Q(2,phi(p,j))
        prof={}
        for ell in range(1,L+1):
            obs=scan(quadratic_ring(p,ell,c,l)[0],p,6,(1,0),
                     quadratic_ring(p,ell,c,l)[2])
            for a in range(1,7):
                assert obs[a-1]==counts_formula(p,p,ell,a,2,dep)
                prof[a,ell]=obs[a-1]
                n+=1
        out[label]=prof
    for (a,ell),v in out['sqrt(-2)'].items():
        factor=2 if a>=2 and ell==2*a+2 else 1
        assert out['sqrt(3)'][a,ell]==factor*v
        assert out['sqrt(2)'][a,ell]==v
    return n,tuple(out[x][2,6] for x in ('sqrt(-2)','sqrt(2)','sqrt(3)','i'))


def symbolic_all_prime_windows():
    n=0
    for p in (2,3,5,7,11,17,41):
        e=p*(p-1)
        for a in range(2,9):
            for ell in set(range(1,4)) | set(range(a*e-3,a*e+p+5)) | {2*a*e+1}:
                def lu(j):
                    return None if j==1 else Q(e,phi(p,j))
                A=counts_formula(p,p,ell,a,e,lambda j: Q(p-1)+Q(1,p) if j==2 else lu(j))
                B=counts_formula(p,p,ell,a,e,lambda j: Q(p) if j==2 else lu(j))
                assert B==A*(p if a*e+2<=ell<=a*e+p else 1)
                n+=1
    return n


print("unramified/split exact power-kernel comparisons:",unramified())
print("quadratic ramified exact checks and 2^2-kernel counts at length six:",quadratic_examples())
print("exact rational all-prime transient-window checks:",symbolic_all_prime_windows())
