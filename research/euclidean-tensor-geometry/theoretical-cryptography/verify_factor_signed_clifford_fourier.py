#!/usr/bin/env python3
"""Exact local, affine-sketch and circuit-spectrum verification."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import verify_factor_transparent_fault_frames as V
import verify_factor_transfer_mask_sampler as T

if not __debug__: raise RuntimeError("Run without -O")

def mon2(x):
    return (x&3==3)|((x&5==5)<<1)|((x&6==6)<<2)
def label(a,b):
    return (a^b)|((mon2(a)^mon2(b))<<3)
def exp_sign(a,b):
    return int((a==7)^(b==7))
def decode(v,k):
    return (k==7)^(bool(v) and k==3)^((not v) and k in (5,6))
def dot(a,b):
    return (a&b).bit_count()&1

def local():
    D={}
    B=[]
    for a in range(8):
        for b in range(a,8):
            h=label(a,b);z=exp_sign(a,b)
            assert decode(h&1,h>>3)==z
            if a!=b:
                assert h not in D and h
                B.append(h)
            D[h]=z
    assert len(D)==29 and len(B)==28
    assert sum(D[t] for t in B)==7
    for m in range(64):
        if m.bit_count()<=3:
            assert sum(t&m==m for t in B)%2==0
    for t in range(64):
        phases={D[x]^D[x^t] for x in D if (x^t) in D}
        assert phases==({D[t]} if t in D else {0,1})
    for u,v,w in combinations(B,3):
        L=V.subspace(V.basis([u,v,w]))
        assert len(L)<8 or not all(t in D for t in L)
    assert {0,1,2,3}<=D.keys()
    def f(x):return int(x==7)
    m=0
    for h in product(range(8),repeat=3):
        vals=V.subspace(V.basis(h))
        theta=sum(f(a) for a in V.subspace(h))&1
        assert theta==(len(vals)==8)
        m+=theta
    assert m==168
    return len(D)

def compile_plan(S,k):
    C=[];h=0;P=[]
    for g in S:
        op,*a=g
        if op=="H":
            C.append((op,a,h));h+=1
        elif op=="D" and len(a)==3:
            pairs=list(combinations(a,2))
            tls=[]
            for f in pairs+([(a[0],)] if k==4 else []):
                C.append(("P",f,h))
                tls.append(h);h+=1
            C.append(("T",a,None))
            P.append(tls)
        else:C.append((op,a,None))
    return C,h,P

def ket(C,w,A,delccz):
    B=A.copy()
    for op,a,j in C:
        if op=="H":
            B=V.had(B,a[0],w>>j&1)
        elif op=="P":
            if w>>j&1:B={y:c*t for x,c in B.items() for y,t in [V.monomial(x,("D",*a))]}
        elif op=="T":
            if not delccz:
                B={y:c*t for x,c in B.items() for y,t in [V.monomial(x,("D",*a))]}
        else:
            B={y:c*t for x,c in B.items() for y,t in [V.monomial(x,(op,*a))]}
    return B

def matrix_term(L,R,a,b):
    return L.get(a,0)*R.get(b,0)
def obs(L,R,x,z):
    return sum(c*R.get(a^x,0)*V.sgn(z&a) for a,c in L.items())

def sign(P,D):
    s=0
    for a,b,c,e in P:
        k=(D>>a&1)|((D>>b&1)<<1)|((D>>c&1)<<2)
        s^=decode(D>>e&1,k)
    return V.sgn(s)

def signed_tests():
    rng=Random(215502)
    pairs=0;table=0
    for i in range(36):
        n=3
        a=["H","C","D","X"]
        count=rng.randrange(1,5)
        S=[]
        for j in range(count):
            op=rng.choice(a)
            k={"H":1,"C":2,"D":rng.randrange(1,3),"X":1}[op]
            S.append((op,*rng.sample(range(n),k)))
        pos=rng.randrange(len(S)+1)
        S.insert(pos,("D",*rng.sample(range(n),3)))
        if i%14==0:S.append(("D",*rng.sample(range(n),3)))
        C,h,P=compile_plan(S,4)
        L0={a:v for a in range(1<<n) if (v:=rng.randrange(-2,3))}
        R0={a:v for a in range(1<<n) if (v:=rng.randrange(-2,3))}
        # These real vectors need not be normalized or stabilizer states.
        L=[(ket(C,w,L0,False),ket(C,w,R0,False)) for w in range(1<<h)]
        R=[(ket(C,w,L0,True),ket(C,w,R0,True)) for w in range(1<<h)]
        for j in range(4):
            x,y=rng.randrange(1<<n),rng.randrange(1<<n)
            A=T.fwht([matrix_term(F,G,x,y) for F,G in L])
            B=T.fwht([matrix_term(F,G,x,y) for F,G in R])
            assert A==[v*sign(P,k) for k,v in enumerate(B)]
            pairs+=len(A)
        table+=1
    return table,pairs

def square_tests():
    rng=Random(215128)
    n=3
    c=0
    for i in range(39):
        S=[("H",0),("H",1),("H",2),("D",0,1,2)]
        if i%5==0:S.extend([("H",2),("D",0,1,2)])
        if i%4==0:S.append(("C",2,1))
        S.extend(("H",rng.randrange(n)) for _ in range(rng.randrange(3)))
        C,h,P=compile_plan(S,3)
        x=rng.randrange(1<<n);y=rng.randrange(1<<n)
        O=[(rng.randrange(1<<n),rng.randrange(1<<n)) for j in range(3)]
        A=[];B=[]
        for w in range(1<<h):
            a=ket(C,w,{x:1},False);b=ket(C,w,{y:1},False)
            ap=ket(C,w,{x:1},True);bp=ket(C,w,{y:1},True)
            A.append([obs(a,a,p,q) for p,q in O]+[obs(b,b,p,q) for p,q in O])
            B.append([obs(ap,ap,p,q) for p,q in O]+[obs(bp,bp,p,q) for p,q in O])
        P=[T.fwht(v) for v in zip(*A)]
        Q=[T.fwht(v) for v in zip(*B)]
        for i,j in product(range(len(P)),repeat=2):
            assert [a*b for a,b in zip(P[i],P[j])]==[a*b for a,b in zip(Q[i],Q[j])]
        c+=1
    return c

def physical_check():
    R=Random(215733)
    S=[("H",0),("H",1),("H",2),("D",0,1,2),("H",0)]
    C,h,P=compile_plan(S,4)
    L=[]
    refs=[];k=0;r=3
    for op,a,t in C:
        if op=="H":
            L.append(("H",a[0]));refs.append(k);k+=1
        elif op=="P":
            refs.append(k);k+=2
            L.extend([("H",r),("H",r),("D",r,*a)])
            r+=1
        else:L.append(("D" if op=="T" else op,*a))
    assert len(refs)==h
    for w in [0]+[R.randrange(1<<k) for _ in range(70)]:
        x=sum((w>>j&1)<<i for i,j in enumerate(refs))
        Q={0:1};j=0
        for g in L:
            if g[0]=="H":
                Q=V.had(Q,g[1],w>>j&1);j+=1
            else:Q={y:v*s for z,v in Q.items() for y,s in [V.monomial(z,g)]}
        A=ket(C,x,{0:1},False)
        a=sum(v*v*V.sgn(y&1) for y,v in Q.items())
        b=obs(A,A,0,1)
        assert F(a,1<<k)==F(b,16)
    return k

def witness():
    S=[("H",0),("H",1),("H",2),("D",0,1,2),("D",0,1,2),("H",0)]
    C,h,P=compile_plan(S,4)
    f=[]
    for w in range(1<<h):
        A=ket(C,w,{0:1},False)
        f.append(F(obs(A,A,0,1),16))
    assert f[0]==1 and sum(a*a for a in f)/(1<<h)==F(1,4)
    D=T.fwht(f)
    assert len([x for x in D if x])==4
    return 1<<h

if __name__=="__main__":
    print("PASS local labels:",local(),"; signed operator tables and entries:",signed_tests(),
          "; exact cross-observable tables:",square_tests(),
          "; physical-mask sample width:",physical_check(),"; witness full table:",witness())
