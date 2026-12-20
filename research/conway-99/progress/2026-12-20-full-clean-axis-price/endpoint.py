"""Exact necessary endpoint sieve, n=1641 and V>0. Standard library."""
from collections import Counter
def scan():
    n=1641
    rows0,rows1=Counter(),Counter()
    for g in range(49,61):
        delta=n+9*g-2079
        B=9*(2*n-2772-8*g)
        iso=max(i for i in range(100) if 3*i-2*(i//2)<=g)
        for v in range(6,(B-2*delta)//14+1):
            U=delta+v
            for X in range(max(0,99-(3*delta+4*v)//3),100):
                y=99-X
                sig3=3*delta+4*v-3*y
                if sig3 in (0,1,2,3) and v < (18,19,17,15)[sig3]:
                    continue
                E=max(0,12*y-12*v-8*delta,8*y-12*v-4*delta)
                Z=min(delta,v+3*sig3//4)
                H0=B-12*v-2*U-(9*E+19*max(0,E-8*Z)+55)//56
                H1=min(H0,(42*B-168*delta-615*v+94*sig3)//42)
                for j in range(min(iso,2*U//9,X,sig3//18)+1):
                    for k in range(min(iso-j,X-j,(sig3-18*j)//2)+1):
                        for ell in range(min(2*g//3-j-k,X-j-k,(sig3-18*j-2*k)//6)+1):
                            raw=14*X-6*j-5*k-3*ell
                            if raw-4*X-2*iso>H0:
                                continue
                            for i in range(j+k,min(iso,X-ell)+1):
                                for s in range(ell,min(X-i,(2*g-4*i)//3)+1):
                                    if 7*i+5*s-3*((i+s-j)//2)>99:
                                        continue
                                    H=raw-6*i-4*s
                                    if H<=H0:
                                        rows0[g,v]+=1
                                    if H<=H1:
                                        rows1[g,v]+=1
    return rows0,rows1

if __name__=='__main__':
    _,after=scan()
    assert len(after)==118 and sum(after.values())==68558
    assert sorted({g for g,v in after})==list(range(50,59))
    assert [min(v for h,v in after if h==g) for g in range(50,59)]==[51,37,32,28,24,19,15,10,6]
    assert [after[58,v] for v in (6,7,8)]==[2,2,0]
    for g in range(50,59):
        vv=[v for h,v in after if h==g]
        print(g,min(vv),max(vv),len(vv),sum(after[g,v] for v in vv))
    print(len(after),sum(after.values()))
