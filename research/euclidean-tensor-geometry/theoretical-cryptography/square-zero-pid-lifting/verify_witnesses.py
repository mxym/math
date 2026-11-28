"""Exact integer lifting witnesses, with independent matrix evaluation."""
from itertools import product
from math import isqrt, lcm
from random import Random


def zeros(n): return [[0]*n for _ in range(n)]


def mul(A,B):
    n=len(A); C=zeros(n)
    for i,row in enumerate(A):
        for k,a in enumerate(row):
            if a:
                for j,b in enumerate(B[k]):
                    if b:
                        C[i][j]+=a*b
    return C


def unit(n): return [[int(i==j) for j in range(n)] for i in range(n)]


def power(A,k):
    P=unit(len(A))
    while k:
        if k&1: P=mul(P,A)
        k//=2
        if k: A=mul(A,A)
    return P


def target(d,s):
    r=len(d); N=zeros(2*r+s)
    for i,w in enumerate(d): N[i][r+s+i]=w
    return N


def evaluate(B,u,v):
    C=mul(B,B); n=len(B)
    return [[C[i][j]-u*B[i][j]-(v if i==j else 0) for j in range(n)]
            for i in range(n)]


def split(u,v):
    delta=u*u+4*v
    if delta<0: return None
    t=isqrt(delta)
    if t*t!=delta: return None
    assert (u+t)%2==0
    return ((u+t)//2,(u-t)//2)


def find_quadratic(u,v,d,s):
    r=len(d); n=2*r+s
    B=zeros(n); roots=split(u,v)
    Q=lcm(*(d[j+1]//d[j] for j in range(0,r-1,2)),1)
    if roots is None:
        if r%2 or s%2: return None
        allowed=[c for c in range(Q) if (c*c-u*c-v)%Q==0]
        if not allowed: return None
        c=allowed[0]
        for j in range(r,r+s,2):
            B[j][j+1]=v
            B[j+1][j]=1
            B[j+1][j+1]=u
    else:
        a,b=roots
        if r%2 and not s and (a==b or d[-1]%(a-b)): return None
        c=a
        for j in range(r,r+s): B[j][j]=a
    for j in range(0,r-1,2):
        k=r+s+j; q=d[j+1]//d[j]
        t=v+u*c-c*c
        assert t%q==0
        B[j][j]=B[k][k]=c
        B[j+1][j+1]=B[k+1][k+1]=u-c
        B[j][j+1]=1; B[k][k+1]=q
        B[j+1][j]=t; B[k+1][k]=t//q
        B[j+1][k]=d[j]
    if r%2:
        assert roots is not None
        i=r-1; j=n-1
        B[i][i]=B[j][j]=a
        if s:
            B[r][r]=b; B[i][r]=1; B[r][j]=d[-1]
        else:
            B[i][j]=d[-1]//(a-b)
    return B


def nil_witness(k,d,s):
    r=len(d)
    B=zeros(2*r+s)
    extra=0
    for j in range(0,r,k):
        group=d[j:j+k]; h=len(group)
        ix=list(range(j,j+h))+list(range(r+extra,r+extra+k-h))
        ix+=list(range(r+s+j,r+s+j+h))
        extra+=k-h
        for i,(a,b) in enumerate(zip(ix,ix[1:]),1):
            w=1
            if i==h: w=group[0]
            if i>k: w=group[i-k]//group[i-k-1]
            B[a][b]=w
    return B


def partitions(n,first=1):
    if n==0:
        yield ()
        return
    for t in range(first,n+1):
        for rest in partitions(n-t,t): yield (t,)+rest


def main():
    rnd=Random(9264)
    cases=pos=irr_pos=irr_no=0
    for r,s in product(range(8),range(5)):
        for _ in range(40):
            d=[]; t=rnd.randint(1,5)
            for i in range(r):
                t*=rnd.randint(1,5)
                d.append(t)
            u=rnd.randint(-9,9); v=rnd.randint(-18,18)
            B=find_quadratic(u,v,d,s)
            roots=split(u,v)
            if roots is None:
                possible=(not r%2 and not s%2 and
                          all(any((c*c-u*c-v)%q==0 for c in range(q))
                              for q in (d[j+1]//d[j] for j in range(0,r-1,2))))
                irr_pos+=int(possible); irr_no+=int(not possible)
            else:
                a,b=roots
                possible=not r%2 or s>0 or bool(a!=b and d[-1]%(a-b)==0)
            assert possible==(B is not None)
            if B is not None:
                assert evaluate(B,u,v)==target(d,s)
                pos+=1
            cases+=1
    assert find_quadratic(0,-1,[1,2],0) is not None
    assert find_quadratic(0,-1,[1,3],0) is None
    assert find_quadratic(0,-1,[1,4],0) is None
    assert find_quadratic(0,9,[1,2,6],0) is not None
    assert find_quadratic(0,9,[1,1,2],0) is None
    ncases=0
    for n,k in product(range(13),range(2,11)):
        achievable=set()
        for part in partitions(n):
            lengths=[len(range(j,z,k)) for z in part for j in range(min(z,k))]
            if all(y<=2 for y in lengths): achievable.add(lengths.count(2))
        for r in range(n//2+1):
            s=n-2*r
            admissible=(s>=k*((r+k-1)//k)-r)
            assert admissible==(r in achievable)
            if admissible:
                d=[]; v=rnd.randint(1,10)
                for j in range(r):
                    v*=rnd.randint(1,12)
                    d.append(v)
                assert power(nil_witness(k,d,s),k)==target(d,s)
                ncases+=1
    print(f"quadratic integer cases/witnesses/irreducible yes/no: {cases}/{pos}/{irr_pos}/{irr_no}")
    print(f"field partitions and weighted nilpotent lifts: {ncases}")


if __name__=="__main__":
    main()
