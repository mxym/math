#!/usr/bin/env python3
"""Exact regressions for the sharp terminal-mass PromiseBQP construction."""
from fractions import Fraction as F
from itertools import product
from functools import cache

if not __debug__:
    raise RuntimeError("Run without -O")

# Q(i,sqrt(2),sqrt(3),sqrt(5)), basis radical subsets.
def one(x=1):
    return (F(x),)+(0,)*15
ZERO=one(0)
ONE=one(1)
def base(bit,x=1):
    a=[0]*16
    a[bit]=F(x)
    return tuple(a)
II=base(8)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(k,a): return tuple(k*x for x in a)
SQ=[(-1 if j&8 else 1)*(2 if j&1 else 1)*(3 if j&2 else 1)*(5 if j&4 else 1) for j in range(16)]
def mul(a,b):
    c=[0]*16
    for j,x in enumerate(a):
        if x:
            for k,y in enumerate(b):
                if y:
                    c[j^k]+=SQ[j&k]*x*y
    return tuple(c)
def cj(a): return tuple(-x if i&8 else x for i,x in enumerate(a))
def mm(a,b):
    return tuple(tuple(add(mul(a[j][0],b[0][k]),mul(a[j][1],b[1][k]))
                       for k in (0,1)) for j in (0,1))
def dagger(a): return tuple(tuple(cj(a[k][j]) for k in (0,1)) for j in (0,1))
EYE=((ONE,ZERO),(ZERO,ONE))
def mp(*xs):
    a=EYE
    for b in xs: a=mm(a,b)
    return a
def D(z): return ((z,ZERO),(ZERO,cj(z)))
def diag(s): return ((ONE,ZERO),(ZERO,one(s)))
XX=((ZERO,ONE),(ONE,ZERO))
YY=((ZERO,sc(-1,II)),(II,ZERO))
ZZ=diag(-1)
def rot(c,u,P):
    return tuple(tuple(add(c if i==j else ZERO, mul(mul(sc(-1,II),u),P[i][j]))
                       for j in (0,1)) for i in (0,1))

def scalar_f(x): return (15*x-10*x**3+3*x**5)/8
def reflections():
    t=add(base(6,F(1,4)),base(8,F(1,4)))  # sqrt(15)/4 + i/4
    u=add(base(5,F(1,4)),base(11,F(1,4))) # sqrt(10)/4 + i sqrt(6)/4
    assert mul(t,cj(t))==mul(u,cj(u))==ONE
    count=0
    for k in range(-15,16):
        k=F(k,7)
        a=(1-k*k)/(1+k*k)
        b=2*k/(1+k*k)
        A=((one(a),one(b)),(one(b),one(-a)))
        for j in range(3):
            w=mp(A,D(t),A,D(u))
            A=mp(w,A,dagger(w))
            a=scalar_f(a)
            assert A==dagger(A) and mm(A,A)==EYE and A[0][0]==one(a)
            count+=1
    # Saturation reserve and convergence on the extremal source signs.
    r0=F(1,3)
    v=r0
    for _ in range(6):
        v=scalar_f(v)
        # This exact recurrence is only used a small fixed number of times.
        assert r0<=v<=1
    assert v>=F(3,4)
    for e in [F(1,4),F(1,10),F(1,100),F(1,10000)]:
        assert 0<=1-scalar_f(1-e)<=F(5,2)*e**3<=e**2
    return count

