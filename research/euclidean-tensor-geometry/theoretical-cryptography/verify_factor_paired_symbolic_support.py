#!/usr/bin/env python3
"""Small exact symbolic paired evolution versus two literal one-copy circuits.

The reference is represented by a full integer vector here so this checker is
independent of a production stabilizer tableau. Support lifts, ANFs and pin
certificates follow the stated algorithm. Run in ordinary Python mode.
"""
from fractions import Fraction as F
from random import Random
import verify_factor_transparent_fault_frames as V

if not __debug__: raise RuntimeError("Run without -O")

Z=frozenset()
ONE=frozenset([0])
def bit(i):return frozenset([1<<i])
def mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            m=a|b
            if m in R:R.remove(m)
            else:R.add(m)
    return frozenset(R)

def eval_poly(P,p):return sum(p&m==m for m in P)&1
def product_poly(W):
    R=ONE
    for a in W:R=mul(R,a)
    return R

def readout_full(n,C,a,o):
    H=1<<sum(g[0]=="H" for g in C)
    return [F(sum(v*v*V.sgn(y&(1<<o)) for y,v in V.cols(n,C,w)[a].items()),H)
            for w in range(H)]

def project(B,i,e):
    k=1<<i
    T={}
    for x,a in B.items():
        y=x&~k
        T[y]=T.get(y,0)+(a if not (e and x&k) else -a)
    return V.omit(T)

def reset(B,i):
    return {x|b:a for x,a in B.items() for b in (0,1<<i)}

def correction(P,Q,n,i):
    for x in range(1<<n):
        if x>>i&1:continue
        if {e^x for e in P}!=Q.keys():continue
        for z in range(1<<n):
            if z>>i&1:continue
            B={e^x:a*V.sgn(e&z) for e,a in P.items()}
            if B==Q or {y:-a for y,a in B.items()}==Q:return x,z
    raise AssertionError("No real Pauli relates fair postmeasurement states")

def symbolic(n,C,a,o,J,shortcut=True):
    h=sum(g[0]=="H" for g in C)
    base=2*h+1
    allsmall=(1<<base)-1
    d=[Z]*n
    x=[Z]*n
    z=[Z]*n
    ref={a:1}
    j=t=sr=0
    while j<len(C):
        op,i,*ks=C[j]
        if op=="H":
            T=bit(t) if J>>t&1 else Z
            if shortcut and j+1<len(C) and C[j+1]==C[j]:
                U=bit(t+1) if J>>(t+1)&1 else Z
                d[i]^=T
                x[i]^=bit(h+sr);z[i]^=U
                sr+=1;j+=2;t+=2
                continue
            P,Q=project(ref,i,0),project(ref,i,1)
            if P and Q:
                assert sum(c*c for c in P.values())==sum(c*c for c in Q.values())
                a1,b1=correction(P,Q,n,i)
                Y=bit(h+sr);sr+=1
                for v in range(n):
                    if a1>>v&1:x[v]^=Y
                    if b1>>v&1:z[v]^=Y
                ref=reset(P,i)
            else:
                ref=reset(P or Q,i)
                Y=Z if P else ONE
            d[i],z[i],x[i]=Y^z[i],d[i]^T,Z
            t+=1
        elif op=="X":
            ref={a^(1<<i):b for a,b in ref.items()}
        elif op=="C":
            k=ks[0]
            ref={a^((a>>i&1)<<k):b for a,b in ref.items()}
            d[k]^=d[i];x[k]^=x[i];z[i]^=z[k]
        else:
            assert op=="D"
            ids=[i]+ks
            s=min(ref)
            B=V.basis([a^s for a in sorted(ref)])
            assert {v^s for v in V.subspace(B)}==ref.keys()
            A=[(ONE if s>>i&1 else Z)^x[i] for i in range(n)]
            for k,a in enumerate(B):
                for i in range(n):
                    if a>>i&1:A[i]^=bit(base+k)
            M=product_poly(A[j] for j in ids)^product_poly(A[j]^d[j] for j in ids)
            Q=[Z for _ in B]
            for v in sorted(M):
                b=v>>base;u=v&allsmall
                if not u or not b:continue
                if b.bit_count()>1 or u.bit_count()>2:return None,sr,u
                j1=b.bit_length()-1
                Q[j1]^=frozenset([u])
            assert all(v.bit_count()<=2 for R in Q for v in R)
            lifts=V.pivots(tuple(sum((b>>i&1)<<k for k,b in enumerate(B)) for i in range(n)))
            for j1,R in enumerate(Q):
                l=V.coor(lifts,1<<j1)
                assert l is not None
                for i in range(n):
                    if l>>i&1:z[i]^=R
            X0=sum((0 in P)<<i for i,P in enumerate(x))
            D0=sum((0 in P)<<i for i,P in enumerate(d))
            g=sum(1<<j for j in ids)
            ref={a:(-b if (((a^X0)&g==g)^((a^X0^D0)&g==g)) else b)
                 for a,b in ref.items()}
        j+=1
    assert t==h
    return d[o],sr,None

