#!/usr/bin/env python3
"""Exact toy tests of the compact primitive cyclotomic scalar frame."""
from itertools import product
from math import gcd, isqrt, prod


def tr(A):
    return list(map(list, zip(*A)))


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def gram(A):
    return [[dot(u,v) for v in A] for u in A]


def tensor(A,B):
    return [[a*b for a in ar for b in br] for ar in A for br in B]


def block(A,r):
    w=len(A[0])
    return [[0]*(i*w)+row+[0]*((r-1-i)*w) for i in range(r) for row in A]


def rank(A,p):
    A=[[x%p for x in row] for row in A]
    i=0
    for j in range(len(A[0])):
        t=next((t for t in range(i,len(A)) if A[t][j]),None)
        if t is None:
            continue
        A[t],A[i]=A[i],A[t]
        a=pow(A[i][j],-1,p)
        for u in range(i+1,len(A)):
            b=A[u][j]*a%p
            if b:
                for v in range(j,len(A[u])):
                    A[u][v]=(A[u][v]-b*A[i][v])%p
        i+=1
        if i==len(A):
            break
    return i


def paley(p):
    square={i*i%p for i in range(1,p)}
    c=[0]+[1 if i in square else -1 for i in range(1,p)]
    B=[[c[(i-j)%p] for j in range(p)] for i in range(p)]
    f=[0]+[pow(i,-1,p) for i in range(1,p)]
    C=[[B[f[i]][f[j]] for j in range(p)] for i in range(p)]
    return B,C


