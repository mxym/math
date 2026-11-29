#!/usr/bin/env python3
"""Exact finite replay for FactorSharedAngleConstantMode.md."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, not with -O")

Z=(F(0),F(0))
ONE=(F(1),F(0))
I=(F(0),F(1))


def gadd(a,b):
    return a[0]+b[0],a[1]+b[1]


def gmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def gs(a,x):
    return a[0]*x,a[1]*x


def gp(k):
    return (ONE,I,gs(ONE,-1),gs(I,-1))[k%4]


def add(a,b):
    out=dict(a)
    for k,v in b.items():
        out[k]=gadd(out.get(k,Z),v)
        if out[k]==Z:
            del out[k]
    return out


def mul(a,b):
    out={}
    for i,v in a.items():
        for j,w in b.items():
            k=i+j
            out[k]=gadd(out.get(k,Z),gmul(v,w))
    return {k:v for k,v in out.items() if v!=Z}


def power(a,n):
    u={0:ONE}
    for _ in range(n):
        u=mul(u,a)
    return u


def abs2(a):
    return mul(a,{-k:(r,-i) for k,(r,i) in a.items()})


def phase(m):
    M=1<<m
    # For t in binary, S^-1 on the lowest bit and Z on the second
    # realize (-i)^t, while each bit contributes frequency 2^(j+1).
    out={}
    for t in range(M):
        freq=sum((1<<(j+1)) for j in range(m) if t>>j&1)
        fix=gp(-(t&1)-2*(t>>1&1))
        assert fix==gp(-t) and freq==2*t
        out[freq]=gs(fix,F(1,M))
    return out


def filter_replay():
    for m in range(1,8):
        M=1<<m
        r=abs2(phase(m))
        assert r=={2*k:gs(gp(-k), F(M-abs(k),M*M))
                   for k in range(1-M,M)}
        r2=mul(r,r)
        assert r2[0]==(F(2*M*M+1,3*M**3),F(0))
        h=abs2({0:gs(ONE,F(1,2)),1:gs(I,F(-1,2))})
        assert h=={0:(F(1,2),F(0)),1:gs(I,F(-1,4)),-1:gs(I,F(1,4))}
        s=abs2({0:gs(ONE,F(1,2)),4:gs(ONE,F(-1,2))})
        assert s=={0:(F(1,2),F(0)),4:gs(ONE,F(-1,4)),-4:gs(ONE,F(-1,4))}
        W=mul(mul(r2,power(h,12)),power(s,2*m+12))
        assert W[0][0]>0 and W[0][1]==0
        assert all(gadd(v,gs(W[-k],-1))==(0,2*v[1]) for k,v in W.items())
    # The stated fixed M selection and error recursion use rational bounds.
    assert F(2048,3**12)<F(1,100)
    for radius in (F(1,16),F(1,32),F(1,256),F(1,1024)):
        M=2
        while not (F(1,16*M)<=radius and
                   F(32768)*(F(4,3)**12)/(M**3*radius**4)<=F(1,100)):
            M*=2
        assert 2*(M.bit_length()-1)+12<=32*M*M
        assert M<=2**40
    q,e=F(1,32),F(1,1000)
    assert 3*(3*q*q+e)+e<q
    assert F(98,100)-q>=F(9,10)
    assert F(9,10)*F(49,50)>F(3,4)
    return 7


def controlled_u(state,a,b,target):
    # Work in u=z^4. On both true controls the exact target matrix
    # is (1/2)[[1+u,1-u],[1-u,1+u]]; all other controls are untouched.
    out={}
    stay={0:gs(ONE,F(1,2)),1:gs(ONE,F(1,2))}
    flip={0:gs(ONE,F(1,2)),1:gs(ONE,F(-1,2))}
    for x,am in state.items():
        if x>>a&1 and x>>b&1:
            out[x]=add(out.get(x,{}),mul(am,stay))
            y=x^(1<<target)
            out[y]=add(out.get(y,{}),mul(am,flip))
        else:
            out[x]=add(out.get(x,{}),am)
    return {x:a for x,a in out.items() if a}


def a_x(state,mask):
    return {x^mask:am for x,am in state.items()}


def at_minus(p):
    v=Z
    for k,x in p.items():
        v=gadd(v,gs(x,-1 if k&1 else 1))
    return v


def test_truth_tables():
    rng=Random(28220261129)
    counts=0
    for n in (2,3):
        inputs=1<<n
        sampled=list(range(1<<inputs)) if n==2 else rng.sample(range(1<<inputs),48)
        if n==3:
            sampled.append(sum((x.bit_count()>=2)<<x for x in range(8)))
        for rule in sampled:
            for x in range(inputs):
                state={x:{0:ONE}}
                for pat in range(inputs):
                    if not (rule>>pat&1):
                        continue
                    inv=(inputs-1)^pat
                    state=a_x(state,inv)
                    if n==2:
                        state=controlled_u(state,0,1,n)
                    else:
                        aux=n+1+pat
                        state=controlled_u(state,0,1,aux)
                        state=controlled_u(state,aux,2,n)
                    state=a_x(state,inv)
                assert all((y&(inputs-1))==x for y in state)
                terms={y:at_minus(a) for y,a in state.items()}
                probability=sum(v[0]**2+v[1]**2 for y,v in terms.items() if y>>n&1)
                assert probability==(rule>>x&1)
                assert sum(v[0]**2+v[1]**2 for v in terms.values())==1
                counts+=1
    return counts


def test_ands():
    s=abs2({0:gs(ONE,F(1,2)),1:gs(ONE,F(-1,2))})
    cnt=0
    for n in range(2,8):
        for x in range(1<<n):
            state={x:{0:ONE}}
            prev=0
            for j in range(1,n):
                dest=n+j-1
                state=controlled_u(state,prev,j,dest)
                prev=dest
            p={}
            for y,amp in state.items():
                if y>>prev&1:
                    p=add(p,abs2(amp))
            assert p==(power(s,n-1) if x==(1<<n)-1 else {})
            cnt+=1
    return cnt


if __name__=="__main__":
    k=filter_replay()
    truth=test_truth_tables()
    ands=test_ands()
    print("PASS",k,"complete rational filters;",truth,
          "coherent truth-table cases;",ands,"exact AND histories")
