
"""Deterministic normalized-bias compiler for a controlled Pauli workspace."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from random import Random
from verify_factor_fixed_affine_guard_search import affine, affine_forms, ix, lin, mul, subst, out, gauss

def conjugate(a,b,s,C):
    # Bare real Paulis X^a Z^b, signs as bits; each listed gate is involutive.
    for op,*w in C[::-1]:
        i=w[0];x=a>>i&1
        if op=="H":
            z=b>>i&1;s^=x&z
            if x!=z:a^=1<<i;b^=1<<i
        elif op=="P":s^=x
        elif op=="X":s^=b>>i&1
        elif op=="C":
            j=w[1]
            if x:a^=1<<j
            if b>>j&1:b^=1<<i
        else:
            assert op=="CZ"
            j=w[1];y=a>>j&1
            s^=x&y
            if x:b^=1<<j
            if y:b^=1<<i
    return a,b,s

def normal(n,m,U,q):
    D=[{1<<i} for i in range(n)];k=0
    X=[set() for _ in range(m)]
    R=set(q);C=[]
    for op,*w in U:
        if op=="DH":
            i=w[0];y=1<<(n+k);k+=1
            R^=mul(D[i],{y});D[i]={y}
        elif op=="DC":
            i,j=w;D[j]^=D[i]
        elif op=="DX":
            D[w[0]]^={0}
        elif op=="DP":
            R^=subst(w[0],D)
        elif op=="W":
            f,u,v,s=w
            g=subst(f,D)
            a,b,t=conjugate(u,v,s,C)
            lin0={0} if t else set()
            for j in ix(b):lin0^=X[j]
            R^=mul(g,lin0)
            for j in ix(a):X[j]^=g
        else:
            assert op in ("H","C","P","CZ");C.append((op,*w))
    assert all(t.bit_count()<=4 for t in R)
    assert all(t.bit_count()<=1 for E in D for t in E)
    assert all(t.bit_count()<=2 for E in X for t in E)
    return D,X,R,k,C

def derivative(P,a,N):
    D=[{1<<i}^({0} if a>>i&1 else set()) for i in range(N)]
    return P^subst(P,D)

def linear_value(P,u,n,h):
    D=[{1<<i} for i in range(n)]+[{0} if u>>j&1 else set() for j in range(h)]
    return subst(P,D)

def all_affine(T):
    r,L=T
    for w in range(1<<len(L)):
        v=r
        for j in ix(w):v^=L[j]
        yield v

def compile_bias(n,m,U,A,q,O):
    s0=affine(A,n)
    if s0 is None:raise ValueError("normalized input has empty affine support")
    dim=len(s0[1]);mask=(1<<n)-1
    d,p,R,h,C=normal(n,m,U,q)
    a,b,v,w,s=O
    v,w,s=conjugate(v,w,s,C)
    normal_h=sum(g[0]=="DH" for g in U)
    assert normal_h==h
    rows=[]
    phase=R.copy()
    for j in ix(b):phase^=d[j]
    for j in ix(w):phase^=p[j]
    if s:phase^={0}
    c=[sum(u for u in E if u and u<=mask) for E in d]
    for u in range(1<<h):
        for t in range(1<<h):
            du=t^u
            z=affine(tuple((a0,0) for a0,b0 in A)+tuple(
                (x,((a>>i)&1)^out(d[i]-{0},du<<n)) for i,x in enumerate(c)),n)
            if z is None:continue
            assert len(z[1])<=h
            for shift in all_affine(z):
                v0=shift|(du<<n)
                B=list(A)
                for i,P in enumerate(p):
                    g=linear_value(derivative(P,v0,n+h),u,n,h)
                    assert all(x.bit_count()<=1 for x in g)
                    B.append((sum(x for x in g if x),((v>>i)&1)^int(0 in g)))
                sol=affine(B,n)
                if sol is None:continue
                x,W=sol
                Z=linear_value(derivative(R,v0,n+h)^(phase^R),u,n,h)
                assert all(x.bit_count()<=3 for x in Z)
                Q=subst(Z,affine_forms(x,W,0,n))
                wt=F(2)**(len(W)-dim-h)
                assert wt<=F(2)**(-h)
                rows.append((wt,len(W),Q))
    L=sum(a for a,v,P in rows)
    assert L<=1<<(2*h)
    return rows,h

def direct(n,m,U,A,q,O):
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
    a,b,c,d,s=O
    h=a|(c<<n);r=b|(d<<n)
    return F(sum((-1 if ((x&r).bit_count()%2)^s else 1)*v*X[x^h] for x,v in enumerate(X)),
             sum(v*v for v in X))

def random_normal():
    R=Random(434);cases=0;cubic=0;saved=0;cancellations=0
    for it in range(250):
        n=2+it%4;m=2+it%2
        x=R.randrange(1<<n)
        A=[(r,(x&r).bit_count()%2) for r in (R.randrange(1<<n) for _ in range(it%3))]
        q={x for x in range(1<<n) if x.bit_count()<=2 and R.randrange(4)==0}
        U=[]
        def poly(k):
            return frozenset(a for a in range(1<<n) if a.bit_count()<=k and R.randrange(8)==0)
        for j in range(10+it%15):
            d,c=R.sample(range(n),2);a,b=R.sample(range(m),2)
            U.append(R.choice((
                ("DH",d),("DC",d,c),("DX",d),("DP",poly(4)),("H",a),("P",b),
                ("C",a,b),("CZ",a,b),("W",poly(2),R.randrange(1<<m),R.randrange(1<<m),R.randrange(2)),
                ("W",poly(2),R.randrange(1<<m),R.randrange(1<<m),R.randrange(2))
            )))
        nh=sum(x[0]=="DH" for x in U)
        if nh>4:continue
        a=R.randrange(1<<n);b=R.randrange(1<<n)
        c=R.randrange(1<<m);d=R.randrange(1<<m)
        if ((a&b).bit_count()+(c&d).bit_count())&1:
            if a:b^=a&-a
            else:d^=c&-c
        O=(a,b,c,d,R.randrange(2))
        Q,k=compile_bias(n,m,U,A,q,O)
        a0=exact_small(Q);b0=direct(n,m,U,A,q,O)
        G,j,l=rank_compile(n,m,U,A,q,O)
        assert j==k and l<=k and exact_small(G)==b0
        assert k==nh and a0==b0
        cases+=1;cubic+=any(any(a.bit_count()==3 for a in P) for _,d,P in Q)
        saved+=len(Q);cancellations+=Q!=[] and a0==0
    return cases,cubic,saved,cancellations



def exact_small(T):
    z=F(0)
    for w,n,P in T:
        Q=set(P)-{0}
        c=1-2*int(0 in P)
        contact={}
        for v in Q:
            for j in ix(v):contact[j]=contact.get(j,0)|v
        unseen=set(contact)
        while unseen:
            j=min(unseen);B=1<<j;todo=[j];unseen.remove(j)
            while todo:
                t=todo.pop()
                for k in ix(contact[t]):
                    if k in unseen:unseen.remove(k);todo.append(k);B|=1<<k
            active=list(ix(B))
            U={sum(1<<j for j,i in enumerate(active) if x>>i&1) for x in Q if x&B}
            if all(x.bit_count()<=2 for x in U):c*=gauss(U)
            else:
                assert len(active)<=22
                c*=exact_small_unlimited(len(active),U)
        z+=w*c
    return z

def controlled_cubic_fixture(n,m,h):
    assert n>=7*h and m>=2
    U=[]
    for a in range(h):
        t=7*a
        for i,j,k in ((t+1,t+2,t+3),(t+4,t+5,t+6)):
            f={1<<t|1<<i};g={1<<j|1<<k}
            U+= [("W",f,0,1,0),("W",g,1,0,0),
                 ("W",f,0,1,0),("W",g,1,0,0)]
        U.append(("DH",t))
    C=[("H",i) for i in range(m)]+[("C",i,i+1) for i in range(m-1)]
    U+=C
    O=(0,sum(1<<(7*j) for j in range(h)),0,0,0)
    T,k=compile_bias(n,m,U,[],set(),O)
    v=exact_small(T)
    assert k==h and v==F(9,16)**h
    assert any(a.bit_count()==3 for _,_,P in T for a in P)
    return len(T),v

def poly_rem(a,b):
    while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
    return a

def irreducible(r):
    for x in range(1<<r,(1<<(r+1))):
        if not x&1:continue
        if all(poly_rem(x,y) for d in range(1,1+r//2) for y in range((1<<d)|1,1<<(d+1),2)):
            return x
    raise RuntimeError("irreducible polynomial not found")

def field_times(a,b,F0):
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
    return poly_rem(v,F0)

def small_bias_words(n,r):
    Q=1<<r;m=irreducible(r)
    for b in range(Q):
        k=1;W=[]
        for j in range(n):
            W.append(k)
            k=field_times(k,b,m)
        for a in range(Q):
            yield sum((field_times(a,z,m)&1)<<i for i,z in enumerate(W))

def epsilon_bias_terms(T,epsilon):
    assert epsilon>0
    K=sum(w for w,n,P in T)
    if not K:return F(0)
    if epsilon>=K:return F(0)
    # This is the full uniform algorithm, not used to benchmark a favorable
    # runtime constant. Its conservative theoretical seed space is huge.
    target=epsilon/K
    bias=(target/16)**4
    total=F(0)
    for w,n,P in T:
        if max((x.bit_count() for x in P),default=0)<=2:
            total+=w*gauss(P);continue
        r=1
        while (1<<r)*bias<max(1,n-1):r+=1
        if (1<<(6*r))> (1<<n):
            total+=w*exact_small_unlimited(n,P);continue
        acc=0
        for a in small_bias_words(n,r):
            for b in small_bias_words(n,r):
                for c in small_bias_words(n,r):acc+=1-2*out(P,a^b^c)
        total+=w*F(acc,1<<(6*r))
    return total

def exact_small_unlimited(n,P):
    return F(sum(1-2*out(P,x) for x in range(1<<n)),1<<n)

def field_checks():
    for n,r in ((1,1),(4,3),(6,4),(8,4),(9,5)):
        data=list(small_bias_words(n,r));Q=1<<r
        assert len(data)==Q**2
        for m in range(1,1<<n):
            z=sum((-1)**((m&x).bit_count()&1) for x in data)
            assert abs(z)<=Q*(n-1)
from time import monotonic
from itertools import combinations
def add_rank(B,w):
    while w and w.bit_length() in B:w^=B[w.bit_length()]
    if w:B[w.bit_length()]=w;return 1
    return 0

def scope_image(S,o,V):
    B={}
    for v in V:add_rank(B,sum(1<<j for j,i in enumerate(S) if v>>i&1))
    x=sum(1<<j for j,i in enumerate(S) if o>>i&1)
    out=[x]
    for w in B.values():out.extend(v^w for v in out[:])
    return out

def dummy_overlap(C,S,a,x):
    loc={q:j for j,q in enumerate(S)}
    shift=sum(1<<j for j,q in enumerate(S) if a>>q&1)
    values=[];h=0
    for y in (x,x^shift):
        u,v=1,0;h=0
        for g in C:
            if g[0]=="H":u,v=u+v,u-v;h+=1
            elif g[0]=="P":v=-v
            else:
                _,i,j=g
                if y>>loc[i]&1 and y>>loc[j]&1:v=-v
        values.append((u,v))
    return F(sum(p*q for p,q in zip(*values)),1<<h)

def conditional_data(U,n,D,a):
    C=[[] for q in range(D)]
    for v,*w in U:
        d=w[-1]-n
        assert d in range(D)
        if v in ("P","H"):C[d].append((v,))
        else:
            i,j,dummy=w
            assert i in range(n) and j in range(n) and i!=j and v=="T"
            C[d].append((v,i,j))
    P=[]
    for V in C:
        S=tuple(sorted({j for v,*r in V if v=="T" for j in r}))
        if len(S)>16:raise RuntimeError("local conditional scope cap")
        W=tuple(dummy_overlap(V,S,a,x) for x in range(1<<len(S)))
        assert all(-1<=v<=1 for v in W)
        for i in range(len(S)-1,-1,-1):
            mask=1<<i
            if all(W[x]==W[x^mask] for x in range(len(W)) if not x&mask):
                S=S[:i]+S[i+1:]
                W=tuple(w for j,w in enumerate(W) if not j&mask)
        P.append((S,W))
    return P

def selected_bound(P,o,V):
    C=[]
    for S,W in P:
        Y=scope_image(S,o,V)
        z=sum(abs(W[x]) for x in Y)/len(Y)
        H=[sum(1<<j for j,w in enumerate(V) if w>>i&1) for i in S]
        B={}
        for b in H:add_rank(B,b)
        C.append((z,len(B),S,tuple(B.values())))
    C.sort(key=lambda x:x[:3])
    B={};p=F(1);sel=[]
    for z,r,S,M in C:
        if not z:return F(0),tuple(sel+[S])
        if z==1:continue
        G=B.copy()
        if sum(add_rank(G,a) for a in M)!=r:continue
        B=G;p*=z;sel.append(S)
    return p,tuple(sel)

def affine_sign(S,W):
    # Detect exact 0 or a sign of a quadratic on an affine support.
    keep=[i for i,x in enumerate(W) if x]
    if not keep:return ((0,1),),set()
    if any(W[z] not in (1,-1) for z in keep):return None
    o=keep[0]
    B={}
    for w in keep:add_rank(B,w^o)
    r=len(B)
    if len(keep)!=1<<r:return None
    C={v.bit_length()-1:v for v in B.values()}
    V=list(C.values())
    # Linear coordinates given by pivot rows after upward reductions.
    Z=[1<<i for i in range(len(S))]
    for i in sorted(C):
        for k in range(i+1,len(S)):
            if k in C and C[k]>>i&1:C[k]^=C[i]
    V=[v for i,v in sorted(C.items())]
    fixed=tuple(( (1<<i)|sum(1<<j for j,v in C.items() if v>>i&1),o>>i&1 ^ sum((o>>j&1) for j,v in C.items() if v>>i&1)%2 )
                for i in range(len(S)) if i not in C)
    X=list(sorted(C));f=[]
    for u in range(1<<r):
        a=o
        for j in ix(u):a^=V[j]
        f.append(int(W[a]==-1))
    for j in range(r):
        for i in range(1<<r):
            if i>>j&1:f[i]^=f[i^(1<<j)]
    Q={i for i,b in enumerate(f) if b}
    if any(i.bit_count()>2 for i in Q):return None
    Z=[{1<<S[j]}^({0} if o>>j&1 else set()) for j in X]
    G=subst(Q,Z)
    return tuple((sum(1<<S[j] for j in ix(c)),b) for c,b in fixed),G

def conditional_exact(P,n,rows=(),phase=(),a=None):
    V=affine(rows,n)
    if V is None:raise ValueError("empty physical input")
    o,C=V
    if a is not None and any((w&a).bit_count()&1 for w,b in rows):return F(0)
    N=list(rows);E=set(phase)
    for S,W in P:
        X=affine_sign(S,W)
        if X is None:return None
        A,B=X
        N.extend(A);E^=B
    q=affine(N,n)
    if q is None:return F(0)
    z,W=q
    return F(2)**(len(W)-len(C))*gauss(subst(E,affine_forms(z,W,0,n)))

def verify_affine_sign():
    R=Random(431)
    done=0
    for j in range(350):
        n=1+j%7
        rows=[(R.randrange(1<<n),R.randrange(2)) for i in range(j%5)]
        phase={x for x in range(1<<n) if x.bit_count()<=2 and R.randrange(4)==0}
        W=[F(1-2*out(phase,x)) if all((x&u).bit_count()%2==b for u,b in rows) else F(0) for x in range(1<<n)]
        C=affine_sign(tuple(range(n)),W)
        assert C is not None
        A,Q=C
        for i,w in enumerate(W):
            v=1-2*out(Q,i) if all((i&a).bit_count()%2==b for a,b in A) else 0
            assert w==v
            done+=1
    a=affine_sign((0,1),tuple(map(F,[1,1,1,0])))
    assert a is None
    a=affine_sign((0,1,2),tuple(map(F,[1]*7+[-1])))
    assert a is None
    return done

def direct_test(n,m,U,t,a):
    # Reference from basis zero and literal output-Clifford synthesis.
    assert a>>t&1
    h=0;N=1<<(n+m);V=[1]+[0]*(N-1)
    for op,*w in [("H",i) for i in range(n)]+list(U)+[("C",t,x) for x in ix(a) if x!=t]+[("H",t)]:
        s=sum(1<<j for j in w)
        if op=="H":
            h+=1
            for x in range(N):
                if not x&s:
                    y=x^s;V[x],V[y]=V[x]+V[y],V[x]-V[y]
        elif op=="C":
            c=1<<w[0];b=1<<w[1]
            for x in range(N):
                if x&c and not x&b:V[x],V[x^b]=V[x^b],V[x]
        else:
            for x in range(N):
                if x&s==s:V[x]=-V[x]
    assert sum(x*x for x in V)==1<<h
    return F(sum((1-2*(x>>t&1))*v*v for x,v in enumerate(V)),1<<h)

def random_checks():
    R=Random(4310);exact=0;zeros=0;projected=0
    for j in range(200):
        n,m=2+j%5,1+j%3
        t=R.randrange(n)
        a=R.randrange(1<<n)|(1<<t);U=[]
        for _ in range(3+j%13):
            d=n+R.randrange(m)
            U.append(R.choice((("H",d),("P",d),("T",*R.sample(range(n),2),d))))
        P=conditional_data(U,n,m,a)
        p=sum((prod_local(P,x) for x in range(1<<n)),F(0))/(1<<n)
        assert p==direct_test(n,m,U,t,a)
        g=conditional_exact(P,n,a=a)
        if g is not None:assert g==p;exact+=1
        b,s=selected_bound(P,0,[1<<i for i in range(n)])
        assert abs(p)<=b<=1
        zeros+=b<=F(1,20)
        # Independently verify the correlated-affine control version.
        rows=[];v=R.randrange(1<<n)
        for k in range(j%4): 
            r=R.randrange(1<<n);rows.append((r,(r&v).bit_count()%2))
        o,V=affine(rows,n)
        A=scope_image(tuple(range(n)),o,V)
        z=sum((prod_local(P,x) for x in A),F(0))/len(A)
        g=conditional_exact(P,n,rows)
        if g is not None:assert z==g;projected+=1
        b,S=selected_bound(P,o,V)
        assert abs(z)<=b<=1
    return exact,zeros,projected

def prod_local(P,x):
    p=F(1)
    for S,W in P:p*=W[sum(1<<j for j,i in enumerate(S) if x>>i&1)]
    return p

def matched_bipartite(k,rng):
    while True:
        A=[]
        for i in range(3):
            x=list(range(k));rng.shuffle(x);A.append(x)
        if any(len({v[i] for v in A})<3 for i in range(k)):continue
        # Small fixtures are merely simple cubic graphs; their widths are
        # not used to certify the asymptotic Ramanujan theorem.
        return A

def circuit(M):
    k=len(M[0]);n=2*k;U=[]
    for j,L in enumerate(M):
        U.extend(("T",i,k+r,n+i) for i,r in enumerate(L))
        if j<2:U.extend(("H",n+i) for i in range(k))
    return n,k,U

def raw_minor(M):
    n,k,U=circuit(M)
    Z=[None]*(n+k);X=[None]*(n+k)
    scopes=[];col=0;history=[[] for j in range(n)]
    gates=[]
    for g,*I in U[::-1]:
        if g=="H":
            i=I[0]
            if X[i] is not None and Z[i] is not None:scopes.append({X[i],Z[i]})
            X[i],Z[i]=Z[i],X[i]
            continue
        u,v,d=I
        T={X[j] for j in I if X[j] is not None}
        T|={Z[j] for j in I if Z[j] is not None}
        for i in I:
            T.add(col);Z[i]=col
            if i<n:history[i].append(col)
            col+=1
        scopes.append(T)
        gates.append((u,v,Z[u],Z[v]))
    ed=set()
    for Q in scopes:ed.update(tuple(sorted(r)) for r in combinations(Q,2))
    assert all(len(H)==3 and all(tuple(sorted(x)) in ed for x in zip(H,H[1:])) for H in history)
    assert len({r for H in history for r in H})==3*n
    assert all(u0 in history[u] and v0 in history[v] and tuple(sorted((u0,v0))) in ed for u,v,u0,v0 in gates)
    assert {(a,b) for a,b,_,_ in gates}=={(i,k+r) for L in M for i,r in enumerate(L)}
    # Diagnostic upper width from one elimination, not an exact lower bound.
    W=[set() for i in range(col)]
    for u,v in ed:W[u].add(v);W[v].add(u)
    todo=set(range(col));width=0
    while todo:
        a=min(todo,key=lambda i:(len(W[i]),i))
        N=W[a];width=max(width,len(N))
        for b in N:W[b]|=N-{b};W[b].discard(a)
        todo.remove(a)
    return col,len(ed),width



def core_clifford_phase(n,U):
    V=[{1<<j} for j in range(n)];E=set();h=0
    for op,*w in U:
        if op=="DC":
            i,j=w;V[j]^=V[i]
        elif op=="DX":V[w[0]]^={0}
        elif op=="DH":
            i=w[0];q=1<<(n+h);h+=1
            E^=mul(V[i],{q});V[i]={q}
    return E

def xor_sum(L,w):
    a=0
    for i in ix(w):a^=L[i]
    return a

def exact_path_periods(P,n,h):
    # Moving path coordinates. First k are already quotient coordinates.
    S=[set(x) for x in P];cols=[1<<i for i in range(h)];k=0
    prev=5
    while k<h:
        active=((1<<h)-(1<<k))<<n
        d=max((u.bit_count() for F0 in S for u in F0 if u&active),default=0)
        if not d:break
        assert d<prev
        prev=d;r=h-k
        E=[]
        for F0 in S:
            K={}
            for u in F0:
                if u.bit_count()!=d:continue
                for i in ix(u&active):
                    q=u^(1<<i);K[q]=K.get(q,0)^(1<<(i-n-k))
            E.extend((x,0) for x in K.values() if x)
        B=affine(E,r)[1]
        diag={}
        for x in B:add_rank(diag,x)
        C=[]
        for i in range(r):
            if add_rank(diag,1<<i):C.append(1<<i)
        assert C
        W=C+B
        assert len(W)==r
        # Columns W encode old free coordinates in new coordinates.
        forms=[{1<<i} for i in range(n+k)]
        forms.extend({1<<(j+n+k) for j,u in enumerate(W) if u>>i&1} for i in range(r))
        S=[subst(F0,forms) for F0 in S]
        cols=cols[:k]+[xor_sum(cols[k:],u) for u in W]
        k+=len(C)
    H=[affine(((v,int(i==j)) for j,v in enumerate(cols)),h)[0] for i in range(k)]
    assert all(all(u<(1<<(n+k)) for u in F0) for F0 in S)
    return S,H,cols

def recorder(n,U,F0):
    C=[];h=0
    for op,*w in U:
        if op=="DC":C.append(("C",*w))
        elif op=="DX":C.append(("X",*w))
        elif op=="DH":
            j=w[0];C.append(("H",j))
            C.extend(("C",j,n+k) for k,v in enumerate(F0) if v>>h&1)
            h+=1
    return C

def rank_compile(n,m,U,A,q,O):
    d=len(affine(A,n)[1]);a,b,x,y,s=O;mask=(1<<n)-1
    D,P,R,h,C=normal(n,m,U,q)
    Q0=R^core_clifford_phase(n,U)
    PP,rec,_=exact_path_periods(P+[Q0],n,h);P=PP[:-1];R=PP[-1]
    k=len(rec);C0=recorder(n,U,rec)
    v,w,s=conjugate(x,y,s,C)
    Z=set()
    for j in ix(w):Z^=P[j]
    rows=[]
    for i in range(1<<k):
        for j in range(1<<k):
            delta=(i^j)<<n
            for t in range(1<<k):
                aa,bb,ss=conjugate(a|delta,b|(t<<n),(t&i).bit_count()&1,C0)
                if aa>>n:continue
                aa&=mask;bb&=mask
                if any((aa&x).bit_count()&1 for x,y0 in A):continue
                dd=aa|delta
                B=list(A)
                for u,Q in enumerate(P):
                    t0=linear_value(derivative(Q,dd,n+k),i,n,k)
                    B.append((sum(r for r in t0 if r),((v>>u)&1)^int(0 in t0)))
                S=affine(B,n)
                if S is None:continue
                o,T=S
                q0=linear_value(derivative(R,dd,n+k)^Z,i,n,k)^lin(bb)
                if ss^s:q0^={0}
                assert all(r.bit_count()<=3 for r in q0)
                q1=subst(q0,affine_forms(o,T,0,n))
                rows.append((F(2)**(len(T)-d-k),len(T),q1))
    assert sum(c for c,d,z in rows)<=1<<(2*k)
    return rows,h,k

def large_low_rank(h):
    n,m=h+1,64
    U=[]
    for j in range(1,n):
        U.extend((("DH",j),("W", {1|1<<j},1,0,0)))
    U.extend(("H",j) for j in range(1,m))
    U.extend(("C",j,j+1) for j in range(1,m-1))
    A=[(1<<j,0) for j in range(1,n)]
    T,r,k=rank_compile(n,m,U,A,set(),(0,0,0,1,0))
    assert r==h and k==1 and exact_small(T)==F(1,2)
    return len(T),n+m

def test_period_rank():
    R=Random(435)
    used=0
    for k in range(80):
        n=1+k%3;h=1+k%5
        C=[{v for v in range(1<<(n+h)) if v.bit_count()<=4 and R.randrange(5)==0} for x in range(1+k%4)]
        A,P,T=exact_path_periods(C,n,h)
        V=[]
        for d in range(1<<h):
            if all(not ((d&w).bit_count()&1) for w in P):V.append(d)
        Z=[v for v in range(1<<h) if all(all(out(Q,x)^out(Q,x^(v<<n))==0 for x in range(1<<(n+h))) for Q in C)]
        assert V==Z
        for z in range(1<<(n+h)):
            y=z&((1<<n)-1)
            q=z>>n;r=sum(((w&q).bit_count()&1)<<j for j,w in enumerate(P))
            assert [out(B,z) for B in C]==[out(B,y|(r<<n)) for B in A]
        used+=1
    return used


if __name__=="__main__":
    assert test_period_rank()==80
    print("80 exact global-period computations versus all formal shifts: PASS",flush=True)
    assert random_normal()==(243,2,994,37)
    print("243 control/workspace circuits, each normal form and rank formula versus exact dense evolution: PASS",flush=True)
    field_checks()
    print("enumerable small-bias family over five finite fields: PASS",flush=True)
    for h in (1,2,3):
        t,v=controlled_cubic_fixture(48,128,h)
        print("mixed control H fixture, 176 wires",h,t,v,flush=True)
    for h in (4,16,128,256):
        t,n=large_low_rank(h)
        print("many true H with controlled workspace gates",h,"quotient rank 1, cells",t,"wires",n,"bias 1/2",flush=True)
    assert verify_affine_sign()==12700
    print("conditional product table, random reference",random_checks(),flush=True)
    R=Random(43121)
    for k in (4,6,12,24,48,96):
        T=monotonic()
        M=matched_bipartite(k,R)
        n,m,U=circuit(M)
        P=conditional_data(U,n,m,(1<<n)-1)
        Z=conditional_exact(P,n)
        B,S=selected_bound(P,0,[1<<i for i in range(n)])
        assert Z==B==F(1,1<<k) and len(S)==k
        if k==4:assert Z==direct_test(n,m,U,0,(1<<n)-1)
        W=raw_minor(M)
        print("raw graph control",n+m,"core",n,"raw variables,edges,greedy width",W,
              "bias exact",Z,"seconds",round(monotonic()-T,4),flush=True)
    print("conditional Pauli path-rank compiler: PASS",flush=True)