def pair(B,C):
    rows=[]
    for u,v in zip(B,C):
        plus=[a+b for a,b in zip(u,v)]
        minus=[a-b for a,b in zip(u,v)]
        assert not any(x%2 for x in plus+minus)
        rows.append([x//2 for x in plus+minus])
    m=len(B[0])
    assert all(row[m]==0 for row in rows)
    return [row[:m]+row[m+1:] for row in rows]


def pchecks():
    checked=0
    cases=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]
    for p in cases:
        B,C=paley(p)
        T=pair(B,C)
        G=[[p*(i==j)-1 for j in range(p)] for i in range(p)]
        assert gram(B)==gram(C)==gram(T)==G
        assert all(sum(a)==0 for a in tr(T))
        assert rank(B,p)==(p+1)//2
        assert rank(T,p)==p-1
        for q in (2,3,5,7):
            if p!=q:
                assert rank(B,q)==rank(T,q)==p-1
        checked+=p*p
    return len(cases),checked


def arrays(primes):
    B,C=[[1]],[[1]]
    G=[[1]]
    for p in primes:
        U,V=paley(p)
        B,C=tensor(B,U),tensor(C,V)
        G=tensor(G,[[p*(i==j)-1 for j in range(p)] for i in range(p)])
    return B,C,G


def keep_rows(primes):
    cols=list(product(*(range(p) for p in primes)))
    keep=[k for k,x in enumerate(cols) if all(j<p-1 for j,p in zip(x,primes))]
    return keep


def prime_factors(n):
    ps=set()
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            ps.add(p)
            n//=p
    if n>1:
        ps.add(n)
    return ps


def test_tensor():
    checked,ranks=0,0
    for primes in [(),(3,),(5,),(3,5),(3,7),(5,7),(3,5,7)]:
        B,C,G=arrays(primes)
        T=pair(B,C)
        assert gram(B)==gram(C)==gram(T)==G
        idx=list(product(*(range(p) for p in primes)))
        position={v:i for i,v in enumerate(idx)}
        for i in range(len(primes)):
            others=[range(p) if j!=i else [0] for j,p in enumerate(primes)]
            for a in product(*others):
                selected=[position[a[:i]+(t,)+a[i+1:]] for t in range(primes[i])]
                assert not any(map(sum,zip(*(T[j] for j in selected))))
        keep=keep_rows(primes)
        Bd=[B[i] for i in keep]
        Td=[T[i] for i in keep]
        n=len(keep)
        for p in {2,3,5,7,11}|set(primes):
            defect=n*(p-3)//(2*(p-1)) if p in primes else 0
            assert rank(Td,p)==n
            assert rank(Bd,p)==n-defect
            ranks+=2
        checked+=len(G)**2
    return checked,ranks


def four_square(n):
    table={}
    for i in range(isqrt(n)+1):
        for j in range(isqrt(n-i*i)+1):
            table[i*i+j*j]=(i,j)
    t=next(t for t in table if n-t in table)
    return (*table[t],*table[n-t])


def quaternion(a,b,c,d):
    return [[a,b,c,d],[-b,a,-d,c],[-c,d,a,-b],[-d,-c,b,a]]


def scaled(B,u):
    Q=quaternion(*four_square(u))
    out=[]
    for row in B:
        row=row+[0]*((-len(row))%4)
        out.append([dot(row[i:i+4],q) for i in range(0,len(row),4) for q in tr(Q)])
    return out


def scaling_and_dyadic():
    for u in range(300):
        Q=quaternion(*four_square(u))
        assert gram(Q)==[[u*(i==j) for j in range(4)] for i in range(4)]
    checked,ranks=0,0
    for primes,r in [((),2),((),4),((),16),((3,),3),((5,),2),((3,5),2),((3,7),2)]:
        B,C,G=arrays(primes)
        keep=keep_rows(primes)
        X=block([B[i] for i in keep],r)
        T=block([row for i,row in enumerate(pair(B,C)) if i in keep],r)
        E=gram(X)
        n=len(X)
        for k in {1,2,r,3,5}:
            M=scaled(X,k)
            Y=T if k==1 else [a+b for a,b in zip(T,scaled(X,k-1))]
            expected=[[k*x for x in row] for row in E]
            assert gram(M)==gram(Y)==expected
            for p in {2,3,5,7}|prime_factors(k):
                want=0 if k%p==0 else n//(p-1) if p in primes else n
                assert rank(expected,p)==want
                assert rank(Y,p)==n
                if gcd(p,k*prod(primes))==1:
                    assert rank(M,p)==n
                ranks+=1
            checked+=n*n
    for n in (1,2,4,8,16,32):
        I=[[int(i==j) for j in range(n)] for i in range(n)]
        if n==1:
            A=B=I
        elif n==2:
            A=[[1,1],[1,-1]]; B=[a+a for a in I]
        else:
            A=scaled(I,n)
            B=[a+b for a,b in zip(I,scaled(I,n-1))]
        assert gram(A)==gram(B)==[[n*x for x in row] for row in I]
        assert rank(A,3)==rank(B,2)==n
        assert len(A[0])==n and len(B[0])==(1 if n==1 else 2*n)
    return 300,checked,ranks


def mobius(n):
    s, i=0,2
    while i*i<=n:
        if n%i==0:
            n//=i
            s+=1
            if n%i==0:
                return 0
        i+=1
    return (-1)**(s+(n>1))


def trace(n,t):
    return sum(d*mobius(n//d) for d in range(1,gcd(n,t)+1)
               if n%d==0 and t%d==0)


def trace_checks():
    cases=[(0,()),(1,()),(4,()),(0,((3,2),)),(3,((5,1),)),
           (1,((3,1),(5,1))),(0,((3,1),(7,1))),
           (2,((3,1),(5,1))),(0,((3,2),(5,1))),(0,((5,1),(7,1)))]
    checks=0
    for b,odd in cases:
        rs=(2**max(0,b-1),)*(b>0)+tuple(p**(a-1) for p,a in odd)
        ns=(1,)*(b>0)+tuple(p-1 for p,_ in odd)
        Ms=(2**b,)*(b>0)+tuple(p**a for p,a in odd)
        r=prod(rs)
        shifts=list(product(*(range(i) for i in rs)))
        low=list(product(*(range(i) for i in ns)))
        names=[(s,x) for s in shifts for x in low]
        for (s,x),(t,y) in product(names,repeat=2):
            es=[u-v+w*(i-j) for u,v,w,i,j in zip(s,t,rs,x,y)]
            k=prod(trace(m,e) for m,e in zip(Ms,es))
            rhs=0 if s!=t else r*prod(p*(i==j)-1
                                      for (p,_),i,j in zip(odd,x[-len(odd):],y[-len(odd):]))
            assert k==rhs
            checks+=1
    return checks


if __name__=='__main__':
    print("PASS Paley/half-sum prime cases:", pchecks())
    print("PASS tensor Gram entries/modular ranks:", test_tensor())
    print("PASS quaternion norms/scaled entries/rank cases:", scaling_and_dyadic())
    print("PASS canonical trace entries:", trace_checks())
