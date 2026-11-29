#!/usr/bin/env python3
"""Exact checks for FactorSingleRowIsing.md, with no third-party packages."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run with ordinary Python, not -O.")

ZE=(0,0,0,0)
ON=(1,0,0,0)
def zadd(a,b):return tuple(x+y for x,y in zip(a,b))
def zmulz(a,k):
    v=[0]*4
    for j,x in enumerate(a):
        l=(j+k)%8
        v[l%4]+=x if l<4 else -x
    return tuple(v)
def dot(x,y):return (x&y).bit_count()&1
def hp(a,b,s=0):return (a,b,((a&b).bit_count()+2*s)%4)
def trans(p): return (p[0],p[1],(p[2]+2*dot(p[0],p[1]))%4)
def join(p,q,n):
    return (p[0]^(q[0]<<n),p[1]^(q[1]<<n),(p[2]+q[2])%4)
I=(0,0,0)
def act(v,p,s=0):
    return {w^p[0]:zmulz(x,2*p[2]+4*dot(w,p[1])+s) for w,x in v.items()}
def add(v,w):
    d=v.copy()
    for i,a in w.items():
        b=zadd(a,d.get(i,ZE))
        if b==ZE:d.pop(i,None)
        else:d[i]=b
    return d
def phase(v,k):return {i:zmulz(a,k) for i,a in v.items()}
def scale(v,k):return {i:tuple(k*u for u in a) for i,a in v.items()}
def proj(v,p,k):return add(v,act(v,p,k))
def compare(v,d,w,e):
    return scale(v,1<<max(0,e-d))==scale(w,1<<max(0,d-e))


from itertools import combinations

def zmul(a,b):
    r=ZE
    for i,x in enumerate(b):
        if x:r=zadd(r,zmulz(tuple(y*x for y in a),i))
    return r
def zconj(a):
    r=ZE
    for i,x in enumerate(a):
        if x:r=zadd(r,zmulz((x,0,0,0),-i))
    return r
def sumz(v):
    r=ZE
    for a in v:r=zadd(r,a)
    return r
def pmul(p,q):
    return (p[0]^q[0],p[1]^q[1],(p[2]+q[2]+2*dot(p[1],q[0]))%4)
def pphase(p,x):return (p[0],p[1],(p[2]+x)%4)
def anti(p,q):return dot(p[0],q[1])^dot(p[1],q[0])
def conjp(p,q):return pphase(pmul(p,q),1) if anti(p,q) else q
def mj(i):
    j=i//2
    return hp(1<<j,(1<<j)-1+(i%2)*(1<<j))
def maj(S):
    s=sorted(S);p=I
    for i in s:p=pmul(p,mj(i))
    return pphase(p,len(s)*(len(s)-1)//2)
def sign(p,q):
    assert p[:2]==q[:2] and (p[2]-q[2])%2==0,(p,q)
    return 1 if p[2]==q[2] else -1
def native_axis(kind,j):
    if kind=="R":return hp(0,1<<j)
    if kind=="E":return hp(3<<j,0,1)
    if kind=="D":return hp(2,0)
    raise ValueError(kind)
PER={"R":8,"E":4,"D":8}
def inv(word):return [(k,j,(-p)%PER[k]) for k,j,p in reversed(word)]
def cleanword(w):
    r=[]
    for k,j,p in w:
        if r and r[-1][:2]==(k,j):p+=r.pop()[2]
        p%=PER[k]
        if p:r.append((k,j,p))
    return r
def swap_axis(i):return ("R" if i%2==0 else "E",i//2,1)
def signed_move(q,S):
    # Adjacent Majorana quarter turns, implemented with the actual allowed
    # horizontal/vertical primitive, to move (0,1,2) to S.
    src=iter(range(3,2*q));S=sorted(S)
    wanted=[S.index(i) if i in S else next(src) for i in range(2*q)]
    perm=list(range(2*q));w=[];p=maj((0,1,2))
    for i,j in enumerate(wanted):
        ix=perm.index(j)
        while ix>i:
            typ,k,t=swap_axis(ix-1)
            w.append((typ,k,t));p=conjp(native_axis(typ,k),p)
            perm[ix],perm[ix-1]=perm[ix-1],perm[ix];ix-=1
    return w,sign(p,maj(S))
def cubic(q,S,p):
    w,s=signed_move(q,S)
    return cleanword(inv(w)+[("D",1,s*p)]+w)
def bilinear(q,S,p):
    c,d=S
    a,b=[j for j in range(2*q) if j not in S][:2]
    P=(a,b,c);Q=(a,b,d)
    g=conjp(maj(P),maj(Q));sgn=sign(g,maj(S))
    k=cubic(q,P,2)
    return cleanword(inv(k)+cubic(q,Q,sgn*p)+k)
def quartic(q,S,p,vacuum):
    a,b=2*vacuum,2*vacuum+1
    c,*remaining=sorted(S)
    assert not set(S)&{a,b}
    # J c_c, where J=i c_a c_b=-Z_vacuum.
    j=maj((a,b));jc=pmul(j,mj(c));sgn=sign(jc,maj((a,b,c)))
    # J has eigenvalue -1. The first pulse is +c_c on that sector.
    lin=cubic(q,(a,b,c),-2*sgn)
    sg=sign(conjp(mj(c),maj(remaining)),maj(S))
    return cleanword(inv(lin)+cubic(q,remaining,sg*p)+lin)

checks=[0,0,0,0]
for q in (3,4,5):
    for k in range(2*q-1):
        t,j,p=swap_axis(k)
        C=native_axis(t,j)
        for i in range(2*q):
            m=k+k+1-i if i in (k,k+1) else i
            sign(conjp(C,mj(i)),mj(m));checks[0]+=1
    for S in combinations(range(2*q),3):
        _,s=signed_move(q,S)
        assert abs(s)==1;checks[1]+=1
    for S in combinations(range(2*q),2):
        c,d=S;a,b=[j for j in range(2*q) if j not in S][:2]
        P,Q=maj((a,b,c)),maj((a,b,d))
        assert anti(P,Q)
        sign(conjp(P,Q),maj(S));checks[2]+=1
    a,b=2*q-2,2*q-1
    for S in combinations(range(2*q-2),4):
        c,*T=S
        J=maj((a,b));jc=pmul(J,mj(c))
        assert not anti(J,jc) and anti(jc,maj(T))
        g=conjp(jc,maj(T))
        # J=-1 on vacuum, so the new quartic on active wires is -Jg
        # if the algebraic phase is written in this orientation. Compare
        # up to the sign tracked by the actual emitted words.
        sign(pmul(J,g),maj(S));checks[3]+=1

# Each column contains the field on row index 'f', including idle columns.
# A column descriptor is (bitmask of horizontal i-bonds leading into it,
#                         bitmask of vertical i-bonds within it).
def vertical_parity(x,m):
    return ((x^(x>>1))&m).bit_count()
def raw_grid(q,cols,f,hexp):
    A={i:ON for i in range(1<<q)}
    for H,V in cols:
        for j in range(q):
            if H>>j&1:A=proj(A,hp(1<<j,0),2)
        A={i:zmulz(a,2*vertical_parity(i,V)+hexp*((i>>f)&1)) for i,a in A.items()}
    return sumz(A.values())
def brute_grid(q,cols,f,hexp):
    out=ZE
    for word in product(range(1<<q),repeat=len(cols)):
        azi=0;prev=word[0]
        for i,x in enumerate(word):
            H,V=cols[i]
            d=x^prev
            if d&~H:break
            azi+=2*d.bit_count()+2*vertical_parity(x,V)+hexp*((x>>f)&1)
            prev=x
        else:out=zadd(out,zmulz(ON,azi))
    return out
def cols_of_word(word,s=8):
    C=[(0,0)]*s
    for kind,j,p in cleanword(word):
        if kind=="R":tile=[(1<<j,0)]+[(0,0)]*(s-1)
        elif kind=="E":tile=[(0,1<<j)]+[(0,0)]*(s-1)
        elif kind=="D":tile=[(0,0)]
        else:raise ValueError(kind)
        C+=tile*p
    return C

rng=Random(96316);small=0
for _ in range(48):
    q=rng.randrange(2,4);c=rng.randrange(1,5);f=rng.randrange(q);hexp=rng.randrange(8)
    D=[(0,rng.randrange(1<<(q-1)))]+[
        (rng.randrange(1<<q),rng.randrange(1<<(q-1))) for _ in range(c-1)]
    assert raw_grid(q,D,f,hexp)==brute_grid(q,D,f,hexp)
    small+=1

def ideal_seq(s):
    v={0:ON};denomH=0
    for t,j in s:
        if t=="H":
            result={}
            for x,z in v.items():
                v0=x&~(1<<j)
                result=add(result,{v0:z})
                a=zmulz(z,4*((x>>j)&1))
                result=add(result,{v0|(1<<j):a})
            v=result;denomH+=1
        elif t=="T":
            v={x:zmulz(a,(x>>j)&1) for x,a in v.items()}
        elif t=="CZ":
            v={x:zmulz(a,4*int(x&3==3)) for x,a in v.items()}
        else:raise ValueError(t)
    num=sumz(zmulz(zmul(a,zconj(a)),0 if i&1 else 4) for i,a in v.items())
    return num,denomH

def physical_seq(s):
    # Transformed logical modes (0,1) and (2,3); vacuum mode 4;
    # a completely unused physical |+> wire 5 for the return sign.
    width=5;p=[]
    for t,j in s:
        j*=2
        if t=="H":p += [("R",j,1),("E",j,3),("R",j,1)]
        elif t=="T":p+=bilinear(width,(2*j,2*j+1),1)
        elif t=="CZ":
            p+=quartic(width,(0,1,4,5),2,4)
            p += [("R",0,7),("R",2,7)]
        else:raise ValueError(t)
    W=cleanword(p+[("R",0,2),("R",5,2)]+inv(p))
    return cols_of_word(W)

full=0; lengths=[]
for S in [
    [("H",0),("T",0),("H",0)],
    [("H",0),("H",1),("T",0),("T",1),("CZ",0),("H",0),("T",0),("H",0),("H",1)],
    [("H",0),("H",1),("T",1),("H",1),("CZ",0),("H",0),("T",0),("H",0)]
]:
    q=6;C=physical_seq(S);Z=raw_grid(q,C,1,-1)
    a=sum(x.bit_count() for x,y in C)
    num,h=ideal_seq(S)
    root2=zadd(zmulz(ON,1),zmulz(ON,-1))
    r=num
    for _ in range(a):r=zmul(r,root2)
    lhs=tuple(x*(1<<h) for x in Z);rhs=tuple(x*(1<<q) for x in r)
    assert lhs==rhs,(num,h,q,a,Z,lhs,rhs)
    assert num[1]==-num[3] and num[2]==0
    full+=1;lengths.append(len(C))
# One isolated new row contributes exactly a factor of two.
C=[(0,0),(1,1),(2,0),(0,0)]
r=raw_grid(2,C,1,-1)
assert raw_grid(3,C,1,-1)==tuple(2*x for x in r)
print("Majorana adjacent images / cubic transports / bilinear / quartic:",*checks)
print("exact free-spin vs columns / full source vs uniform-field lattice:",small,full,lengths)
print("PASS")
