#!/usr/bin/env python3
"""Exact tests of chronological compressed Pauli propagation."""
from fractions import Fraction as F
from itertools import product
from math import factorial
from random import Random

if not __debug__:
    raise SystemExit("Run without -O.")


def par(a):
    return a.bit_count()&1


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def scale(a,c):
    return a[0]*c,a[1]*c


Z=(F(0),F(0))
ONE=(F(1),F(0))
HF=(F(0),F(1,2))
C=[ONE,HF,Z,scale(HF,-1),scale(ONE,-1),scale(HF,-1),Z,HF]
S=[C[(j-2)%8] for j in range(8)]


def symp(p,q):
    return par((p[0]&q[1])^(p[1]&q[0]))


def phase(p):
    return (p[0]&p[1]).bit_count()


def toggle(axis,sgn,p):
    q=(axis[0]^p[0],axis[1]^p[1])
    ph=(phase(axis)+2*sgn+phase(p)-1+2*par(axis[1]&p[0])-phase(q))%4
    assert ph in (0,2)
    return q,1-2*(ph==2)


def spans(rows):
    s={0}
    for x in rows:
        s|={a^x for a in s}
    return s


def basis(rows):
    piv={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in piv:
                piv[k]=x
                break
            x^=piv[k]
    return tuple(piv.values())


def sig(p,B):
    return p[0],sum(par(p[1]&a)<<i for i,a in enumerate(B))


def insert(out,p,c,FB,tag=()):
    allowed,B=FB
    if not c or p[0] not in allowed:
        return
    key=(tag,sig(p,B))
    q,d=out.get(key,(p,None))
    ph=(phase(p)-phase(q))%4
    assert ph in (0,2)
    c=scale(c,(-1)**(ph//2))
    out[key]=(q,c if d is None else add(d,c))


def direct(axes,obs,steps):
    p,sgn=obs
    d={p:scale(ONE,(-1)**sgn)}
    for (q,g),step in zip(axes,steps):
        nxt={}
        for p,b in d.items():
            if not symp(p,q):
                nxt[p]=add(nxt.get(p,Z),b)
            else:
                nxt[p]=add(nxt.get(p,Z),mul(b,C[step]))
                z,v=toggle(q,g,p)
                nxt[z]=add(nxt.get(z,Z),scale(mul(b,S[step]),v))
        d={p:b for p,b in nxt.items() if b!=Z}
    return (sum(a[0] for (x,_),a in d.items() if not x),
            sum(a[1] for (x,_),a in d.items() if not x))


def make_fronts(axes):
    frames=[(spans(p[0] for p,_ in axes[i:]),basis(p[0] for p,_ in axes[i:]))
            for i in range(len(axes)+1)]
    return frames


def check_chart(qubits,axes,R,frames):
    q=qubits
    maxsize=1
    for i,(F0,B0) in enumerate(frames):
        pref=spans(p[0]|(p[1]<<q) for p,_ in axes[:i])
        X={p&((1<<q)-1) for p in pref}
        ZZ={p>>q for p in pref if p&((1<<q)-1)==0}
        L={z for z in ZZ if all(not par(z&b) for b in B0)}
        theoretical=len(X&F0)*len(ZZ)//len(L)
        actual=set()
        for z in pref:
            u=R[0]^(z&((1<<q)-1))
            v=R[1]^(z>>q)
            if u in F0:
                actual.add(sig((u,v),B0))
        assert len(actual) in (0,theoretical)
        maxsize=max(maxsize,theoretical)
    return maxsize


def walk(axes,obs,steps=None,labels=None):
    frames=make_fronts(axes)
    d={}
    insert(d,obs[0],scale(ONE,(-1)**obs[1]),frames[0])
    for i,(axis,sgn) in enumerate(axes):
        nxt={}
        for (tag,_),(p,b) in d.items():
            live=dict(tag)
            if labels is None:
                choices=[steps[i]]
                l=None
                done=False
            else:
                l=labels[i]
                choices=[live[l]] if l in live else range(8)
                done=l not in labels[i+1:]
            for a in choices:
                bits=dict(live)
                if l is not None:
                    if done:
                        bits.pop(l,None)
                    else:
                        bits[l]=a
                t=tuple(sorted(bits.items()))
                w=scale(b,F(1,8)) if done else b
                if not symp(p,axis):
                    insert(nxt,p,w,frames[i+1],t)
                else:
                    insert(nxt,p,mul(w,C[a]),frames[i+1],t)
                    z,v=toggle(axis,sgn,p)
                    insert(nxt,z,scale(mul(w,S[a]),v),frames[i+1],t)
        d={key:entry for key,entry in nxt.items() if entry[1]!=Z}
    ans=Z
    for (tag,_),(p,c) in d.items():
        assert not tag and p[0]==0
        ans=add(ans,c)
    return ans


def moment(a,b):
    if (a|b)&1:
        return F(0)
    u,v=a//2,b//2
    return F(factorial(a)*factorial(b),4**(u+v)*factorial(u)*factorial(v)*factorial(u+v))


def double_marker(axes,obs,labels):
    h0=0
    m=max(labels)+1
    for (p,_),l in zip(axes,labels):
        h0^=symp(p,obs[0])<<(m+l)
    cols=[]
    for i,(p,g) in enumerate(axes):
        c=1<<labels[i]
        for j,(q,_h) in enumerate(axes[i+1:],i+1):
            c^=symp(p,q)<<(m+labels[j])
        cols.append(c)
    q=max([obs[0][0].bit_length()]+[p[0].bit_length() for p,g in axes])
    Fext=[spans(p[0]|(s<<q) for (p,_),s in zip(axes[i:],cols[i:]))
          for i in range(len(axes)+1)]
    frames=make_fronts(axes)
    def move(out,p,u,c,tag,i,done):
        if p[0]|((u^h0)<<q) not in Fext[i]:
            return
        bits=dict(tag)
        if done is not None:
            s,t=bits.pop(done,(0,0))
            c=scale(c,moment(s,t))
        fulltag=(u,tuple(sorted(bits.items())))
        insert(out,p,c,frames[i],fulltag)
    R,g=obs
    d={}
    move(d,R,0,scale(ONE,(-1)**g),(),0,None)
    for i,(axis,sgn) in enumerate(axes):
        nxt={}
        for ((u,tag),_),(p,c) in d.items():
            l=labels[i]
            done=l if l not in labels[i+1:] else None
            if not symp(p,axis):
                move(nxt,p,u,c,tag,i+1,done)
                continue
            a,b=dict(tag).get(l,(0,0))
            t=dict(tag)
            t[l]=(a+1,b)
            move(nxt,p,u,c,t.items(),i+1,done)
            z,v=toggle(axis,sgn,p)
            t[l]=(a,b+1)
            move(nxt,z,u^cols[i],scale(c,v),t.items(),i+1,done)
        d={key:item for key,item in nxt.items() if item[1]!=Z}
    out=Z
    for ((u,tag),_),(p,c) in d.items():
        assert u==h0 and p[0]==0 and not tag
        out=add(out,c)
    return out


def tests():
    rng=Random(2739767)
    maxchart=1
    def get(n):
        return (rng.randrange(1<<n),rng.randrange(1<<n)),rng.randrange(2)
    for _ in range(300):
        n,t=rng.randrange(1,5),rng.randrange(1,11)
        axes=[get(n) for j in range(t)]
        obs=get(n)
        steps=[rng.randrange(8) for j in range(t)]
        m=check_chart(n,axes,obs[0],make_fronts(axes))
        maxchart=max(maxchart,m)
        assert walk(axes,obs,steps=steps)==direct(axes,obs,steps)
    for _ in range(95):
        n,l=rng.randrange(1,4),rng.randrange(1,3)
        labs=[k for k in range(l) for _ in range(rng.randrange(1,5))]
        rng.shuffle(labs)
        axes=[get(n) for j in labs]
        obs=get(n)
        t=Z
        for a in product(range(8),repeat=l):
            t=add(t,direct(axes,obs,[a[k] for k in labs]))
        t=scale(t,F(1,8**l))
        assert t==walk(axes,obs,labels=labs)
        assert t==double_marker(axes,obs,labs)
    print("fixed/grid+moment circuits and maximum affine chart size:",300,95,maxchart)


def small_chart():
    n=11
    axes=[((0,1|(1<<j)),0) for j in range(1,n)]+[((1,0),0)]
    obs=((1,0),0)
    assert check_chart(n,axes,obs[0],make_fronts(axes))==2
    steps=[1]*len(axes)
    assert walk(axes,obs,steps=steps)==direct(axes,obs,steps)
    print("independent long diagonal prefix, formal branches vs quotient:",1<<(n-1),2)


if __name__=="__main__":
    tests()
    small_chart()
    print("PASS")
