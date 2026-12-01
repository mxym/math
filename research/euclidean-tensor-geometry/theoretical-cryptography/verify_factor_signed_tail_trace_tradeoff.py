#!/usr/bin/env python3
"""Exact regression for FactorSignedTailTraceTradeoff.md."""
from fractions import Fraction as F


def controlled(controls, t, dirty):
    m=len(controls)
    if m<=2:
        return [(tuple(controls),t)]
    a=dirty[0]
    j=(m+2)//2
    f,g=controls[:j],controls[j:]
    A=controlled(f,a,dirty[1:])
    B=controlled([a]+g,t,dirty[1:])
    return A+B+A+B


def apply(word,x):
    for ctrl,t in word:
        if all((x>>c)&1 for c in ctrl):
            x^=1<<t
    return x


def fwht(values):
    v=values[:]
    h=1
    while h<len(v):
        for off in range(0,len(v),2*h):
            for u in range(off,off+h):
                v[u],v[u+h]=v[u]+v[u+h],v[u]-v[u+h]
        h*=2
    return [F(x,len(v)) for x in v]


def cycles2(perm):
    assert all(perm[perm[x]]==x for x in range(len(perm)))
    return sum(perm[x]!=x for x in range(len(perm)))//2


def check_phase_identity():
    for x in range(8):
        a,b,c=(x>>i&1 for i in range(3))
        assert (a+b+c-(a^b)-(a^c)-(b^c)+(a^b^c))%8==4*a*b*c


def run(m):
    depth=(m-2).bit_length()
    t=m
    d=m+depth+1
    n=d+1
    size=1<<n
    dirty=list(range(m+1,m+1+depth))
    X0=[((),j) for j in range(m)]
    centre=X0+controlled(list(range(m)),t,dirty)+X0
    words=[[((),wrap)]+centre+[((),wrap)] for wrap in (d,0)]
    mask=(1<<m)-1
    perms=[]
    for b,word in enumerate(words):
        perm=[apply(word,x) for x in range(size)]
        assert all(y==(x^(int(x&mask==b)<<t)) for x,y in enumerate(perm))
        perms.append(perm)
    relative=[perms[0][perms[1][x]] for x in range(size)]
    assert F(2*cycles2(relative),size)==F(2,1<<m)
    ctrl=[x for x in range(size)]+[size+p for p in relative]
    assert F(2*cycles2(ctrl),2*size)==F(1,1<<m)

    initial=[1-2*(x>>t&1) for x in range(size)]
    pairs=[initial[:],initial[:]]
    for j,(G,H) in enumerate(zip(reversed(words[0]),reversed(words[1])),1):
        pairs=[[v[apply([op],x)] for x in range(size)] for v,op in zip(pairs,(G,H))]
        assert ((pairs[0]==pairs[1]) == (j<len(words[0])))
    assert F(sum(abs(a-b) for a,b in zip(*pairs)),size)==F(4,1<<m)
    assert pairs[0][0]==-1 and pairs[1][0]==1
    for b,values in enumerate(pairs):
        arr=fwht(values)
        for z,c in enumerate(arr):
            s=z&mask
            if z & ~mask != 1<<t:
                assert not c
            elif not s:
                assert c==1-F(2,1<<m)
            else:
                assert c==-F(2,1<<m)*(1-2*((s&b).bit_count()&1))
        assert sum(map(abs,arr))==3-F(4,1<<m)

    # k clean bits includes the target, never bit 0. Fixing clean
    # other controls does not designate their mixed neighbors.
    for k in range(1,m+1):
        shifts=[j<<k for j in range(1<<(m-k))]
        assert len(shifts)==1<<(m-k)
        pin=((1<<k)-2)|(1<<t)
        for b,perm in enumerate(perms):
            for start in range(size):
                if start & pin:
                    continue
                x=start
                for a in shifts:
                    x=perm[x^a]^a
                assert ((x>>t)^(x>>0))&1==1-b
    return size


if __name__=="__main__":
    check_phase_identity()
    cases=sum(run(m) for m in range(2,7))
    print(f"{cases} dirty-scratch basis assignments; exact signs, rank loss, controlled and aligned-cut checks")
    print("matching mixed-input sweep for all clean budgets through six controls")
