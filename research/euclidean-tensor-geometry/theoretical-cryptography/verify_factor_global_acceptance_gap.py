#!/usr/bin/env python3
"""Exact small replay of global acceptance-gap certification arguments."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("This exact replay must run without -O.")


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def trans(A):
    return list(zip(*A))


def mv(A, x):
    return [sum(a*b for a,b in zip(row,x) if a and b) for row in A]


def multiply(A,B):
    Bt = trans(B)
    return [mv(Bt,row) for row in A]


def poly(A):
    """Independent exact Newton-trace characteristic coefficients."""
    n=len(A)
    k=eye(n)
    powers=[0]
    coeff=[Q(1)]
    for j in range(1,n+1):
        k=multiply(k,A)
        powers.append(sum(k[i][i] for i in range(n)))
        coeff.append(-sum(coeff[j-l]*powers[l] for l in range(1,j+1))/j)
    return coeff


def vseq(ls):
    ls=[x for x in ls if x]
    return sum(a*b<0 for a,b in zip(ls,ls[1:]))


def signs(A):
    p=poly(A)
    return vseq(p),len(p)-1-max(i for i,v in enumerate(p) if v)


def difference(A,k):
    return [[c-(k if i==j else 0) for j,c in enumerate(r)] for i,r in enumerate(A)]


def psd(A):
    # Characteristic polynomial of -A is det(tI + A).
    return all(c>=0 for c in poly([[-x for x in row] for row in A]))


def descend(j,a,b,t):
    # r starts at the two requested source/target labels 0,1.
    for h in range(j-1,-1,-1):
        r=3**h
        d,t=divmod(t,r)
        # clean scratch checkpoint indexed h+2 at this subtree
        if d==1:
            a,b=h+2,b
        else:
            a,b=a,h+2
    return a,b


def expand(j,a,b):
    if j==0:
        return [(a,b)]
    cp=j+1
    x=expand(j-1,a,cp)
    y=expand(j-1,cp,b)
    return x+y+x


def macros():
    rng=Random(4261)
    cases=0
    for j in range(6):
        seq=expand(j,0,1)
        assert seq==[descend(j,0,1,t) for t in range(3**j)]
        for s in range(1,4):
            f=[rng.randrange(1<<s) for _ in range(1<<s)]
            for a,b in product(range(1<<s),repeat=2):
                st=[a,b]+[0]*j
                for uu,vv in seq:
                    st[vv]^=f[st[uu]]
                want=a
                for _ in range(1<<j):
                    want=f[want]
                assert st==[a,b^want]+[0]*j
                cases+=1
    return cases


def zero(n):
    return [[Q(0) for _ in range(n)] for __ in range(n)]


def projector(mapping):
    n=len(mapping)
    assert all(mapping[mapping[i]]==i for i in range(n))
    return [[Q((i==j)-(mapping[i]==j),2) for j in range(n)] for i in range(n)]


def diag(n,idx):
    a=zero(n)
    for i in idx:
        a[i][i]=Q(1)
    return a


def append_scaled(t,s,c):
    for i,row in enumerate(s):
        for j,entry in enumerate(row):
            if entry:
                t[i][j]+=c*entry


def small_E(T,step,start,accepting):
    n=2*(T+1)
    ee=[]
    for ev in (0,1):
        p=list(range(n))
        for t in range(ev,T,2):
            for j in range(2):
                ii=2*t+j
                jj=2*(t+1)+(j^step[t])
                p[ii]=jj
                p[jj]=ii
        ee.append(projector(p))
    ee.extend([diag(n,[start^1]),diag(n,[2*T+(accepting^1)])])
    E=zero(n)
    for z in ee:
        append_scaled(E,z,Q(1,4))
    state=[Q(0)]*n
    state[start]=1
    bit=start
    for t in range(T):
        bit^=step[t]
        state[2*(t+1)+bit]=1
    return E,ee,state,bit==accepting


def schur_test(a,E,tests,do_accept):
    s=2*a+1
    ds=len(E)
    N=(s+2)*ds # main, s auxiliary sites, one unused pad
    R=zero(N)
    C=[Q(1,4)]*4+[1,1,Q(1,2),-Q(3,16),Q(1,2),Q(1,4),1]
    assert sum(x for x in C if x>0)==Q(21,4)
    assert sum(-x for x in C if x<0)==Q(3,16)
    dp=lambda n,i: n*ds+i
    for X in tests:
        append_scaled(R,X,Q(1,4))
    for e in (0,1):
        p=list(range(N))
        for t in range(e+1,s,2):
            for i in range(ds):
                ii,jj=dp(t,i),dp(t+1,i)
                p[ii],p[jj]=jj,ii
        append_scaled(R,projector(p),Q(1))
    p=list(range(N))
    for i in range(ds):
        p[i],p[i+ds]=p[i+ds],p[i]
    append_scaled(R,projector(p),Q(1,2))
    for i in range(N):
        t=i//ds
        R[i][i]+=-Q(3,16) if t==0 else Q(1,2) if t==1 else Q(1,4) if t<=s else Q(1)

    want=zero(N)
    append_scaled(want,E,Q(1))
    for t in range(s+2):
        for i in range(ds):
            j=dp(t,i)
            want[j][j]+=Q(1,16) if t==0 else Q(5,4) if t<s else Q(3,4) if t==s else Q(1)
            if t<s:
                jj=dp(t+1,i)
                want[j][jj]=want[jj][j]=-Q(1,4) if t==0 else -Q(1,2)
    assert want==R
    g=Q(4,3)
    for _ in range(s-1):
        g=1/(Q(5,4)-g/4)
    # Independent tridiagonal elimination from the far right, with
    # prescribed RHS always zero except the marked first endpoint.
    Ds=[Q(5,4)]*(s-1)+[Q(3,4)]
    for j in range(s-2,-1,-1):
        Ds[j]-=1/(4*Ds[j+1])
    assert 1/Ds[0]==g
    eta=(g-1)/16
    delta=Q(1,8*2**(2*a))
    assert 0<eta<delta
    assert psd(difference(E,eta)) == (not do_accept)
    a0=Q(1,4)-sum(x for x in C if x>0)/32
    weights=[Q(abs(x),32) for x in C]
    assert a0==Q(11,128) and sum(weights)+a0==Q(131,512)
    assert all((w*512).denominator==1 for w in weights+[a0])
    # Shifted acceptance matrix on an entire small K_ext case.
    assert Q(1,4)+sum(abs(x) for x in C)/32 < Q(3,4)
    return eta


def clock_tests():
    rng=Random(426542220)
    tests=0
    for a in range(1,4):
        T=(1<<a)-1
        for _ in range(8):
            steps=[rng.randrange(2) for __ in range(T)]
            start=rng.randrange(2)
            for label in range(2):
                E,eTests,his,accepted=small_E(T,steps,start,label)
                if accepted:
                    assert not any(mv(E,his))
                else:
                    assert psd(difference(E,Q(1,8*(T+1)**2)))
                if a<=2:
                    schur_test(a,E,eTests,accepted)
                tests+=1
    return tests


def spectral_tests():
    v=[Q(0),Q(1,4),Q(3,8),Q(1,2),Q(5,8),Q(3,4),Q(1)]
    ran=Random(120114)
    count=0
    for _ in range(120):
        d=ran.sample(v,ran.randrange(1,6))
        n=len(d)
        D=[[x if i==j else Q(0) for j in range(n)] for i,x in enumerate(d)]
        U=eye(n)
        for _ in range(4*(n-1)):
            i,j=ran.sample(range(n),2)
            c,s=Q(3,5),Q(4,5)
            U[i],U[j]=[c*u+s*v for u,v in zip(U[i],U[j])],[-s*u+c*v for u,v in zip(U[i],U[j])]
        M=multiply(multiply(U,D),trans(U))
        upper,zerou=signs(difference(M,Q(3,4)))
        lower,_=signs(difference(M,Q(1,4)))
        assert lower-upper-zerou==sum(Q(1,4)<p<Q(3,4) for p in d)
        left=psd(difference([[-v for v in r] for r in M],-Q(1,4)))
        right=psd(difference(M,Q(3,4)))
        assert (left or right)==(max(d)<=Q(1,4) or min(d)>=Q(3,4))
        count+=1
    return count


def main():
    a,b,c=macros(),clock_tests(),spectral_tests()
    assert a==504 and b==48 and c==120
    print("PASS",a,"recursive clock addressing cases;",b,
          "clock tests (32 full Schur gadgets);",c,"exact spectral/root tests")


if __name__=="__main__":
    main()
