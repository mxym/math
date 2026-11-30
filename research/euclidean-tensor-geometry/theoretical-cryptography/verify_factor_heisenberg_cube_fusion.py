#!/usr/bin/env python3
"""Exact tests for the Clifford gap at the first Pauli-cube departure."""
if not __debug__:
    raise RuntimeError("Run in ordinary Python mode.")
from collections import Counter
from fractions import Fraction as F
from random import Random
from verify_factor_fixed_affine_guard_search import ix
from verify_factor_conditional_pauli_path_rank import conjugate
from verify_factor_exceptional_pauli_path_rank import pprod
from verify_factor_pauli_cube_control_compiler import axes,flatten,triple_prod,svar,direct_cycle

def par(a):return a.bit_count()&1
def lab(P,n):
    a,b,s=P;return a|(b<<n)
def sigma(P):
    return (-1)**P[2]
def subgroup(P,n):
    G={}
    for x in range(8):
        a,b,s=triple_prod(P,x)
        G[a|(b<<n)]=(a,b,s^par(x))
    assert len(G)==8
    return G

def pauli_exp(P,n):
    D=subgroup(P,n)
    return {u:3 if u==0 else -sigma(z) for u,z in D.items()}
def data(P,Q,n):
    A=subgroup(P,n);B=subgroup(Q,n);D=A.keys()&B.keys()
    return len(D).bit_length()-1,all(A[v][2]==B[v][2] for v in D)
def rawmul(P,Q,n):
    M=(1<<n)-1;I=pauli_exp(P,n);J=pauli_exp(Q,n);R={}
    for a,b in I.items():
        for c,d in J.items():
            z=a^c;sg=(-1)**par((a>>n)&(c&M))
            R[z]=R.get(z,0)+b*d*sg
    return {z:c for z,c in R.items() if c}
def expected(d,ok):
    A=Counter()
    if ok:
        k=1<<d
        for c,i in ((8+k,1),(8-k,k-1),(abs(4-k),2*(8-k)),(k,(1<<(6-d))-16+k)):
            if c and i:A[c]+=i
    else:
        assert d
        A[8]=1<<(d-1);A[4]=2*(8-(1<<d))
    return A
def max_overlap_sq(S):
    c=sorted((k for k,v in S.items() for _ in range(v)),reverse=True)
    n=len(c)
    return max(F(sum(c[:1<<i])**2,256*(1<<i)) for i in range(0,n.bit_length()+1))

def applytab(table,P):
    a,b,s=P;D=(0,0,s);n=len(table)//2
    for i in ix(a):D=pprod(D,table[i])
    for i in ix(b):D=pprod(D,table[i+n])
    return D

def candidateQ(P,T,n):
    L={lab(triple_prod(P,x),n):x for x in range(8)}
    mask=[];phase=[]
    for q in T:
        k=L.get(lab(q,n))
        if k is None:return None
        mask.append(k);phase.append(q[2]^triple_prod(P,k)[2])
    sign=[int(x==7)^int(all(par(a&x)^b for a,b in zip(mask,phase))) for x in range(8)]
    assert sum(sign)%2==0
    return sign

def cliff_update(table,P,n):
    T=tuple(applytab(table,q) for q in P)
    f=candidateQ(P,T,n)
    if f is None:return None,data(P,T,n)
    A=[]
    for q in table:
        h=sum(svar(lab(q,n),lab(x,n),n)<<i for i,x in enumerate(P))
        z=f[0]^f[h]
        c=sum((z^f[1<<i]^f[(1<<i)^h])<<i for i in range(3))
        R=triple_prod(P,c)
        A.append(pprod(q,(R[0],R[1],z^R[2])))
    return A,None

def profile(n,U,t):
    G,O=flatten(U,n,t)
    M=[(1<<i,0,0) for i in range(n)]+[(0,1<<i,0) for i in range(n)]
    T=[(a,b,svar(lab(x,n),lab(O,n),n)) for x in M for a,b,c in (x,)]
    for j,P in enumerate(reversed(G)):
        A,D=cliff_update(T,P,n)
        if A is None:
            O0=axes(P,n);O1=axes(tuple(applytab(T,q) for q in P),n)
            q=sum(svar(a,b,n) for a in O0 for b in O1)
            return len(G),j,(*D,bool(q))
        T=A
    return len(G),len(G),None

