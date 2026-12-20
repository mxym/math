"""Exhaust the V=0 case at n=1641 with the joint mark/zero price."""
N=1641
def rows():
    for g in range(49,61):  # U>=0 and B-2U>=0
        U=N+9*g-2079
        B=9*(2*N-2772-8*g)
        cap=B-2*U
        iso=max(i for i in range(100) if 3*i-2*(i//2)<=g)
        for sigma in range(max(3,U-99),U+1):
            y=U-sigma
            X=99-y
            E=max(0,12*y-8*U,8*y-4*U)
            Z=min(U,3*sigma//2)
            Hcap56=56*cap-9*E-19*max(0,E-8*Z)
            for j in range(min(iso,2*U//9,X,sigma//6)+1):
                for k in range(min(iso-j,X-j,(3*sigma-18*j)//2)+1):
                    for ell in range(min(2*g//3-j-k,X-j-k,(3*sigma-18*j-2*k)//6)+1):
                        raw=14*X-6*j-5*k-3*ell
                        if 56*(raw-4*X-2*iso)>Hcap56:
                            continue
                        for i in range(j+k,min(iso,X-ell)+1):
                            for s in range(ell,min(X-i,(2*g-4*i)//3)+1):
                                if 7*i+5*s-3*((i+s-j)//2)>99:
                                    continue
                                H=raw-6*i-4*s
                                if 56*H<=Hcap56:
                                    yield g,U,B,sigma,X,j,k,ell,i,s,H,7*(H+4*U-B)-47*sigma
if __name__=='__main__':
    survivors=list(rows())
    assert len(survivors)==10 and all(x[0]==59 for x in survivors)
    assert [x[-1] for x in survivors]==[85,108,94,101,73,59,24,110,75,126]
    for x in survivors:print(x)
    assert min(x[-1] for x in survivors)>0
    print('V=0 at n=1641: no row')
