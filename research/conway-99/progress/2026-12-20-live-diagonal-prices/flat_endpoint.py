"""Flat V-free support cannot occur at n=1641. Standard library, integer only."""
def lower_H(g, U, sigma):
    X = 99-U+sigma
    iso = max(i for i in range(100) if 3*i-2*(i//2)<=g)
    best = None
    for j in range(min(iso,2*U//9)+1):
        for k in range(iso-j+1):
            for ell in range(2*g//3-j-k+1):
                if 18*j+2*k+6*ell>3*sigma or X<j+k+ell:
                    continue
                raw = 14*X-6*j-5*k-3*ell
                for i in range(j+k,min(iso,X-ell)+1):
                    for s in range(ell,min(X-i,(2*g-4*i)//3)+1):
                        if 7*i+5*s-3*((i+s-j)//2)>99:
                            continue
                        H=raw-6*i-4*s
                        if best is None or H<best:
                            best=H
    return best

if __name__=='__main__':
    n=1641
    for g in range(1,100):
        U=n+9*g-2079
        if not 0<=U<=99:
            continue
        B=9*(2*n-2772-8*g)
        gaps=[]
        for sigma in range(U//2+1):
            H=lower_H(g,U,sigma)
            if H is None:
                continue
            cap=B-4*U+4*sigma
            assert H>cap, (g,U,sigma,H,cap)
            gaps.append(H-cap)
        print(g,U,len(gaps),min(gaps) if gaps else 'vacuous')
