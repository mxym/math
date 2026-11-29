#!/usr/bin/env python3
"""Binary vector-stabilizer and independent physical-frame checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__: raise RuntimeError("Run without -O")
def sgn(x): return 1-2*(x.bit_count()&1)
def omit(V):return {x:c for x,c in V.items() if c}

def had(A,i,w):
    B=defaultdict(int)
    b=1<<i
    for x,c in A.items():
        y=x&~b
        B[y]+=c
        B[y|b]+=c*(-1 if bool(x&b)^bool(w) else 1)
    return omit(B)

def monomial(x,g):
    kind,*s=g
    if kind=="X": return x^(1<<s[0]),1
    if kind=="C": return x^(((x>>s[0])&1)<<s[1]),1
    m=sum(1<<i for i in s)
    return x,1-2*(x&m==m)

def cols(n,C,w):
    U=[]
    for a in range(1<<n):
        A={a:1}
        j=0
        for g in C:
            if g[0]=="H":
                A=had(A,g[1],w>>j&1);j+=1
            else:
                A={y:c*t for x,c in A.items() for y,t in [monomial(x,g)]}
        U.append(A)
    return U

def bv(B,x):
    y=0
    while x:
        l=x&-x
        y^=B[l.bit_length()-1]
        x^=l
    return y

def eye(n):return tuple(1<<i for i in range(n))
def mm(A,B):return tuple(bv(A,b) for b in B)

def pivots(B):
    D={}
    for k,v in enumerate(B):
        w=1<<k
        while v:
            b=v.bit_length()-1
            if b not in D:
                D[b]=v,w
                break
            x,y=D[b]
            v^=x;w^=y
    return D

def coor(D,v):
    w=0
    while v:
        b=v.bit_length()-1
        if b not in D:return None
        x,y=D[b]
        v^=x;w^=y
    return w

def basis(B):
    D=pivots(B)
    # The elimination vectors themselves form a valid basis.
    return [v for v,w in D.values()]

def kernel(rows,n):
    B={}
    for v in rows:
        while v:
            b=v.bit_length()-1
            if b not in B:
                B[b]=v
                break
            v^=B[b]
    out=[]
    for i in range(n):
        if i in B: continue
        w=1<<i
        for j in sorted(B):
            w|=((B[j]&w).bit_count()&1)<<j
        assert not any((a&w).bit_count()&1 for a in rows)
        out.append(w)
    return out

def subspace(B):
    out=[0]
    for x in B:out.extend([x^v for v in out])
    return out

def prod_mats(A,d,u):
    X=eye(d)
    for i,M in enumerate(A):
        if u>>i&1:X=mm(X,M)
    return X

def stab(R,v,d):
    if not v:return list(eye(len(R)))
    O=[v]
    while True:
        W=basis(O+[bv(A,w) for A in R for w in O])
        if len(W)==len(O):break
        O=W
    P=pivots(O)
    n=len(O)
    R=[tuple(coor(P,bv(A,w)) for w in O) for A in R]
    B=[]
    while len(B)<n:
        B1=B.copy()
        for e in eye(n):
            if coor(pivots(B1),e) is None:B1.append(e)
        D=pivots(B1)
        a=len(B)
        rows=[]
        for A in R:
            diffs=[coor(D,bv(A,w)^w)>>a for w in B1[a:]]
            rows += [sum((v>>j&1)<<k for k,v in enumerate(diffs)) for j in range(n-a)]
        Q=kernel(rows,n-a)
        assert Q
        B.append(bv(B1[a:],Q[0]))
    D=pivots(B)
    A=[tuple(coor(D,bv(X,q)) for q in B) for X in R]
    assert all(x>>(i+1)==0 and (x>>i&1) for X in A for i,x in enumerate(X))
    S=list(eye(len(R)))
    for k in range(1,n):
        B=[prod_mats(A,n,u) for u in S]
        rows=[sum((X[i+k]>>i&1)<<j for j,X in enumerate(B)) for i in range(n-k)]
        S=[bv(S,w) for w in kernel(rows,len(S))]
    return S

def anf(T,n):
    T=T[:]
    for j in range(n):
        for x in range(1<<n):
            if x>>j&1:T[x]^=T[x^(1<<j)]
    return frozenset(x for x,v in enumerate(T) if v)
def val(Q,x):return sum(x&q==q for q in Q)&1
def ident(n):return (eye(n),0,frozenset())
def apply(E,y):
    A,b,Q=E
    return bv(A,y)^b,val(Q,y)
def frame_mul(E,F,n):
    A,b,Q=E
    C,d,P=F
    return mm(A,C),bv(A,d)^b,anf([val(P,y)^val(Q,bv(C,y)^d) for y in range(1<<n)],n)-{0}
def frame_prod(E,n,u):
    M=ident(n)
    for i,A in enumerate(E):
        if u>>i&1:M=frame_mul(M,A,n)
    return M
def col_polar(Q,x):
    ans=0
    for m in Q:
        if m.bit_count()!=2:continue
        a=m&-m
        b=m^a
        if a&x:ans^=b
        if b&x:ans^=a
    return ans
def dual(A,n):
    # A^(-T) in columns, from the rows of its ordinary inverse.
    Y={bv(A,v):v for v in range(1<<n)}
    B=[Y[1<<i] for i in range(n)]
    return tuple(sum((b>>i&1)<<j for j,b in enumerate(B)) for i in range(n))
def axis_mat(E,n):
    A,b,Q=E
    AT=dual(A,n)
    return tuple(A[i]|(bv(AT,col_polar(Q,1<<i))<<n) for i in range(n))+tuple(x<<n for x in AT)

def conj_frame(E,g,n):
    A,b,Q=E
    op,*ks=g
    if op in ["X","C"]:
        B=[]
        ref=monomial(apply(E,monomial(0,g)[0])[0],g)[0]
        for i in range(n):
            B.append(monomial(apply(E,monomial(1<<i,g)[0])[0],g)[0]^ref)
        P=anf([val(Q,monomial(y,g)[0]) for y in range(1<<n)],n)-{0}
        return tuple(B),ref,P
    if op=="H":
        i=ks[0];f=1<<i
        assert A[i]==f
        L=col_polar(Q,f)
        c=(f in Q)
        B=tuple(((v&~f)|((L>>j&1)<<i)) if i!=j else f for j,v in enumerate(A))
        b1=(b&~f)|(int(c)<<i)
        def p(y):
            t=y&~f
            return val(Q,t)^(((bv(A,t)^b)>>i&1)*((y>>i&1)^c^((L&t).bit_count()&1)))
        return B,b1,anf([p(y) for y in range(1<<n)],n)-{0}
    m=sum(1<<i for i in ks)
    P=anf([val(Q,y)^(y&m==m)^((bv(A,y)^b)&m==m) for y in range(1<<n)],n)-{0}
    assert all(w.bit_count()<=2 for w in P)
    return A,b,P

def tensor_rep(A,n):
    ts=[x for x in range(1<<n) if x.bit_count()==3]
    cols=[]
    for T in ts:
        M=anf([int(bv(A,y)&T==T) for y in range(1<<n)],n)
        cols.append(sum((t in M)<<j for j,t in enumerate(ts)))
    return tuple(cols)

def search(n,C,marked,out):
    S=[];E=[]
    t=0
    def cut(R,v,dim):
        nonlocal S,E
        L=stab(R,v,dim)
        S=[bv(S,u) for u in L]
        E=[frame_prod(E,n,u) for u in L]
    for j,g in enumerate(C):
        op,*ks=g
        if op=="H":
            i=ks[0]
            if j in marked:
                cut([axis_mat(e,n) for e in E],1<<i,2*n)
            else:
                cut([e[0] for e in E],1<<i,n)
        elif op=="D" and len(ks)==3 and any(e[0]!=eye(n) for e in E):
            ts=[x for x in range(1<<n) if x.bit_count()==3]
            v=1<<ts.index(sum(1<<i for i in ks))
            cut([tensor_rep(e[0],n) for e in E],v,len(ts))
        E=[conj_frame(e,g,n) for e in E]
        if j in marked:
            assert op=="H"
            S.append(1<<t)
            E.append((eye(n),0,frozenset([1<<ks[0]])))
            t+=1
    cut([axis_mat(e,n) for e in E],1<<(n+out),2*n)
    return S,E

def direct_frame(U,W,h,n,axis=None):
    # Error unitary U W^T via literal integer column numerators.
    norm=1<<h
    A=[]
    signs=[]
    for i in range(1<<n):
        s=defaultdict(int)
        for c,C in enumerate(W):
            if i in C:
                for j,v in U[c].items():
                    s[j]+=v*C[i]
        s=omit(s)
        if len(s)!=1:return None
        x,a=next(iter(s.items()))
        assert abs(a)==norm
        A.append(x)
        signs.append(a<0)
    b=A[0]
    L=tuple(A[1<<i]^b for i in range(n))
    if any(bv(L,y)^b!=x for y,x in enumerate(A)):return None
    Z=anf(signs,n)-{0}
    if any(z.bit_count()>2 for z in Z):return None
    if axis is not None and any((x^y^b)>>axis&1 for y,x in enumerate(A)):return None
    return L,b,Z

def brute(n,C,marked,out):
    H=[j for j,g in enumerate(C) if g[0]=="H"]
    Q={}
    for w in range(1<<len(marked)):
        w2=0
        k=0
        for i,j in enumerate(H):
            if j in marked:
                w2|=(w>>k&1)<<i;k+=1
        for j,g in enumerate(C):
            h=sum(v[0]=="H" for v in C[:j+1])
            F=direct_frame(cols(n,C[:j+1],w2),cols(n,C[:j+1],0),h,n,
                           axis=g[1] if j in marked else None)
            if F is None:break
        else:
            if all(max((v>>out)&1,0)==(int(i==out)) for i,v in enumerate(F[0])):
                Q[w]=F
    return Q

def gate_tests():
    rnd=Random(205117)
    total=cnt=0
    for i in range(56):
        n=rnd.randrange(2,5)
        C=[]
        for j in range(rnd.randrange(4,10)):
            op=rnd.choice(["H","H","D","D","C","X"])
            k={"H":1,"D":rnd.randrange(1,min(n,3)+1),"C":2,"X":1}[op]
            C.append((op,*rnd.sample(range(n),k)))
        if sum(g[0]=="H" for g in C)>5:continue
        marked={j for j,g in enumerate(C) if g[0]=="H" and rnd.getrandbits(1)}
        out=rnd.randrange(n)
        Q=brute(n,C,marked,out)
        S,E=search(n,C,marked,out)
        assert set(subspace(S))==Q.keys()
        for u in range(1<<len(S)):
            assert frame_prod(E,n,u)==Q[bv(S,u)]
            total+=1
        cnt+=1
    for b in (1,2,3):
        C=[("H",i) for i in range(1,b+1) for _ in (0,1)]+[
            ("D",0,i,b+i) for i in range(1,b+1)]+[("H",0)]
        H={j for j,g in enumerate(C) if g[0]=="H"}
        A,_=search(2*b+1,C,H,1)
        D,E=search(2*b+1,C,H-{len(C)-1},1)
        assert len(H)-len(A)==b and len(H)-1-len(D)==0
        assert any(e[0]!=eye(2*b+1) for e in E)
    for pair,want in (((3,4),1),((2,3),2)):
        C=[("H",1),("H",1),("D",0,1,2),("H",0),("D",0,*pair)]
        S,E=search(5,C,{0,1},1)
        Q=brute(5,C,{0,1},1)
        assert len(S)==want
        assert Q=={bv(S,u):frame_prod(E,5,u) for u in range(1<<len(S))}
    return cnt,total

def stab_tests():
    rnd=Random(205270)
    n0=0
    for _ in range(120):
        a,b,n=rnd.randrange(1,5),rnd.randrange(1,6),rnd.randrange(1,9)
        d=a+b
        # Conjugate square-zero commuting generators with a random invertible map.
        B=[]
        while len(B)<d:
            v=rnd.randrange(1,1<<d)
            if coor(pivots(B),v) is None:B.append(v)
        D=pivots(B)
        R=[]
        for i in range(n):
            M=tuple((1<<j)^(rnd.randrange(1<<a) if j>=a else 0) for j in range(d))
            R.append(tuple(bv(B,bv(M,coor(D,e))) for e in eye(d)))
        v=rnd.randrange(1<<d)
        S=stab(R,v,d)
        assert set(subspace(S))=={s for s in range(1<<n) if bv(prod_mats(R,d,s),v)==v}
        n0+=1
    for k in (2,3,4):
        d=1<<k
        for trial in range(12):
            B=[]
            while len(B)<d:
                v=rnd.randrange(1,1<<d)
                if coor(pivots(B),v) is None:B.append(v)
            D=pivots(B)
            shifts=[1<<j for j in range(k)]+[rnd.randrange(d) for _ in range(2)]
            Rs=[tuple(bv(B,bv(tuple(1<<(j^u) for j in range(d)),coor(D,e)))
                      for e in eye(d)) for u in shifts]
            v=rnd.randrange(1<<d)
            S=stab(Rs,v,d)
            assert set(subspace(S))=={s for s in range(1<<len(Rs))
                                      if bv(prod_mats(Rs,d,s),v)==v}
            n0+=1
    return n0

if __name__=="__main__":
    print("PASS",stab_tests(),"binary vector stabilizers;",gate_tests(),
          "full-frame direct matrix circuits/safe patterns; three marking separations and two cubic tensor restrictions")
