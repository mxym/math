"""Controlled-Pauli readout with a bounded footprint of exceptional gates."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

from fractions import Fraction as F
from random import Random
from time import monotonic
from verify_factor_fixed_affine_guard_search import affine, affine_forms, ix, lin, subst, out
from verify_factor_conditional_pauli_path_rank import (
    conjugate, normal, core_clifford_phase, exact_path_periods, recorder,
    derivative, linear_value, exact_small, all_affine
)

def pauli_decompose(A):
    d=len(A);k=d.bit_length()-1
    assert d==1<<k and all(len(u)==d for u in A)
    # Exact rational controls assumed in the checker.
    R=[]
    for a in range(d):
        for b in range(d):
            v=F(sum((1-2*((b&x).bit_count()&1))*A[x^a][x] for x in range(d)),d)
            if v:R.append((a,b,v))
    assert sum(v*v for a,b,v in R)==1
    assert sum(abs(q) for a,b,q in R)<=d
    return R

def move_pauli(n,scope,a,b):
    u=sum(1<<scope[i] for i in ix(a));v=sum(1<<scope[i] for i in ix(b))
    mask=(1<<n)-1
    A=[]
    if v&mask:A.append(("DP",lin(v&mask)))
    A.extend(("DX",i) for i in ix(u&mask))
    if (u|v)>>n:A.append(("W",{0},u>>n,v>>n,0))
    return A

def expand_program(n,U):
    list0=[(F(1),[])];mass=F(1)
    for op,*w in U:
        if op!="EX":
            for w0,L in list0:L.append((op,*w))
            continue
        scope,M,g=w;b=len(scope);R=pauli_decompose(M)
        assert len(set(scope))==b and len(M)==1<<b
        if g is not None:
            a=sum(1<<i for i in scope if i<n)
            assert not any(a&p for p in g)
            Q=[(F(1,2),[]),(F(1,2),[("DP",g)])]
        else:Q=[]
        for v,w,z in R:
            A=move_pauli(n,scope,v,w)
            if g is None:Q.append((z,A))
            else:
                Q.extend(((z/2,A),(-z/2,[("DP",g)]+A)))
        mass*=sum(abs(z) for z,A in Q)
        list0=[(x*y,U+T) for x,U in list0 for y,T in Q]
    assert sum(abs(w) for w,V in list0)==mass
    return list0,mass

def pprod(P,Q):
    a,b,t=P;c,d,s=Q
    return a^c,b^d,t^s^((b&c).bit_count()&1)

def padj(P):
    a,b,s=P
    return a,b,s^((a&b).bit_count()&1)

def split_record(n,U,L):
    F0=recorder(n,U,L)
    C=[];a=b=s=0
    for op,*w in F0:
        if op=="X":a^=1<<w[0]
        else:
            a,b,s=conjugate(a,b,s,[(op,*w)])
            C.append((op,*w))
    return C,(a,b,s)

def expanded_bias(n,m,U,A,q,O):
    d=len(affine(A,n)[1]);a,b,x,y,s=O;mask=(1<<n)-1
    allB,ma=expand_program(n,U);work=[]
    hh=None;CW=None;refP=None;refR=None
    for c,V in allB:
        D,P,R,h,C=normal(n,m,V,q);R^=core_clifford_phase(n,V)
        if hh is None:
            hh=h;CW=C;refP=[{t for t in z if t.bit_count()==2} for z in P]
            refR={t for t in R if t.bit_count()==4}
        assert h==hh and C==CW
        assert [{t for t in z if t.bit_count()==2} for z in P]==refP
        assert {t for t in R if t.bit_count()==4}==refR
        work.append((c,V,P,R))
    ALL=[x for c,V,P,R in work for x in P+[R]]
    RED,H,_=exact_path_periods(ALL,n,hh)
    k=len(H)
    T=[]
    refC=None
    for j,(c,V,_,_) in enumerate(work):
        P=RED[j*(m+1):j*(m+1)+m]
        R=RED[j*(m+1)+m]
        U0,fr=split_record(n,V,H)
        if refC is None:refC=U0
        assert U0==refC
        T.append((c,P,R,fr))
    p,q,s=conjugate(x,y,s,CW)
    rows=[];cache={}
    for c,P,R,L0 in T:
        for z,G,S,L1 in T:
            for i in range(1<<k):
                for j in range(1<<k):
                    dd=(i^j)<<n
                    for l in range(1<<k):
                        obj=(a|dd,b|(l<<n),(l&i).bit_count()&1)
                        key=(L0,L1,obj)
                        if key not in cache:
                            v0,v1,v2=pprod(padj(L1),pprod(obj,L0))
                            cache[key]=conjugate(v0,v1,v2,refC)
                        a0,b0,sg=cache[key]
                        if a0>>n:continue
                        aa=a0&mask;bb=b0&mask
                        if any((aa&u).bit_count()&1 for u,y in A):continue
                        delta=aa|dd
                        B=list(A)
                        for u,(p0,p1) in enumerate(zip(P,G)):
                            z0=linear_value(derivative(p1,delta,n+k)^p0^p1,i,n,k)
                            assert all(t.bit_count()<=1 for t in z0)
                            B.append((sum(t for t in z0 if t),((p>>u)&1)^int(0 in z0)))
                        S0=affine(B,n)
                        if S0 is None:continue
                        f,Q=S0
                        v0=derivative(S,delta,n+k)^R^S
                        for u in ix(q):v0^=P[u]
                        Q0=linear_value(v0,i,n,k)^lin(bb)
                        if sg^s^(c*z<0):Q0^={0}
                        assert all(w.bit_count()<=3 for w in Q0)
                        phase=subst(Q0,affine_forms(f,Q,0,n))
                        w0=abs(c*z)*F(2)**(len(Q)-d-k)
                        rows.append((w0,len(Q),phase))
    assert sum(w for w,u,z in rows)<=ma*ma*(1<<(2*k))
    return rows,hh,k,len(T),ma

def controlled_matrix(k,f):
    d=1<<k
    return tuple(tuple(int(y==f(x)) for x in range(d)) for y in range(d))

CX=controlled_matrix(2,lambda x:x^(2 if x&1 else 0))
TOF=controlled_matrix(3,lambda x:x^(4 if x&3==3 else 0))
HH=tuple(tuple(F(1-2*((x&y).bit_count()&1),2) for x in range(4)) for y in range(4))
CHH=tuple(HH[y^(2 if y&1 else 0)] for y in range(4))

def feedback_large(h):
    n,m=h+1,16;U=[]
    for j in range(1,n):U.extend((("DH",j),("W",{1|1<<j},1,0,0)))
    U.append(("EX",(n,0),CX,None))
    U.append(("W",{3},2,0,0))
    # Subsequent workspace operation genuinely depends on updated data.
    A=[(1<<j,0) for j in range(1,n)]
    O=(0,0,0,2,0)
    R,l,k,T,C=expanded_bias(n,m,U,A,set(),O)
    assert l==h and k==2 and T==4 and exact_small(R)==F(3,4)
    return len(R),l,k,T,C
def dense_feedback(n,m,U,A,q,O):
    N=1<<(n+m);mask=(1<<n)-1
    X=[0]*N
    for x in all_affine(affine(A,n)):X[x]=1-2*out(q,x)
    D=0
    for op,*w in U:
        if op in ("H","DH"):
            b=1<<(w[0]+(n if op=="H" else 0));D+=1
            for x in range(N):
                if not x&b:
                    u,v=X[x],X[x^b];X[x],X[x^b]=u+v,u-v
        elif op in ("C","DC"):
            f=(n if op=="C" else 0);a,b=[1<<(i+f) for i in w]
            for x in range(N):
                if x&a and not x&b:X[x],X[x^b]=X[x^b],X[x]
        elif op=="EX":
            sc,M,g=w
            pos=tuple(sum(1<<i for j,i in enumerate(sc) if y>>j&1) for y in range(1<<len(sc)))
            clear=sum(1<<i for i in sc)
            Y=[F(0)]*N
            for x,v in enumerate(X):
                if not v:continue
                if g is not None and not out(g,x&mask):
                    Y[x]+=v;continue
                z=sum(1<<j for j,i in enumerate(sc) if x>>i&1)
                y=x&~clear
                for b,f in enumerate(pos):
                    if M[b][z]:Y[y|f]+=v*M[b][z]
            X=Y
        elif op=="DX":
            a=1<<w[0]
            X=[X[x^a] for x in range(N)]
        elif op=="DP":
            X=[-v if out(w[0],x&mask) else v for x,v in enumerate(X)]
        elif op=="W":
            f,a,b,s=w;Y=X.copy()
            for x,v in enumerate(X):
                if out(f,x&mask):
                    y=x>>n
                    Y[x^(a<<n)]=(-1 if ((b&y).bit_count()%2)^s else 1)*v
            X=Y
        else:
            assert op in ("P","CZ")
            b=sum(1<<(i+n) for i in w)
            X=[-z if x&b==b else z for x,z in enumerate(X)]
    assert sum(v*v for v in X)==1<<(D+len(affine(A,n)[1]))
    a,b,c,d,s=O
    h=a|(c<<n);r=b|(d<<n)
    return F(sum((-1 if ((x&r).bit_count()%2)^s else 1)*v*X[x^h] for x,v in enumerate(X)),
             sum(v*v for v in X))


def tests():
    R=Random(436);run=0;cc=0
    for j in range(99):
        n=3;m=2
        d=R.randrange(n);a=R.randrange(m)
        U=[]
        for i in range(8+j%9):
            x,y=R.sample(range(n),2)
            q=R.choice([("DH",x),("DX",x),("DC",x,y),("H",a),
                        ("C",0,1),("CZ",0,1),("W",{1<<x|1<<y},1<<a,R.randrange(4),i%2),
                        ("DP",{R.randrange(1<<n)})])
            U.append(q)
        if sum(x[0]=="DH" for x in U)>3:continue
        if j%3==0:q=("EX",(n+a,d),CX,None)
        elif j%3==1:q=("EX",(n,n+1,d),TOF,None)
        else:q=("EX",(n+a,d),CHH,{sum(1<<i for i in range(n) if i!=d)})
        U.insert(j%len(U),q)
        if j%13==0 and sum(w[0]=="DH" for w in U)<=2:
            U.insert((j+3)%len(U),("EX",(n+1,(d+1)%n),CX,None))
        x0=R.randrange(1<<n)
        A=[(a,(a&x0).bit_count()&1) for a in (R.randrange(1<<n) for _ in range(j%2))]
        q={v for v in range(1<<n) if v.bit_count()<=2 and R.randrange(5)==0}
        x=R.randrange(1<<n);y=R.randrange(1<<n);a=R.randrange(1<<m);b=R.randrange(1<<m)
        if ((x&y).bit_count()+(a&b).bit_count())%2:
            if x:y^=x&-x
            else:b^=a&-a
        O=(x,y,a,b,R.randrange(2))
        V,h,k,C,W=expanded_bias(n,m,U,A,q,O)
        c=exact_small(V);d=dense_feedback(n,m,U,A,q,O)
        assert c==d
        run+=1;cc+=len(V)
    return run,cc
if __name__=="__main__":
    R=tests()
    assert R[0]>=85
    print("Independent actual feedback versus certified paired compiler",R,flush=True)
    for h in (4,16,64,128):
        print("actual late feedback",h,feedback_large(h),flush=True)
    print("exceptional fixed-cost Pauli expansion: PASS",flush=True)