def fixtures():
    R=Random(440);count=Counter()
    for n in (3,4,5,6):
        for z in range(350):
            P=tuple((0,1<<i,R.randrange(2)) for i in range(3))
            U=[]
            for _ in range(z%19):
                a,b=R.sample(range(n),2)
                U.append(R.choice((("H",a),("C",a,b),("CZ",a,b),("P",a),("X",a))))
            Q=tuple(conjugate(0,1<<i,R.randrange(2),U) for i in range(3))
            d,c=data(P,Q,n);count[d,c]+=1
            D=rawmul(P,Q,n)
            assert Counter(map(abs,D.values()))==expected(d,c)
            assert sum(a*a for a in D.values())==256
            if d<3:assert max_overlap_sq(expected(d,c))<=F(25,32)
            else:assert max_overlap_sq(expected(d,c))==1
    assert len(count)==7
    for d,c in sorted(count):
        print("type, replayed pairs, normalized squared overlap upper",(d,c),count[d,c],max_overlap_sq(expected(d,c)),flush=True)
    return sum(count.values())


def independent_matrices():
    import numpy as np
    R=Random(440008);ok=no=0
    for n in (3,4,5):
        N=1<<n
        I=np.eye(N,dtype=np.int64)
        def Pm(q):
            a,b,s=q;M=np.zeros((N,N),dtype=np.int64)
            for x in range(N):M[x^a,x]=(-1)**(s^par(b&x))
            return M
        basis=[(1<<i,0,0) for i in range(n)]+[(0,1<<i,0) for i in range(n)]
        for i in range(100):
            p=tuple((0,1<<j,R.randrange(2)) for j in range(3))
            U=[];K=I.copy();h=0
            for j in range(i%11):
                a,b=R.sample(range(n),2)
                ops=(("C",a,b),("H",a),("P",a),("CZ",a,b),("X",a))
                op,*g=R.choice(ops);U.append((op,*g))
                if op=="H":
                    T=K.copy();h+=1
                    for x in range(N):
                        if x>>a&1:continue
                        y=x^(1<<a);T[x]=K[x]+K[y];T[y]=K[x]-K[y]
                    K=T
                elif op=="X":K=K[[x^(1<<a) for x in range(N)]]
                elif op=="C":K=K[[x^((x>>a&1)<<b) for x in range(N)]]
                else:
                    for x in range(N):
                        if x>>a&1 and (op=="P" or x>>b&1):K[x]*=-1
            tab=[conjugate(*q,U) for q in basis]
            assert all(np.array_equal(K.T@Pm(q)@K,(1<<h)*Pm(v)) for q,v in zip(basis,tab))
            table,result=cliff_update(tab,p,n)
            # Direct computational-basis cube G, no Pauli expansion used.
            C0=I.copy()
            for x in range(N):
                if all((x>>j&1)^p[j][2] for j in range(3)):C0[x,x]=-1
            L=C0@K@C0
            D=[L.T@Pm(q)@L for q in basis]
            # Check Clifford from the matrix normalizer definition.
            def ispauli(A):
                nz=np.flatnonzero(A[:,0])
                if len(nz)!=1:return False
                a=int(nz[0]);v=A[a,0]
                if abs(v)!=(1<<h):return False
                b=sum((A[a^(1<<j),1<<j]!=v)<<j for j in range(n))
                return np.array_equal(A,(1<<h)*Pm((a,b,int(v<0))))
            truth=all(ispauli(X) for X in D)
            assert (table is not None)==truth
            if table is not None:
                assert all(np.array_equal(X,(1<<h)*Pm(v)) for X,v in zip(D,table))
                ok+=1
            else:no+=1
    print("independent computational-matrix normalizer checks",ok,no,flush=True)
    return ok,no


def quadratic_conjugation(P,f,q,n):
    h=sum(svar(lab(q,n),lab(x,n),n)<<i for i,x in enumerate(P))
    z=f[0]^f[h]
    c=sum((z^f[1<<i]^f[(1<<i)^h])<<i for i in range(3))
    R=triple_prod(P,c)
    return pprod(q,(R[0],R[1],z^R[2]))

def commutes(P,Q,n):
    if not data(P,Q,n)[1]:return True
    return all(not svar(u,v,n) for u in axes(P,n) for v in axes(Q,n))

def merge(P,Q,n):
    d,c=data(P,Q,n)
    if d==3:return 1,(P,candidateQ(P,Q,n))
    if d!=2 or not c or not commutes(P,Q,n):return 0,None
    A=subgroup(P,n);B=subgroup(Q,n)
    J=sorted((A.keys()&B.keys())-{0})[:2]
    assert len(J)==2
    S=[A[v] for v in J]
    u=next(A[v] for v in A.keys()-B.keys())
    w=next(B[v] for v in B.keys()-A.keys())
    return 2,tuple((a,b,s^1) for a,b,s in S)+(pprod(u,w),)

