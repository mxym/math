#!/usr/bin/env python3
"""Integer necessary conditions for a non-singleton four-cut. Python 3.8+."""
from functools import lru_cache
from itertools import combinations
from sys import argv


def cb2(x):
    return x*(x-1)//2


def pair_min(a,h):
    # minimum sum of binom(d,2) with a nonnegative degrees summing to h
    k,j=divmod(h,a)
    return a*cb2(k)+j*k


@lru_cache(None)
def edge_options(p,n,kp,kn,tp,tn,low):
    # C has p+n sites, kp+kn=4 roots, tp/tn edges within each root color.
    for count,ground in ((p,n+kn),(n,p+kp)):
        if ground<4 or (ground<=5 and count>1) or (ground==6 and count>3) or (ground==7 and count>7):
            return ()
    def contacts(size,roots,edges):
        return min(size*roots,size+2*cb2(roots)-edges)
    lo=max(0,4*p-contacts(p,kn,tn),4*n-contacts(n,kp,tp))
    ans=[]
    for x in range(lo,p*n+1):
        r=pair_min(p,x); c=pair_min(n,x)
        if r>2*cb2(n) or c>2*cb2(p): continue
        if low and (2*r+x>9*n or 2*c+x>9*p): continue
        ans.append(x)
    return tuple(ans)


def signed_block_minor(p,n,P,N,l,h):
    # Remove within-color edges from the compression of 3I-A+J/9 on the four classes.
    x=9*p*n-l*l; y=9*P*N-h*h
    u=p*n*(3*(p+n)+2*l); v=P*N*(3*(P+N)+2*h)
    return x>=0 and 9*y+v>=0 and 9*x*y+u*y+v*x>=0


def compressed_projectors(s,e,t):
    # s are class sizes, e interior UNoriented edges, t the three pairwise edge counts.
    for a,b,c in ((-9,27,1),(11,44,-2)):
        d=[2*a*j+b*i+c*i*i for i,j in zip(s,e)]
        X,Y,Z=[a*z+c*s[i]*s[j] for (i,j),z in zip(combinations(range(3),2),t)]
        U,V,W=d
        if min(U,V,W,U*V-X*X,U*W-Y*Y,V*W-Z*Z,
               U*V*W+2*X*Y*Z-U*Z*Z-V*Y*Y-W*X*X)<0:
            return False
    return True


def fine(r,m,n,k,q,l,h):
    # m,n are full component sizes; k is the TOTAL unoriented edge count on K.
    # l,h are opposite-color edges internal to C,D.
    oo=l+h-(2*(m+n)-8-q)
    assert oo>=0
    lo=max(0,(r*(r-22)+10)//11); hi=(2*r*r-9*r)//36
    for sameC in range(oo+1):
        sameD=oo-sameC
        e=l+sameC;f=h+sameD
        if 2*e>3*m or 2*(n*n*e+m*m*f)>3*m*n*(m+n): continue
        sigC=4*m-2*(l-sameC);sigD=4*n-2*(h-sameD)
        for shore in range(lo,hi+1):
            total=4*r+4*shore-e-f-k
            if total>56-2*k:continue
            for g in range(max(0,sigC),min(total-sigD,m+12-k,14*m-2*e)+1):
                z=total-g
                if min(z,z-sigD,n+12-k-z,14*n-2*f-z)<0:continue
                if (g-sigC)%2 or (z-sigD)%2:continue
                if compressed_projectors((m,n,4),(e,f,k),(0,g,z)):
                    return True
    return False


def patterns():
    result=set()
    for kp in range(3):
        for mask in range(64):
            edge=[ij for bit,ij in enumerate(combinations(range(4),2)) if (mask>>bit)&1]
            A=[[int(tuple(sorted((i,j))) in edge) for j in range(4)] for i in range(4)]
            if any(sum(A[i][a]*A[a][j] for a in range(4))>2-A[i][j] for i in range(4) for j in range(i)):
                continue
            tp=sum(j<kp for i,j in edge);tn=sum(i>=kp for i,j in edge)
            result.add((kp,tp,tn,len(edge)))
    return sorted(result)


def scan(r):
    hits=set()
    for kp,tp,tn,k in patterns():
        kn=4-kp;q=2*(tp+tn)-k
        for p in range(1,r-kp):
            for n in range(1,r-kn):
                P,N=r-kp-p,r-kn-n
                m,M=p+n,P+N
                L=edge_options(p,n,kp,kn,tp,tn,True)
                if not L:continue
                H=edge_options(P,N,kp,kn,tp,tn,False)
                target=2*(m+M)-8-q
                for l in L:
                    for h in H:
                        if l+h<target or 2*(M*M*l+m*m*h)>3*m*M*(m+M):continue
                        if not signed_block_minor(p,n,P,N,l,h):continue
                        if fine(r,m,M,k,q,l,h):
                            hits.add((r,kp,tp,tn,k,p,n,P,N,l,h))
    return sorted(hits)


if __name__=='__main__':
    lo,hi=map(int,argv[1:]) if len(argv)>1 else (1,49)
    expected=(12,2,1,1,2,5,5,5,5,15,15)
    found=[]
    for r in range(lo,hi+1):
        found.extend(scan(r))
    assert found==([expected] if lo<=12<=hi else []), found
    print('r=',(lo,hi),'surviving coarse tuples=',found)
