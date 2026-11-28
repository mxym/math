"""Exact replay for the bounded-edge high-girth inverse improvement."""
from fractions import Fraction as F
from verify_factor_high_girth_positive_inverse import (
    diag_inv, edge_indices, ldl, mat, random_A, setedge, sol,
)
if not __debug__:
    raise RuntimeError("Run without -O.")


def make_cores(A,k,ell):
    n=len(A)
    ed=edge_indices(A)
    idx=[[j for j,w in enumerate(A[i]) if w and j!=i] for i in range(n)]
    # The directly assembled Schur core and independent physical springs.
    B=mat(n*k)
    M=mat(n*k+n*(k-1)+len(ed)*(ell-1))
    q=n*k

    def spring(u,v,w,sgn):
        M[u][u]+=w
        M[v][v]+=w
        setedge(M,u,v,-sgn*w)

    for i in range(n):
        for a in range(k):
            x=i*k+a
            B[x][x]=F(1,ell)
            M[x][x]=F(1,ell)
        for a in range(k-1):
            u=i*k+a
            v=u+1
            B[u][u]+=1
            B[v][v]+=1
            setedge(B,u,v,-1)
            spring(u,q,F(2),1)
            spring(q,v,F(2),1)
            q+=1
    for i,j in ed:
        u=i*k+idx[i].index(j)
        v=j*k+idx[j].index(i)
        w=k*abs(A[i][j])
        setedge(B,u,v,k*A[i][j]/ell)
        M[u][u]-=w/ell
        M[v][v]-=w/ell
        row=[u]+list(range(q,q+ell-1))+[v]
        q+=ell-1
        for a,(s,t) in enumerate(zip(row,row[1:])):
            spring(s,t,w,(-1 if A[i][j]>0 else 1) if a==0 else 1)
    assert q==len(M)
    return B,M


def exact_checks():
    tests=0
    for n in (2,3,4):
        for ell in (2,4,6):
            # These smaller samples are strictly diagonally dominant.
            A=random_A(n,3)
            B,M=make_cores(A,3,ell)
            ldl(B)
            ldl(M)
            assert max(sum(map(abs,row)) for row in M)<=64
            assert all(abs(M[i][j])>=F(1,16)
                       for i,j in edge_indices(M))
            for p in (0,n*3//2,n*3-1):
                rhs=[F(int(j==p)) for j in range(len(M))]
                assert sol(M,rhs)[:len(B)]==sol(B,rhs[:len(B)])
                tests+=1
    return tests


def analytic_scale_check():
    # Replicate b from the proof, never build its exponentially large cap.
    C,k=11,5
    cases=0
    for T,n in ((3,4),(4,5),(6,6),(7,3),(13,4),(21,4),(40,5)):
        d=F(24,25*(T+2))
        la=F(1,(T+2)**2)
        top=max(F(C),2*C*C/la,40*k*C*C/(d*la**2))
        big=max(k*k*(C+top),F(2*k,d),1/la,16+2*n)
        ell=2*((big.numerator+2*big.denominator-1)//(2*big.denominator))
        bound=8*ell*max(8*ell/la,16*ell**2)
        r=0
        while F(3,2)*F(3,5)**(r+1)>min(F(1,2*bound),d/(8*k*bound**2)):
            r+=1
        assert r<ell and bound<=128*ell**3 and ell*d/(2*k)>=1
        A=random_A(n,k)
        B=mat(n*k)
        idx=[[j for j,w in enumerate(A[i]) if w and j!=i] for i in range(n)]
        for i in range(n):
            for a in range(k):
                x=i*k+a
                B[x][x]+=F(1,ell)
            for a in range(k-1):
                x=i*k+a
                B[x][x]+=1
                B[x+1][x+1]+=1
                setedge(B,x,x+1,-1)
        for i,j in edge_indices(A):
            u=i*k+idx[i].index(j)
            v=j*k+idx[j].index(i)
            setedge(B,u,v,k*A[i][j]/ell)
        assert abs(diag_inv(B,0)-ell*diag_inv(A,0)/k)<=ell*d/(4*k)
        cases+=1
    return cases


if __name__ == "__main__":
    print("exact fixed-weight Schur columns:",exact_checks())
    print("large-scale marked gap and bounds:",analytic_scale_check())
    print("PASS bounded-entry high-girth inverse")
