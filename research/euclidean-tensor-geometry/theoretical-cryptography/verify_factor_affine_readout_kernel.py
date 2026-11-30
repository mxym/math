"""Structured backward observable through affine signed kernels."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from random import Random
from time import monotonic
from verify_factor_fixed_affine_guard_search import affine, affine_forms, ix, mul, gauss, subst, out, lin
from verify_factor_observable_residual_stream import (
    packet, insert, direct_turn, packet_vector, dot_fast, apply_pauli_fast, pauli_effect,
    prefix_at, deep_family, omp, exact_from_zero
)

def phase_kernel(A,P,n,deg=3):
    B=affine(A,n)
    if B is None:return None,0
    o,V=B
    X=[(w&-w).bit_length()-1 for w in V]
    free=set(X)
    R=tuple((sum(1<<j for j,v in zip(X,V) if v>>i&1)|(1<<i),o>>i&1)
             for i in range(n) if i not in free)
    Q=subst(P,affine_forms(o,V,0,n))
    assert all(x.bit_count()<=deg for x in Q)
    key=R,frozenset(sum(1<<X[i] for i in ix(x)) for x in Q if x)
    return key,1-2*int(0 in Q)

def h_cubic(K,i,n):
    A,P=K;v=1<<i
    # Fourier with unnormalized (1,1;1,-1) matrix.
    e=next(((a,b) for a,b in A if a&v),None)
    if e is not None:
        a,b=e
        L=lin(a^v)^({0} if b else set())
        S=[L if j==i else {1<<j} for j in range(n)]
        p=subst(P,S)^mul({v},L)
        B=tuple((d^a,z^b) if d&v else (d,z) for d,z in A if (d,z)!=e)
        return phase_kernel(B,p,n)
    L={p^v for p in P if p&v}
    if any(p.bit_count()>1 for p in L):
        # K already in canonical free coordinates. In that case the graph of
        # L on the old affine support is not affine.
        return None,0
    B=A+((v|sum(x for x in L if x),int(0 in L)),)
    J,s=phase_kernel(B,{p for p in P if not p&v},n)
    assert J is not None
    return J,2*s

def affine_readout(U,n,t,axis_retry=True,keep_cubic=True):
    B=tuple(((1<<j)|(1<<(j+n)),0) for j in range(n))
    R,s=phase_kernel(B,{1<<t},2*n);val=F(s);applied=0;peak=2*n+1;noncliff=0
    for k in range(len(U)-1,-1,-1):
        v,*w=U[k]
        if v=="H":
            choices=(w[0],w[0]+n)
            for i,j in (choices,choices[::-1]) if axis_retry else (choices,):
                J,a=h_cubic(R,i,2*n)
                if J is None:continue
                K,b=h_cubic(J,j,2*n)
                if K is not None:break
            else:return None,(applied,peak,noncliff,k)
            R=K;val*=F(a*b,2)
        else:
            assert v in ("P","C","T") and len(w) in (1,2,3)
            x=sum(1<<i for i in w)
            E,P=R
            K,b=phase_kernel(E,P^{x,x<<n},2*n)
            nc=any(p.bit_count()==3 for p in K[1])
            if nc and not keep_cubic:return None,(applied,peak,noncliff,k)
            noncliff+=int(nc);R=K;val*=b
        applied+=1;peak=max(peak,len(R[0])+len(R[1]))
    return (R,val),(applied,peak,noncliff,-1)

def kernel_apply(O,K,n):
    (B,Q),a=O
    if any(v.bit_count()>2 for v in Q):raise ValueError("cubic cut requires boundary contraction")
    A,P=K;R=B+A;Q=Q^P
    J,b=phase_kernel(R,Q,2*n,2);a*=b
    if J is None:return None,F(0)
    for i in range(n):
        # Exactly the x_i-zero output row of an unnormalized Hadamard
        # over the summed input bit (does not change the physical multiplier).
        J,b=h_cubic(J,i,2*n);assert J is not None;a*=b
        R,Q=J
        J,b=phase_kernel(R+((1<<i,0),),Q,2*n,2);a*=b
        if J is None:return None,F(0)
    R,Q=J
    assert all((u&((1<<n)-1))==0 for u in Q)
    T,s=packet(tuple((u>>n,b) for u,b in R if u>>n),{u>>n for u in Q},n)
    return T,a*s

def kernel_moment(R,Q,O,n,h):
    J={}
    for x,c in Q.items():
        B,a=kernel_apply(O,x,n);insert(J,B,a*c)
    return F(dot_fast(R,J,n),1<<h),len(J)

def kernel_checks():
    rng=Random(424);normal=0;extra=0;iterations=0;failed=0
    for j in range(140):
        n=3+j%3;t=rng.randrange(n)
        U=[rng.choice((("H",rng.randrange(n)),("P",rng.randrange(n)),("T",*rng.sample(range(n),3))))
            for k in range(1+j%16)]
        O,S=affine_readout(U,n,t)
        if O is None:
            failed+=1;continue
        (A,Q),w=O
        OC,S0=affine_readout(U,n,t,True,False)
        if OC is None:extra+=1
        for x in range(1<<n):
            V=[int(y==x) for y in range(1<<n)];h=0
            for g in U+[("P",t)]+U[::-1]:
                V=direct_turn(V,g);h+=g[0]=="H"
            assert h%2==0
            for y,u in enumerate(V):
                z=x|(y<<n)
                a=int(all((v&z).bit_count()%2==b for v,b in A))
                assert F(u,1<<(h//2))==a*w*(1-2*out(Q,z))
                iterations+=1
        if any(x.bit_count()==3 for x in Q):continue
        for rep in range(3):
            AA=[(rng.randrange(1<<n),rng.randrange(2)) for i in range(j%3)]
            PP={1<<i|1<<k for i in range(n) for k in range(i,n) if rng.randrange(5)==0}
            L,s=packet(AA,PP,n)
            if L is None:continue
            J,b=kernel_apply(O,L,n);assert J is not None
            V=packet_vector(L,n);z=0
            for g in U+[("P",t)]+U[::-1]:
                V=direct_turn(V,g);z+=g[0]=="H"
            assert [b*a for a in packet_vector(J,n)]==[F(a,1<<(z//2)) for a in V]
            normal+=1
    return normal,extra,iterations,failed

def revival_control(m):
    n=2*m+1;t=0
    D=[("T",0,a,a+m) for a in range(1,m+1)]
    U=D+[("H",t)]
    J,S=affine_readout(U,n,t)
    assert J is not None and S[0]==m+1
    # Exact prefix packets for D|+...+>. Physical global 2^(-n/2).
    I,s=packet(((1,0),),set(),n);assert s==1
    A,s=packet(((1,1),),{(1<<a)|(1<<(a+m)) for a in range(1,m+1)},n);assert s==1
    R={I:F(1),A:F(1)}
    a,z=kernel_moment(R,R,J,n,n)
    assert a==1 and z==2
    P,e=pauli_effect(U,n,t,50000)
    if m<=7:
        assert len(P)==4**m and e==m and set(map(abs,P.values()))=={1}
        for g,b in (P.items() if m<=4 else list(P.items())[::73]):
            M={}
            for K,u in R.items():
                L,v=apply_pauli_fast(K,g,n)
                insert(M,L,u*v)
            assert F(dot_fast(R,M,n),1<<n)==F(b,1<<m)
    else:assert P is None
    print("Clifford revival",m,n,"kernel constraints+terms",sum(map(len,J[0])),
          "Pauli length",4**m,"bias",a,"exact packet inputs,actions",len(R),z,flush=True)
    return J

def depth_kernel_controls():
    for n,d in ((9,4),(9,5),(9,6),(9,7),(12,3),(12,5),(15,6),(24,6)):
        t,U=deep_family(n,d)
        j,R,h=prefix_at(U,n,24)
        A,r,C,K=omp(list(R),list(R.values()),n,h,24,F(1,5))
        T=monotonic()
        O,M=affine_readout(U[j+1:],n,t)
        elapsed=round(monotonic()-T,5)
        print("conditioned kernel",n,d,j,len(U)-j-1,A is not None,
              "full",O is not None,"steps,peak,cubic,index",M,"time",elapsed,flush=True)
        if O is not None and A is not None and all(x.bit_count()<3 for x in O[0][1]):
            G=dict(R)
            for K,a in A.items():insert(G,K,-a)
            x,k=kernel_moment(G,A,O,n,h);z,b=kernel_moment(A,A,O,n,h)
            assert abs(2*x+z-exact_from_zero(n,U,t))<=r

def boundary_entry(O,L,R,n,expansion_cap=0):
    # Affine joint pinning by both packets' supports. The raw cubic may
    # disappear even without a full compact Clifford action.
    (A,P),w=O;(B,Q)=L;(C,T)=R
    D=A+B+tuple((x<<n,v) for x,v in C)
    sol=affine(D,2*n)
    if sol is None:return F(0)
    o,V=sol
    W=subst(P^Q^{t<<n for t in T},affine_forms(o,V,0,2*n))
    if all(t.bit_count()<=2 for t in W):return w*gauss(W)*(1<<len(V))
    cubic=sorted(t for t in P if t.bit_count()==3)
    if len(cubic)>expansion_cap:return None
    phase=(P-set(cubic))^Q^{t<<n for t in T}
    X=F(0)
    for j in range(1<<len(cubic)):
        use=0
        for i in ix(j):use|=cubic[i]
        Y=affine(D+tuple((1<<i,1) for i in ix(use)),2*n)
        if Y is None:continue
        o,V=Y
        X+=(-2)**j.bit_count()*gauss(subst(phase,affine_forms(o,V,0,2*n)))*(1<<len(V))
    return w*X

def boundary_value(O,R,Q,n,h,max_pairs=60000,expansion_cap=0):
    if len(R)*len(Q)>max_pairs:return None,0
    x=F(0);k=0
    for i,a in Q.items():
        for j,b in R.items():
            e=boundary_entry(O,i,j,n,expansion_cap)
            k+=1
            if e is None:return None,k
            x+=a*b*e
    return x/(1<<h),k

def cubic_cancellation_examples():
    n,t=5,0
    # Reverse generator sequence: output X0 -> X0 CZ12 ->
    # X0 CNOT(2->1) -> add true cubic 234 -> erase it later.
    U=[("T",1,3,4),("P",0),("T",1,3,4),("H",1),("T",0,1,2),("H",0)]
    O,M=affine_readout(U,n,t)
    assert M[2]>0 and O is not None and affine_readout(U,n,t,True,False)[0] is None
    assert all(x.bit_count()<3 for x in O[0][1])
    V=U[2:]
    R,S=affine_readout(V,n,t)
    assert R is not None and any(x.bit_count()==3 for x in R[0][1])
    # Packet B controlling one cubic coordinate=0 leaves true quadratic.
    A,s=packet(((1<<3,0),),set(),n);B,v=packet((),{1<<1|1<<2},n)
    assert s==v==1
    M=boundary_entry(R,A,B,n)
    W=packet_vector(A,n);K=packet_vector(B,n)
    h=0
    for g in V+[("P",t)]+V[::-1]:
        W=direct_turn(W,g);h+=g[0]=="H"
    assert M==F(sum(a*b for a,b in zip(W,K)),1<<(h//2))!=0
    # Completely unrestricted |+> pair really leaves the cubic.
    J,s=packet((),set(),n)
    assert boundary_entry(R,J,J,n) is None
    assert boundary_entry(R,J,J,n,1) is not None
    return M

def boundary_cut(n,d,k):
    t,U=deep_family(n,d)
    j,R,h=prefix_at(U,n,k)
    Q,p,_,_=omp(list(R),list(R.values()),n,h,k,F(1,5))
    if Q is None:return None
    O,S=affine_readout(U[j+1:],n,t)
    if O is None:return None
    u=sum(x.bit_count()==3 for x in O[0][1])
    G=dict(R)
    for K,w in Q.items():insert(G,K,-w)
    T=monotonic()
    if not u:
        a,c=kernel_moment(Q,Q,O,n,h)
        b,e=kernel_moment(G,Q,O,n,h)
        kind="one-action"
    else:
        a,c=boundary_value(O,Q,Q,n,h,expansion_cap=3)
        b,e=boundary_value(O,G,Q,n,h,expansion_cap=3)
        kind="joint boundary plus sparse pins"
    if a is None or b is None:
        print("boundary refused",n,d,j,u,c,e,flush=True);return None
    z=a+2*b
    x=exact_from_zero(n,U,t)
    assert abs(z-x)<=p
    print("boundary check",n,d,j,u,kind,"counts",c,e,"strict and difference",float(p),float(abs(z-x)),
          "seconds",round(monotonic()-T,5),flush=True)
    return z,p

if __name__=="__main__":
    assert kernel_checks()==(406,1,62144,0)
    print("exact affine-kernel checks PASS",cubic_cancellation_examples(),flush=True)
    for m in (1,3,5,7,8,20,100):revival_control(m)
    depth_kernel_controls()
    assert boundary_cut(9,4,24) is not None
    assert boundary_cut(12,3,24) is not None
