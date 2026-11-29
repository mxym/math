#!/usr/bin/env python3
"""Exact checks for the affine-sector simulation and one-qubit group program."""
from fractions import Fraction as F
from itertools import product
import random
if not __debug__:
    raise RuntimeError("Run without -O")

# Q(sqrt(3), sqrt(5)) with the square-root choices fixed positive.
def r(a): return (F(a),0,0,0)
R0,R1 = r(0),r(1)
def a(x,y): return tuple(u+v for u,v in zip(x,y))
def neg(x): return tuple(-u for u in x)
def m(x,y):
    z=[0]*4
    for i,u in enumerate(x):
        for j,v in enumerate(y):
            if u and v:
                z[i^j]+=u*v*(3 if (i&j&1) else 1)*(5 if (i&j&2) else 1)
    return tuple(z)
def inv(x):
    result=R1
    for g in range(1,4):
        c=tuple((-1)**((i&g).bit_count())*v for i,v in enumerate(x))
        result=m(result,c)
    full=m(x,result)
    assert full[0]!=0 and not any(full[1:])
    return tuple(u/full[0] for u in result)
def dot(x,y):
    r=R0
    for u,v in zip(x,y):
        r=a(r,m(u,v))
    return r
def cross(x,y):
    return tuple(a(m(x[(i+1)%3],y[(i+2)%3]),neg(m(x[(i+2)%3],y[(i+1)%3]))) for i in range(3))
def qm(x,y):
    u,v=x[1:],y[1:]
    # Quaternion for i times an ordinary Pauli: vector cross comes with minus.
    return (a(m(x[0],y[0]),neg(dot(u,v))),)+tuple(
        a(a(m(x[0],yy),m(y[0],xx)),neg(z)) for xx,yy,z in zip(u,v,cross(u,v)))
def qc(x): return (x[0],)+tuple(neg(v) for v in x[1:])
def qinv(x):
    norm=inv(dot(x,x))
    return tuple(m(v,norm) for v in qc(x))
QI=(R1,R0,R0,R0)
def qconj(u,x): return qm(qm(u,x),qinv(u))
def qcom(x,y): return qm(qm(qm(x,y),qinv(x)),qinv(y))
def qturn(x,y):
    w=qm(y,x)
    return (a(R1,neg(w[0])),)+tuple(neg(v) for v in w[1:])

def group_test():
    ss=(0,F(1,2),0,0)
    cc=r(F(1,2))
    u=(0,0,F(1,3),0)
    v=r(F(2,3))
    g=(cc,ss,R0,R0)
    h=(cc,m(u,ss),R0,m(v,ss))
    assert dot(g,g)==dot(h,h)==R1
    gh=qcom(g,h)
    assert gh[0]==cc and dot(gh,gh)==R1
    turn=qturn((R0,R1,R0,R0),(R0,u,R0,v))
    axis=(R0,)+tuple(m(v,inv(ss)) for v in gh[1:])
    back=qturn(axis,(R0,R1,R0,R0))
    assert qconj(turn,g)==h
    assert qconj(back,gh)==g
    def value(f,p):
        if isinstance(f,int):
            bit=(p>>(abs(f)-1))&1
            return bit if f>0 else 1-bit
        if f[0]=='!':
            return 1-value(f[1],p)
        return value(f[1],p)&value(f[2],p)
    def round(f,p):
        if isinstance(f,int):
            return g if value(f,p) else QI
        if f[0]=='!':
            return qm(g,qinv(round(f[1],p)))
        a,b=round(f[1],p),round(f[2],p)
        return qconj(back,qcom(a,qconj(turn,b)))
    tests=[
        1, -2, ('&',1,2), ('&',-1,5), ('!',('&',('!',-1),-2)),
        ('&',('&',1,-2),('!',('&',3,-5))), ('&',('&',1,2),('&',3,4)),
        ('!',('&',('!',('&',5,-3)),('!',('&',3,2)))),
        ('&',('&',-1,-1),('&',-2,-2))
    ]
    for f,p in product(tests,range(32)):
        b=value(f,p)
        val=round(f,p)
        assert val==(g if b else QI)
        # On |0>, the off-diagonal amplitude has squared norm 3/4 iff true.
        assert a(m(val[1],val[1]),m(val[2],val[2]))==r(F(3,4)*b)
    return len(tests)*32