def flip_tree(controls,target,helpers):
    if len(controls)<=2:
        return (tuple(controls),target)
    m=len(controls)
    a,b=controls[:(m+1)//2],controls[(m+1)//2:]
    h=helpers[0]
    one=flip_tree(a,h,helpers[1:])
    two=flip_tree(b+((h,1),),target,helpers[1:])
    return [one,two,one,two]
def flatten(t):
    if isinstance(t,tuple):
        return [t]
    return [a for t0 in t for a in flatten(t0)]
def effect(i,t):
    return i^(1<<t[1]) if all(((i>>q)&1)==v for q,v in t[0]) else i
def tree_value(i,t):
    if isinstance(t,tuple): return effect(i,t)
    for s in t:
        i=tree_value(i,s)
    return i
def prefixes(tree,j):
    if not j: return []
    if j==len(flatten(tree)): return [tree]
    h=[]
    for c in tree:
        sz=len(flatten(c))
        if sz<=j:
            h.append(c)
            j-=sz
        else:
            h+=prefixes(c,j)
            break
    return h
def tree_depth(t):
    return 0 if isinstance(t,tuple) else 1+max(tree_depth(u) for u in t)
def dirty_cases():
    cnt=prefix_cnt=0
    for m in range(8):
        z=tuple((j,((j+1)//2)%2) for j in range(m))
        scratch=tuple(range(m+1,m+1+max(0,m-2).bit_length()))
        tree=flip_tree(z,m,scratch)
        f=flatten(tree)
        assert all(p>=m for c,p in f)
        assert len(f)<=4*(m+1)**2
        def wanted(x):
            return x^(1<<m) if all(((x>>q)&1)==v for q,v in z) else x
        for x in range(1<<(m+1+len(scratch))):
            assert tree_value(x,tree)==wanted(x)
            cnt+=1
        for j in range(len(f)+1):
            b=prefixes(tree,j)
            assert len(b)<=max(1,3*tree_depth(tree)+1)
            assert [p for x in b for p in flatten(x)]==f[:j]
            prefix_cnt+=1
    return cnt,prefix_cnt

def controlled_factors():
    count=0
    for t in [F(1,7),F(6,17),F(-2,19)]:
        c=one((1-t*t)/(1+t*t))
        u=one(2*t/(1+t*t))
        for g,b,flag,w in product((0,1),(0,1),(0,1),(0,1)):
            H=XX if w else tuple(tuple(sc(-1,a) for a in row) for row in YY)
            P=YY if w else XX
            h=(-1)**b
            z=(-1)**flag
            zp=(-1)**(flag^g)
            d=D(add(base(1,F(1,2)),base(9,F(-z,2))))
            # In the sector, T R(-beta) T^-1 changes the dirty sign to zp.
            got=mp(d,rot(c,sc(z*h,u),H),rot(c,sc(-zp*h,u),H),dagger(d))
            c2=add(mul(c,c),sc(-1,mul(u,u)))
            s2=sc(2*h,mul(c,u))
            want=rot(c2,s2,P) if g else EYE
            assert got==want
            count+=1
    return count

def marked_commutators():
    count=0
    for s,mark,b,a in product((1,-1),(0,1),(0,1),(0,1)):
        Old=a
        phase=1
        for _ in range(2):
            a^=mark*b
            if mark and a and b: phase*=s
            # on the complement the arbitrary involution is modeled by -1;
            # it cancels independently of the control value.
            if not mark and a and b: phase*=-1
        assert a==Old and phase==(s if mark and b else 1)
        count+=1
    for s,mark in product((1,-1),(0,1)):
        a,b=one(F(15,17)),one(F(8,17))
        d=rot(a,sc(-1,b),YY) if mark else EYE # exp(+i theta Y)
        K=XX if mark and s<0 else EYE
        G=mp(K,d,K)
        O=mp(dagger(G),ZZ,G)
        q=add(mul(a,a),sc(-1,mul(b,b)))
        c=sc(2*s,mul(a,b))
        ideal=tuple(tuple(add(mul(q,ZZ[i][j]),mul(c,XX[i][j])) for j in (0,1)) for i in (0,1))
        assert O==(ideal if mark else ZZ)
        count+=1
    return count

def reserves():
    assert F(8,9)<F(19,20)**2
    assert F(1,3)+F(1,100)<F(1,2)
    # L(c)-L(1/3) <= 2(c-1/3); reserve 2(1-q)h > h/10.
    for M,W in product((1,3,16,64),(1,5,20,41)):
        h=F(1,2**(M+W))
        eta=h/F(100)
        e=h/(1000*2**W)
        assert e<eta
        assert 2*eta+e*2**W<h/F(10)
    return 16

if __name__=="__main__":
    print("PASS",reflections(),"exact quintic reflections;",dirty_cases(),
          "dirty truth assignments/prefixes;",controlled_factors(),"factor sectors;",
          marked_commutators(),"mark/output sectors;",reserves(),"precision reserves")
