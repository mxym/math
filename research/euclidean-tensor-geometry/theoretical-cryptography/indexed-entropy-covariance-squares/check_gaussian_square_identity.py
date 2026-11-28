"""Compare direct conditional covariances with the expanded Gaussian Gram identity."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random


def det(M):
    A=[list(map(Q,r)) for r in M]
    p=Q(1)
    for j in range(len(A)):
        hit=next((i for i in range(j,len(A)) if A[i][j]),-1)
        if hit<0:
            return Q(0)
        if hit!=j:
            A[hit],A[j]=A[j],A[hit]
            p=-p
        h=A[j][j]
        p*=h
        for i in range(j+1,len(A)):
            if A[i][j]:
                z=A[i][j]/h
                A[i][j:]=[x-z*y for x,y in zip(A[i][j:],A[j][j:])]
    return p


def direct(rows, specs, condition):
    """Weighted conditional covariance from raw first and second moments."""
    groups=defaultdict(list)
    for w,r in rows:
        groups[condition(r)].append((w,tuple(f(r) for f in specs)))
    s=len(specs)
    A=[[Q(0) for _ in range(s)] for _ in range(s)]
    for G in groups.values():
        P=sum(w for w,r in G)
        U=[sum(w*r[i] for w,r in G) for i in range(s)]
        for i in range(s):
            for j in range(i,s):
                A[i][j]+=sum(w*r[i]*r[j] for w,r in G)-U[i]*U[j]/P
                A[j][i]=A[i][j]
    return A


def check():
    rr=Random(1579)
    combined=independent=dep=conditional=0
    zf=(lambda r:r[3],lambda r:r[4])
    af=lambda r:r[1]
    bf=lambda r:r[2]
    for t in range(48):
        C=rr.randint(2,5)
        aw=[[rr.randint(1,5) for _ in range(3)] for _ in range(2)]
        bw=[[rr.randint(1,5) for _ in range(3)] for _ in range(2)]
        cells=list(product(range(2),range(3),range(3),range(3)))
        R=[]
        for c,a,b,j in cells:
            z1=a*a+b+C*a*b+(j==1)
            z2=2*b*b+a-C*a*b+(j==2)
            wt=(c+1)*aw[c][a]*bw[c][b] if t%2==0 else rr.randint(1,20)
            R.append((wt,(c,a,b,z1,z2)))
        tot=sum(w for w,r in R)
        R=[(Q(w,tot),r) for w,r in R]
        cf=lambda r:r[0]
        V=det(direct(R,zf+(af,),lambda r:(r[0],r[2])))
        W=det(direct(R,zf+(bf,),lambda r:(r[0],r[1])))
        F=det(direct(R,zf,lambda r:r[:3]))
        J=det(direct(R,zf+(af,bf),cf))
        # Coordinates 1_{c=0,a=1}, 1_{c=1,a=1}, a 1_{c=1}
        # complement the single centered linear coordinate a globally.
        extra=lambda k: (
          lambda r:int(r[0]==0 and r[k]==1),
          lambda r:int(r[0]==1 and r[k]==1),
          lambda r:r[k]*int(r[0]==1),
        )
        a0=(af,);b0=(bf,);a1=extra(1);b1=extra(2)
        G=lambda funcs:det(direct(R,funcs,cf))
        base=zf+a0+b0;both=base+a1+b1
        assert min(V,W,F,J,G(both))>0
        Pl=(G(both)/G(a0+a1+b0+b1))/F
        Part=G(base+a1)*G(base+b1)/(G(both)*G(base))
        Corr=G(a0+a1)*G(b0+b1)/G(a0+a1+b0+b1)
        assert Pl>=1 and Part>=1 and Corr>=1
        assert V*W/(J*F)==Pl*Part/Corr
        assert V==G(zf+a0+b0+b1)/G(b0+b1)
        assert W==G(zf+b0+a0+a1)/G(a0+a1)
        if t%2==0:
            assert Corr==1 and V*W>=J*F
            independent+=1
        else:
            assert Corr>1
            dep+=1
        conditional+=int(Part>1)
        combined+=1
    return combined,independent,dep,conditional


if __name__=="__main__":
    print("Gram panels / independent / dependent / positive partial defect:",*check())