PHASE=((1,0),(0,1),(-1,0),(0,-1))
def par(b): return b.bit_count()&1
def phase(k): return PHASE[k%4]
def add2(x,y): return (x[0]+y[0],x[1]+y[1])
def sc2(k,x): return (k*x[0],k*x[1])

def spectra():
    rng=random.Random(18791)
    total=0
    for n in range(3,7):
        for _ in range(12):
            c=n//2
            d=rng.randint(1,min(n,4))
            cols=[]
            vals={0}
            for j in range(d):
                col=rng.choice(sorted(set(range(1<<n))-vals))
                cols.append(col)
                vals|={v^col for v in vals}
            t=rng.randrange(1<<n)
            l=[rng.randrange(4) for j in range(d)]
            cross=[(i,j) for i in range(d) for j in range(i) if rng.getrandbits(1)]
            amp={}
            for b in range(1<<d):
                x=t
                for j,v in enumerate(cols):
                    if b&(1<<j):
                        x^=v
                amp[x]=(sum(l[j] for j in range(d) if b&(1<<j))
                        +2*sum(bool(b&(1<<i) and b&(1<<j)) for i,j in cross))%4
            mask=(1<<c)-1
            regs=range(1<<c)
            def ev(x,z,wanted=None):
                s=(0,0)
                for b,h in amp.items():
                    if b^x not in amp or (wanted is not None and b&mask != wanted):
                        continue
                    p=h-amp[b^x]+(x&z).bit_count()+2*par(b&z)
                    s=add2(s,phase(p))
                return sc2(F(1,len(amp)),s)
            K=[v for v in regs if ev(0,v)!=(0,0)]
            S=[z for z in regs if all(ev(0,v)==((-1)**par(v&z),0) for v in K)]
            assert set(S)=={b&mask for b in amp}
            for x,z in [(0,0)]+[(rng.randrange(1<<n),rng.randrange(1<<n)) for _ in range(18)]:
                # M Z^v is an extra input character, not necessarily canonical phase.
                values=[sc2(1,ev(x,z^v)) if not (x&v) else
                        None for v in regs]
                # Direct arithmetic removes the canonical Pauli remapping phase.
                def ev_MZ(v):
                    dph=((x&z).bit_count()-(x&(z^v)).bit_count())%4
                    h=values[v] if values[v] is not None else ev(x,z^v)
                    rr,ii=phase(dph)
                    return (h[0]*rr-h[1]*ii,h[0]*ii+h[1]*rr)
                solv=[v for v in regs if ev_MZ(v)!=(0,0)]
                if solv:
                    first=solv[0]
                    assert set(solv)=={first^v for v in K}
                for y in S:
                    expected=(0,0) if not solv else sc2((-1)**par(y&first),ev_MZ(first))
                    p=F(sum(b&mask==y for b in amp),len(amp))
                    assert p==F(1,len(S))
                    got=sc2(1/p,ev(x,z,y))
                    assert got==expected
                    total+=1
    return total

def quadratics():
    count=0
    for c in range(1,9):
        for m in range(1,1<<c):
            for z in range(1<<c):
                j=(m&z).bit_count()
                assert (j-2*j*(j-1)//2)%4==j%2
                assert (1-2*(j%2))%8==((-1)**(j%2))%8
                count+=1
    return count

if __name__=="__main__":
    print("PASS",group_test(),"exact one-qubit program sectors,",spectra(),
          "stabilizer transition overlaps,",quadratics(),"central phase cases")
