
"""Basis-free near-control recognition for real Clifford/CCZ circuits."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from random import Random
from time import monotonic
from verify_factor_fixed_affine_guard_search import affine, affine_forms, ix, lin, mul, subst, out
from verify_factor_conditional_pauli_path_rank import normal, derivative, conjugate, add_rank, exact_small
from verify_factor_exceptional_pauli_path_rank import pprod, move_pauli
from verify_factor_observable_residual_stream import packet, hadamard, deep_family

def svar(u,v,n):
    M=(1<<n)-1
    return (((u&M)&(v>>n)).bit_count()^((v&M)&(u>>n)).bit_count())&1

def mlabel(a,b,n):return a|(b<<n)

def axes(q,n):return tuple(mlabel(a,b,n) for a,b,s in q)

def flatten(U,n,t):
    C=[];G=[]
    for q in U:
        if q[0]=="T":
            G.append(tuple(conjugate(0,1<<w,0,C) for w in q[1:]))
        else:
            assert q[0] in ("H","C","CZ","P","X")
            C.append(q)
    return G,conjugate(0,1<<t,0,C)

def conflict(A,live,n):
    for i in live:
        Q=A[i];first=None
        for j in live:
            if j==i:continue
            for v in A[j]:
                r=sum(svar(u,v,n)<<k for k,u in enumerate(Q))
                if not r:continue
                if first is None:first=(r,j)
                elif first[0]!=r:return tuple(sorted(set([i,first[1],j])))
    return ()

def recognized(A,n,k):
    budget={}
    seen=0
    def visit(L,b):
        nonlocal seen
        old=budget.get(L,None)
        if old is not None and old>=b:return None
        seen+=1
        C=conflict(A,L,n)
        if not C:return L
        if b:
            for j in C:
                V=visit(tuple(i for i in L if i!=j),b-1)
                if V is not None:return V
        budget[L]=b
        return None
    L=visit(tuple(range(len(A))),k)
    return L,seen

def radical(A,I,n):
    B={}
    for j in I:
        for u in A[j]:add_rank(B,u)
    V=list(B.values());m=len(V);r=[]
    for u in V:r.append((sum(svar(u,v,n)<<j for j,v in enumerate(V)),0))
    _,D=affine(r,m)
    L=[]
    for w in D:
        y=0
        for i in ix(w):y^=V[i]
        L.append(y)
    r=sum((((y&((1<<n)-1))&(y>>n)).bit_count()&1)<<i for i,y in enumerate(L))
    e,W=affine(((r,0),),len(L))
    B=[]
    for v in W:
        g=0
        for j in ix(v):g^=L[j]
        B.append(g)
    return B

def gauge(B,n):
    V=[(b&((1<<n)-1),b>>n,0) for b in B];G=[]
    def gate(q):
        G.append(q)
        for i,v in enumerate(V):V[i]=conjugate(*v,[q])
    for j in range(len(V)):
        x,z,_=V[j]
        assert (x|z)>0 and ((x|z)&((1<<j)-1))==0
        if x:
            i=(x&-x).bit_length()-1
            for v in ix(x^(1<<i)):gate(("C",i,v))
            a,b,_=V[j];assert a==1<<i and not b&a
            for v in ix(b):gate(("CZ",i,v))
            gate(("H",i))
        else:
            i=(z&-z).bit_length()-1
            for v in ix(z^(1<<i)):gate(("C",v,i))
        if i!=j:
            gate(("C",i,j));gate(("C",j,i));gate(("C",i,j))
        assert V[j][0]==0 and V[j][1]==1<<j
        for k in range(j+1,len(V)):
            assert V[k][0]>>j&1==0
            if V[k][1]>>j&1:V[k]=pprod(V[k],V[j])
    return G

def initial_packet(n,U):
    K,s=packet([(1<<i,0) for i in range(n)],set(),n)
    for op,*g in U:
        A,Q=K
        if op=="H":K,s=hadamard(K,g[0],n)
        elif op=="CZ":K,s=packet(A,Q^{(1<<g[0])|(1<<g[1])},n)
        else:
            assert op=="C"
            i,j=g
            A=tuple((a^((1<<i) if a>>j&1 else 0),b) for a,b in A)
            R=[{1<<i} for i in range(n)];R[j]^={1<<i}
            K,s=packet(A,subst(Q,R),n)
        assert K is not None
    return K

def linear_gates(C,m):
    D=[sum((v>>i&1)<<j for j,v in enumerate(C)) for i in range(m)]
    Q=[]
    def add(c,t):
        D[t]^=D[c];Q.append(("C",c,t))
    for j in range(m):
        i=next(k for k in range(j,m) if D[k]>>j&1)
        if i!=j:add(i,j);add(j,i);add(i,j)
        for k in range(m):
            if j!=k and D[k]>>j&1:add(j,k)
    assert D==[1<<i for i in range(m)]
    return Q[::-1]

def initial_separate(K,n,d):
    M=(1<<d)-1;m=n-d
    A,Q=K;o,W=affine(A,n)
    B={};D=[]
    for w in W:
        x=w&M
        while x and x.bit_length()-1 in B:
            w^=B[x.bit_length()-1];x=w&M
        if x:B[x.bit_length()-1]=w
        else:D.append(w>>d)
    J=sorted(B)
    for i in J:
        for k in J:
            if k>i and B[k]>>i&1:B[k]^=B[i]
    H=[B[i] for i in J]
    rows=[]
    for i in range(d):
        if i in B:continue
        a=(1<<i)|sum(1<<j for j,v in zip(J,H) if v>>i&1)
        rows.append((a,(a&o).bit_count()&1))
    r=len(H);l=len(D)
    forms=affine_forms(o,H+[v<<d for v in D],0,n)
    V=subst(Q,forms)
    q0={x for x in V if x<1<<r}
    q1={x>>r for x in V if x>=(1<<r) and x&((1<<r)-1)==0}
    f=[{1<<j}^({0} if o>>j&1 else set()) for j in J]
    q=subst(q0,f)
    U=[("H",i) for i in range(l)]
    for x in q1:
        W0=tuple(ix(x))
        U.append(("P" if len(W0)==1 else "CZ",*W0))
    for x in V:
        a=x&((1<<r)-1);b=x>>r
        if a and b:
            assert x.bit_count()==2
            U.append(("W",f[a.bit_length()-1],0,b,0))
    S={}
    for x in D:assert add_rank(S,x)
    C=D.copy()
    for j in range(m):
        if add_rank(S,1<<j):C.append(1<<j)
    assert len(C)==m
    U+=linear_gates(C,m)
    for i in range(m):
        p={0} if o>>(i+d)&1 else set()
        for t,z in zip(H,f):
            if t>>(i+d)&1:p^=z
        if p:U.append(("W",p,1<<i,0,0))
    return rows,q,U

def triple_prod(P,u):
    s=(0,0,0)
    for i in ix(u):s=pprod(s,P[i])
    return s

def allowed_step(P,d):
    M=(1<<d)-1;G={};T=[]
    for u in range(1,8):
        a,b,s=triple_prod(P,u)
        if a==0 and b>>d==0 and add_rank(G,u):T.append(u)
        if len(T)==2:break
    assert len(T)==2
    x=next(u for u in range(1,8) if add_rank(G,u));T.append(x)
    R=[triple_prod(P,u) for u in T]
    a,b,s=R[-1]
    assert a&M==0
    w={0}
    for x,(_,v,f) in zip(T[:2],R[:2]):
        z=(1^f^(x.bit_count()&1))
        w=mul(w,lin(v)^({0} if z else set()))
    if not w:return []
    c=(1^s^(T[-1].bit_count()&1))
    Q=mul(w,lin(b&M)^({0} if c else set()))
    A=[]
    if Q:A.append(("DP",Q))
    if (a|b)>>d:A.append(("W",w,a>>d,b>>d,0))
    return A

def bad_options(P,d):
    T=[(F(3,4),[])]
    for x in range(1,8):
        a,b,s=triple_prod(P,x)
        c=F((-1)**(s+1+x.bit_count()),4)
        T.append((c,move_pauli(d,tuple(range(max(a.bit_length(),b.bit_length()))),a,b)))
    assert sum(abs(a) for a,b in T)==F(5,2)
    return T

def structural():
    for n,d in ((6,4),(9,4),(9,6),(12,6),(15,6)):
        t,U=deep_family(n,d)
        G,M=flatten(U,n,t);A=[axes(v,n) for v in G]
        rows=[]
        for k in range(6):
            L,c=recognized(A,n,k);rows.append((k,c,L is not None))
            if L is not None:break
        print("known circuit structural cap",n,d,len(G),rows,flush=True)

def compile_readout(n,U,t,limit):
    GG,O=flatten(U,n,t)
    A0=[axes(P,n) for P in GG]
    live,work=recognized(A0,n,limit)
    if live is None:return None,work
    good=set(live)
    B=radical(A0,live,n);d=len(B);m=n-d
    C=gauge(B,n)
    M=(1<<d)-1
    Z=conjugate(*O,C[::-1])
    G=[[conjugate(*q,C[::-1]) for q in P] for P in GG]
    K=initial_packet(n,C)
    A,q,pre=initial_separate(K,n,d)
    BR=[(F(1),pre)]
    for i,P in enumerate(G):
        opts=[(F(1),allowed_step(P,d))] if i in good else bad_options(P,d)
        BR=[(f*j,V+W) for f,V in BR for j,W in opts]
    assert len(BR)==8**(len(G)-len(good))
    T=[];C0=None
    for c,V in BR:
        D,P,R,h,W=normal(d,m,V,q)
        assert h==0
        if C0 is None:C0=W
        assert C0==W
        off=0
        for i,f in enumerate(D):
            assert f-{0}=={1<<i}
            off|=int(0 in f)<<i
        T.append((c,off,P,R))
    a,b,s=Z
    v,w,s=conjugate(a>>d,b>>d,s,C0)
    aa=a&M;bb=b&M
    h0=len(affine(A,d)[1]);mass=F(5,2)**(len(G)-len(good))
    J=[]
    for c,u,P,R in T:
        for f,z,Q,S in T:
            D0=aa^u^z
            if any((D0&p).bit_count()%2 for p,x in A):continue
            L=A.copy()
            for i,(p,q) in enumerate(zip(P,Q)):
                H=derivative(q,D0,d)^p^q
                assert all(j.bit_count()<=1 for j in H)
                L.append((sum(a for a in H if a),int(0 in H)^((v>>i)&1)))
            F0=affine(L,d)
            if F0 is None:continue
            o,W=F0
            E=derivative(S,D0,d)^R^S^lin(bb)
            for i in ix(w):E^=P[i]
            if s^((u&bb).bit_count()&1)^(c*f<0):E^={0}
            assert all(a.bit_count()<=3 for a in E)
            E=subst(E,affine_forms(o,W,0,d))
            lam=abs(c*f)*F(2)**(len(W)-h0)
            J.append((lam,len(W),E))
    assert sum(w for w,_,_ in J)<=mass**2
    return J,(len(G),len(G)-len(good),d,len(C),len(BR),len(J),work)

def direct_cycle(n,U,t):
    A=[1]+[0]*((1<<n)-1);h=0
    for op,*v in U:
        w=sum(1<<i for i in v)
        if op=="H":
            h+=1
            for x in range(len(A)):
                if not x&w:
                    y=x^w;A[x],A[y]=A[x]+A[y],A[x]-A[y]
        elif op=="X":
            A=[v for v in (A[x^w] for x in range(len(A)))]
        elif op=="C":
            u,v=[1<<i for i in v]
            for x in range(len(A)):
                if x&u and not x&v:A[x],A[x^v]=A[x^v],A[x]
        else:
            assert op in ("CZ","T","P")
            A=[-v if x&w==w else v for x,v in enumerate(A)]
    assert sum(v*v for v in A)==1<<h
    return F(sum((1-2*((x>>t)&1))*v*v for x,v in enumerate(A)),1<<h)

def near_family():
    R=Random(437)
    tested=0;cells=0;ind=0;dpos=0;fail=0
    for j in range(84):
        n=4+j%3;t=R.randrange(n);r=R.randrange(n)
        G=[]
        for k in range(8+j%12):
            a,b=R.sample(range(n),2)
            q=R.choice((("H",a),("T",*R.sample(range(n),3)),("H",b),
                        ("CZ",a,b),("C",b,a),("X",a),("P",b),("T",*R.sample(range(n),3))))
            G.append(q)
        W,M=flatten(G,n,t);A=[axes(q,n) for q in W]
        if len(A)<=8:
            val=None
            for j in range(len(A)+1):
                from itertools import combinations
                sols=[]
                for s in combinations(range(len(A)),len(A)-j):
                    K=radical(A,s,n)
                    for i in s:
                        T={}
                        ranks=sum(add_rank(T,w) for w in (*K,*A[i]))
                        if len(K)+3-ranks<2:break
                    else:sols.append(s)
                if sols:val=j;break
            assert val is not None
            # Cross-check both yes and no results around the exact optimum.
            if val:assert recognized(A,n,val-1)[0] is None
            V,_=recognized(A,n,val)
            assert V in sols;ind+=1
        Q,I=compile_readout(n,G,t,2)
        if Q is None:fail+=1;continue
        u=exact_small(Q);v=direct_cycle(n,G,t)
        assert u==v
        tested+=1;cells+=len(Q);dpos+=I[2]>0
    return tested,cells,ind,dpos,fail

def actual_gauge_control():
    R=Random(43781);results=[]
    for j in range(8):
        n=6
        V=[]
        for k in range(20):
            a,b=R.sample(range(n),2)
            V.append(R.choice((("H",a),("C",a,b),("CZ",a,b))))
        W=[("T",0,1,3),("T",1,2,4),("H",3),("H",4),
           ("T",0,1,3),("T",1,2,4),("T",3,4,0)]
        # General fixed Clifford target readout after an actually irrational
        # H layer in the gates being flattened.
        W+=[("C",0,2),("H",2)]
        t=1+(j%3)
        B,I=compile_readout(n,V+W,t,1)
        assert B is not None and I[1]==1
        a=exact_small(B);r=direct_cycle(n,V+W,t)
        assert a==r
        results.append((I[2],I[-2],str(a)))
    return results


def opposite_chart(n,d):
    from collections import Counter
    t,U=deep_family(n,d)
    GG,_=flatten(U,n,t);A=[axes(x,n) for x in GG];T=[Counter(),Counter()]
    for j,K in enumerate(A):
        mask=(1<<n)-1
        if all(x<=mask for x in K):v=0
        else:
            assert all(x&mask==0 for x in K)
            v=1
        w=sum(x&mask if v==0 else x>>n for x in K)
        assert w.bit_count()==3
        T[v][w]+=1
    lo=sum(min(k,T[1][w]) for w,k in T[0].items());hi=min(map(lambda C:sum(C.values()),T))
    if d==6:assert lo==hi==n
    return len(A),lo,hi

def rank_three_exact(n,d):
    # Independent specialized exact check for the pure-X/pure-Z normal form.
    from collections import Counter
    import numpy as np
    t,U=deep_family(n,d);GG,_=flatten(U,n,t);A=[axes(x,n) for x in GG]
    M=(1<<n)-1;C=[Counter(),Counter()]
    for q in A:
        if all(s<=M for s in q):C[0][sum(q)]+=1
        else:
            assert all(x&M==0 for x in q)
            C[1][sum(x>>n for x in q)]+=1
    best=0
    for i in range(0,3**n,65536):
        S=np.arange(i,min(3**n,i+65536),dtype=np.uint64)
        X=np.zeros(len(S),dtype=np.uint64);Z=X.copy()
        for k in range(n):
            a=(S//(3**k))%3
            X|=(a==0).astype(np.uint64)<<k
            Z|=(a==1).astype(np.uint64)<<k
        w=np.zeros(len(S),dtype=np.int32)
        for v,(a,b) in enumerate(((X,Z),(Z,X))):
            for u,q in C[v].items():
                w+=q*((b&u)==0)*(np.bitwise_count(a&u)>=2)
        best=max(best,int(w.max()))
    return len(A)-best

if __name__=="__main__":
    x=near_family();assert x==(84,23029,84,83,0)
    print("minimum bad budget and direct circuits",x,flush=True)
    print("scrambled data bases with one exceptional cube",actual_gauge_control(),flush=True)
    structural()
    for n,d in ((6,4),(9,4),(9,6),(12,6),(15,6),(15,16),(18,10)):
        a=opposite_chart(n,d)
        exact=rank_three_exact(n,d) if n<=12 or (n,d)==(15,16) else None
        if exact is not None:assert a[1]<=exact<=a[2]
        print("pure X/Z chart exact or bounds",n,d,a,exact,flush=True)
    print("basis-free Pauli cube compiler: PASS",flush=True)