def pin(n,C,a,o,k):
    h=sum(g[0]=="H" for g in C)
    seen=set()
    def inner(J):
        if J in seen or h-J.bit_count()>k:return None
        seen.add(J)
        P,r,w=symbolic(n,C,a,o,J)
        if w is None:return J,P,r
        for a0 in range(h):
            if w>>a0&1 and J>>a0&1:
                T=inner(J^(1<<a0))
                if T is not None:return T
    return inner((1<<h)-1)

def projected_exact(g,J):
    S={}
    H=len(g)
    for d in range(H):
        A=sum(b*V.sgn(w&d) for w,b in enumerate(g))/H
        if A:S[d&J]=S.get(d&J,0)+A*A
    return S

def radical_coset(P,h,nxi,J):
    num=h+nxi
    B=[0]*num
    for m in P:
        if m.bit_count()==2:
            i,j=[i for i in range(num) if m>>i&1]
            B[i]^=1<<j;B[j]^=1<<i
    R=V.kernel(B,num)
    rank=num-len(R)
    assert rank%2==0
    M={}
    for d in V.subspace([1<<i for i in range(h) if J>>i&1]):
        if all(eval_poly(P,u)^int(0 in P)^((d&u).bit_count()&1)==0 for u in R):
            M[d]=F(1,1<<(rank//2))
    return M

def compare(n,C,a,o,J,g=None,shortcut=True):
    P,num,bad=symbolic(n,C,a,o,J,shortcut)
    if bad is not None:return False
    if g is None:g=readout_full(n,C,a,o)
    h=len(g).bit_length()-1
    for t in V.subspace([1<<i for i in range(h) if J>>i&1]):
        S=sum(x*g[w^t] for w,x in enumerate(g))/len(g)
        T=F(sum(1-2*eval_poly(P,t|(r<<h)) for r in range(1<<num)),1<<num)
        assert S==T
    assert projected_exact(g,J)==radical_coset(P,h,num,J)
    return True

def samples():
    r=Random(209007)
    checks=0;passed=0
    for t in range(88):
        n=r.randrange(2,4) if t<65 else 3
        C=[]
        if t>=65:
            if t%3==0:
                C=[("H",0),("H",1),("H",2),("D",0,1,2)]
            elif t%3==1:
                C=[("H",0),("C",0,1),("H",0),("D",0,1,2),("H",1)]
            else:
                C=[("H",0),("D",0),("H",0),("C",0,2),("H",1),("D",0,1,2)]
        for i in range(r.randrange(1,10) if t<65 else r.randrange(0,4)):
            op=r.choice(["H","H","H","D","D","X","C"])
            k={"H":1,"D":r.randrange(1,min(n,3)+1),"X":1,"C":2}[op]
            C.append((op,*r.sample(range(n),k)))
        h=sum(g[0]=="H" for g in C)
        if h>5:continue
        a,o=r.randrange(1<<n),r.randrange(n)
        g=readout_full(n,C,a,o)
        for J in range(1<<h):
            p=compare(n,C,a,o,J,g)
            checks+=1;passed+=int(p)
        exhaustive=[h-J.bit_count() for J in range(1<<h)
                    if symbolic(n,C,a,o,J)[2] is None]
        k=min(exhaustive) if exhaustive else h+1
        for j in range(h+1):
            found=pin(n,C,a,o,j)
            assert (found is not None)==(j>=k)
            if found is not None:assert h-found[0].bit_count()<=j
    return checks,passed

def exact_examples():
    C=[("H",0),("H",0),("C",0,1),("H",2),("D",2,0,1),("H",2)]
    assert compare(3,C,0,2,15)
    assert projected_exact(readout_full(3,C,0,2),15)=={5:F(1)}
    for J in range(16):
        S,E=V.search(3,C,{j for p,j in enumerate((0,1,3,5)) if J>>p&1},2)
        assert 4-len(S)>=1
    C=[("H",0),("H",1),("H",1),("H",2),("H",2),("D",0,1,2),("H",0)]
    assert compare(3,C,0,0,63)
    assert len(projected_exact(readout_full(3,C,0,0),63))==4
    assert symbolic(3,C,0,0,63,shortcut=False)[2] is not None
    C=[a for i in range(3) for a in [("H",i),("D",i),("H",i)]]+[("D",0,1,2)]
    assert pin(3,C,0,0,2) is None
    J=pin(3,C,0,0,3)[0]
    assert J==0b101010 and compare(3,C,0,0,J)
    C=[("H",0),("H",1),("H",2),("D",0,1,2),("H",0)]
    assert pin(3,C,0,0,4) is None

if __name__=="__main__":
    exact_examples()
    print("PASS projected supports and all correlations on formal-coordinate subsets:",
          samples(),"; affine-frame separation, nonlinear mask, three-pin and impossible witnesses")