def simplify(W,T,n):
    D=[];counts=[0,0]
    while True:
        found=None
        for i,P in enumerate(W):
            for j in range(i+1,len(W)):
                Q=W[j]
                d,R=merge(P,Q,n)
                if not d:continue
                Z=W[i+1:j]
                if all(commutes(P,X,n) for X in Z):a,b=W[:i]+Z,W[j+1:]
                elif all(commutes(Q,X,n) for X in Z):a,b=W[:i],Z+W[j+1:]
                else:continue
                found=(d,R,a,b);break
            if found:break
        if not found:return W,T,D,counts
        d,R,a,b=found;counts[d-1]+=1
        if d==2:
            W=a+[R]+b
        else:
            P,f=R
            assert f is not None
            if any(f):
                T=[quadratic_conjugation(P,f,q,n) for q in T]
                a=[tuple(quadratic_conjugation(P,f,q,n) for q in C) for C in a]
                D.append((P,f))
            W=a+b

def matword(A,B,n):
    R={};M=(1<<n)-1
    for u,a in A.items():
        for v,b in B.items():
            i=u^v
            R[i]=R.get(i,0)+a*b*((-1)**par((u>>n)&(v&M)))
    return {i:x for i,x in R.items() if x}
def exp4(P,n):
    return {i:F(c,4) for i,c in pauli_exp(P,n).items()}
def expq(P,f,n):
    S={}
    for u in range(8):
        a,b,s=triple_prod(P,u)
        S[lab((a,b,s),n)]=F(sum((-1)**(f[x]^par(x&u)^s) for x in range(8)),8)
    return {i:c for i,c in S.items() if c}

def observation(n,U,t,validate=False):
    G,O=flatten(U,n,t)
    B=[(1<<i,0,0) for i in range(n)]+[(0,1<<i,0) for i in range(n)]
    T=[(a,b,svar(lab(q,n),lab(O,n),n)) for q in B for a,b,_ in (q,)]
    direct=K={lab(O,n):F((-1)**O[2])};W=[];stats=[0,0];peak=0
    for P in reversed(G):
        if validate:
            Q=exp4(P,n);direct=matword(matword(Q,direct,n),Q,n)
        Q=tuple(applytab(T,q) for q in P)
        W,T,D,c=simplify([Q]+W+[P],T,n)
        for i,j in enumerate(c):stats[i]+=j
        peak=max(peak,len(W))
        if validate:
            for L,f in D:K=matword(K,expq(L,f,n),n)
            R=K.copy()
            for L in W:R=matword(R,exp4(L,n),n)
            assert R==direct
    return len(G),len(W),peak,*stats

def observe_test():
    g=Random(440041);m=0;k=0;u=0
    for j in range(36):
        n=3+j%2;U=[]
        for i in range(1+j%9):
            R=g.sample(range(n),3)
            U.append(("T",*R))
            a,b=g.sample(range(n),2)
            U += [g.choice((("H",a),("C",a,b),("CZ",a,b),("P",a),("X",a))) for _ in range(j%4)]
        r=observation(n,U,j%n,True);m+=1;k+=r[-2];u+=r[-1]
    assert m==36 and k>0 and u>0
    print("independent complete Pauli observable identities",m,k,u,flush=True)
    return True


def long_invariant():
    for m in (2,128):
        n=3+m;U=[("H",i) for i in range(n)];raw=[]
        for i in range(m):
            w=3+i
            A=[("H",1),("CZ",0,1)]
            B=[("H",2),("H",w),("CZ",0,2)]
            U+=A[::-1]+[("T",1,2,w)]+A+B[::-1]+[("T",1,2,w)]+B
            raw.extend((tuple(axes(P,n)) for P in (
                ((1<<1,1,0),(0,1<<2,0),(0,1<<w,0)),
                ((1<<2,1,0),(0,1<<1,0),(1<<w,0,0)),
            )))
        U += [("T",0,1,2),("H",0)]
        for i in range(m):
            A,B=raw[2*i:2*i+2]
            vals={sum((sum(svar(a,b,n) for j,b in enumerate(B) if u>>j&1)&1)<<k
                      for k,a in enumerate(A)) for u in range(8)}
            assert len(vals)==8
            assert svar(A[0],1,n) and svar(B[0],1,n)
        L=observation(n,U,0,validate=m==2)
        assert L[:3]==(2*m+1,0,0)
        if m==2:assert direct_cycle(n,U,0)==F(1,2)
        print("long exact observable invariant, width, pairs, rewrite stats",n,m,L,flush=True)
    return True

if __name__=="__main__":
    assert fixtures()==1400
    checks=independent_matrices();assert min(checks)>30
    assert observe_test()
    assert long_invariant()
    from verify_factor_observable_residual_stream import deep_family
    for n,d in ((6,6),(9,6),(12,6),(15,16),(18,10),(24,6)):
        t,U=deep_family(n,d)
        print("frozen Clifford backward prefix",n,d,profile(n,U,t),flush=True)
        if n in (6,9,15,18):print("observable cube rewrite",n,d,observation(n,U,t),flush=True)
    print("Pauli-cube Clifford gap: PASS",flush=True)
