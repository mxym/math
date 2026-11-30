
"""Interval Galerkin certificates for co-moving binary readout sectors."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from random import Random

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def nearest(x,D):
    z=x*D;sg=1 if z>=0 else -1;z=abs(z)
    a,b=divmod(z.numerator,z.denominator)
    return F(sg*(a+int(2*b>=z.denominator)),D)

def solve(A,b):
    A=[list(map(F,r))+[v] for r,v in zip(A,b)]
    n=len(A)
    for k in range(n):
        p=A[k][k]
        assert p>0
        for i in range(k+1,n):
            a=A[i][k]/p
            if a:
                for j in range(k+1,n+1):A[i][j]-=a*A[k][j]
    z=[F(0)]*n
    for i in range(n-1,-1,-1):
        z[i]=(A[i][-1]-sum(A[i][j]*z[j] for j in range(i+1,n)))/A[i][i]
    return z

def lower_increment(G,b,c,eg,eb):
    k=len(c)
    assert all(x>=0 for row in eg for x in row) and all(x>=0 for x in eb)
    a=sum(c[i]*(b[i]-dot(G[i],c)) for i in range(k))
    d=sum(abs(c[i])*eb[i] for i in range(k)) + sum(abs(c[i]*c[j])*eg[i][j] for i in range(k) for j in range(k))
    return 2*(a-d)

def ridge(G,b,eg,eb,shift):
    n=len(b)
    assert shift>max(sum(row) for row in eg)
    A=[[v+(shift if i==j else F(0)) for j,v in enumerate(row)] for i,row in enumerate(G)]
    c=solve(A,b)
    assert all(dot(r,c)==v for r,v in zip(A,b))
    return c, lower_increment(G,b,c,eg,eb)

def block(W,gates):
    W=list(W);h=0
    for op,*I in gates:
        a=sum(1<<i for i in I)
        if op=="H":
            h+=1
            for j in range(len(W)):
                if not (j&a):
                    u,v=W[j],W[j^a]
                    W[j],W[j^a]=u+v,u-v
        else:W=[-x if (j&a)==a else x for j,x in enumerate(W)]
    assert h%2==0
    return [F(x,1<<(h//2)) for x in W]

def vec(terms,w,N):return [sum(x*row[i] for x,row in zip(w,terms)) for i in range(N)]

def branch_lab():
    R=Random(426);cases=0;good=0;total=0;sing=0;best=F(0)
    n=4;N=1<<n
    for k in range(90):
        T=2+k%4;t=k%n
        U=[]
        for i in range(T):
            W=[]
            for j in range(2):
                W.extend((("H",R.randrange(n)),("T",*R.sample(range(n),3))))
            W+= [("P",R.randrange(n))]
            U.append(W)
        src=[F(R.choice((-1,1)),4) for _ in range(N)]
        live=[src.copy(),src.copy()];add=[F(0),F(0)];tv=src.copy()
        bits=10+k%5;D=1<<bits;tol=F(1,2*D)
        prior=[F(1),F(1)]
        for i,C in enumerate(U):
            suffix=sum(U[i+1:],[])
            tv=block(tv,C)
            for a in (0,1):
                v=block(live[a],C)
                def rel(w):return [x for j,x in enumerate(block(w,suffix)) if (j>>t)&1==a]
                K=2+(i+k)%3
                res=[[F(R.choice((-1,1)),4) for j in range(N)] for r in range(K)]
                if k%2==0:res[0]=v
                if k%5==0:res[-1]=res[0];sing+=1
                V=[rel(b) for b in res]
                w=rel(v)
                G=[[dot(x,y) for y in V] for x in V]
                b=[dot(w,y) for y in V]
                Gh=[[nearest(x,D) for x in row] for row in G];bh=[nearest(x,D) for x in b]
                assert max(abs(x-y) for x,y in zip(b,bh))<=tol
                assert max(abs(x-y) for a0,a1 in zip(G,Gh) for x,y in zip(a0,a1))<=tol
                c,d=ridge(Gh,bh,[[tol]*K for i in range(K)],[tol]*K,K*tol*2)
                A=vec(res,c,N)
                z=rel(A)
                assert dot(w,w)-dot(z,z)>=d
                assert dot(z,z)+d+add[a]<=prior[a]
                prior[a]=dot(w,w)+add[a]
                live[a]=A;add[a]+=d;total+=1
        lo=[max(F(0),sum(x*x for j,x in enumerate(A) if ((j>>t)&1)==a)+add[a]) for a,A in enumerate(live)]
        true=[sum(x*x for j,x in enumerate(tv) if ((j>>t)&1)==a) for a in (0,1)]
        assert true[0]+true[1]==1 and all(a<=b for a,b in zip(lo,true))
        rad=1-lo[0]-lo[1];assert rad>=0
        assert abs((lo[0]-lo[1])-(true[0]-true[1]))<=rad
        good+=rad<=F(1,20)
        cases+=1
    return cases,good,total,sing


def carry_echo_grade(m):
    # Invariant six-dimensional frame of a physical m-block echo:
    # 3 disjoint flag cylinders with weights 1/2,1/4,1/4.
    W=[F(1,2),F(1,4),F(1,4)]
    sign=[1,1,-1]
    eps=F(1,1<<(20+m.bit_length()))
    q=[]
    for sg in (1,-1):
        I=[i for i,t in enumerate(sign) if sg==t]
        n=len(I)
        # Frame functions include the physical scale. For an affine cylinder
        # of weight w, each t-pinned packet has norm squared w/2, and its
        # projection on either effect eigenspace has norm squared w/4.
        G=[[W[i]/4 if i==j else F(0) for j in I] for i in I]
        h=[F(2)]*n
        add=F(0)
        for j in range(m+1):
            b=[dot(r,h) for r in G]
            # Deterministic sub-grid error, never used as an exact moment.
            g=[[x+eps*(1 if (a+b0+j)%2 else -1)/2 for b0,x in enumerate(r)] for a,r in enumerate(G)]
            y=[x+eps*(1 if (i+j)%2 else -1)/3 for i,x in enumerate(b)]
            c,v=ridge(g,y,[[eps]*n for i in range(n)],[eps]*n,2*n*eps)
            assert dot(h,b)-sum(u*dot(r,c) for u,r in zip(c,G))>=v
            add+=v;h=c
        y=sum(u*dot(r,h) for u,r in zip(h,G))+add
        assert y<=sum(W[i] for i in I)
        q.append(y)
    assert q[0]>F(2,3) and q[1]>F(1,5)
    cert=1-sum(q)
    assert 0<cert<F(1,20)
    return len(W),cert,q[0]-q[1]


from time import monotonic
from verify_factor_observable_residual_stream import (
    pauli_effect, packet, insert, gram_fast, dot_fast, apply_pauli_fast, exact_from_zero, turn, deep_family
)
from verify_factor_observable_residual_interval import omp_fast as omp

def psd_solve(G,b):
    A=[list(map(F,r))+[F(x)] for r,x in zip(G,b)]
    n=len(b);take=[];live=set(range(n));result=[F(0)]*n
    while live:
        i=next((x for x in sorted(live) if A[x][x]),None)
        if i is None:
            assert all(not A[i][j] for i in live for j in (*live,n))
            break
        assert A[i][i]>0
        live.remove(i);take.append(i)
        for x in live:
            p=A[x][i]/A[i][i]
            if p:
                for y in (*live,n):A[x][y]-=p*A[i][y]
    for k,i in reversed(list(enumerate(take))):
        result[i]=(A[i][-1]-sum(A[i][j]*result[j] for j in take[k+1:]))/A[i][i]
    assert [sum(t*v for t,v in zip(row,result)) for row in G]==b
    return result,len(take)

def action_pauli(P,q,n):
    B={}
    for g,w in P.items():
        j,z=apply_pauli_fast(q,g,n)
        insert(B,j,z*w)
    return B

def graded_projection(R,n,sg,keys,get_pair):
    N=len(keys);G=[[F(0)]*N for _ in range(N)];B=[]
    for i,q in enumerate(keys):
        for j,p in enumerate(keys[:i+1]):
            v=F(gram_fast(q,p,n))+sg*get_pair(q,p)
            G[i][j]=G[j][i]=v
        b=F(0)
        for p,v in R.items():b+=v*(gram_fast(q,p,n)+sg*get_pair(q,p))
        B.append(b)
    Y,k=psd_solve(G,B)
    return {q:v for q,v in zip(keys,Y) if v},k

def less_than_cut(U,n,t,h,branch,cap,pcap):
    P,e=pauli_effect(U,n,t,pcap)
    if P is None:return None,(0,0,0)
    seen={};ap={};res=[]
    def pair(q,p):
        key=(q,p) if q[0]<p[0] else (p,q) if p[0]<q[0] else (q,p)
        if key in seen:return seen[key]
        if q not in ap:ap[q]=action_pauli(P,q,n)
        y=F(dot_fast({p:1},ap[q],n),1<<e)
        seen[key]=y;return y
    for a,R in enumerate(branch):
        if len(R)<=cap:
            res.append(R);continue
        # Choose the retained span without its expensive sector Gram. Projection
        # *into* that span uses conditional Gram and hence is a true projection.
        Q,r,k,j=omp(list(R),list(R.values()),n,h,cap,F(0),True)
        if not Q:
            res.append({});continue
        X,rank=graded_projection(R,n,1-2*a,list(Q),pair)
        res.append(X)
    return res,(len(P),len(ap),len(seen))

def final_norm(R,n,t,h,s):
    # Diagonal sector pin without explicitly preparing a postselected state.
    A={}
    for (Q,P),v in R.items():
        C,sg=packet(Q+((1<<t,s),),P,n);insert(A,C,sg*v)
    return F(dot_fast(A,A,n),1<<h)

def graded_stream(n,d,K,pcap=1500):
    t,U=deep_family(n,d)
    Q,r=packet([(1<<i,0) for i in range(n)],set(),n)
    Ru=[{Q:F(r)},{Q:F(r)}]
    h=0;P=1;rows=[]
    T=monotonic()
    for j,g in enumerate(U):
        Ru=[turn(R,g,n) for R in Ru];h+=g[0]=="H"
        size=tuple(map(len,Ru));P=max(P,max(size))
        if max(size)<=K:continue
        W,stamp=less_than_cut(U[j+1:],n,t,h,Ru,K,pcap)
        rows.append((j,size,tuple(map(len,W)) if W is not None else None,stamp))
        if W is None:return None,None,P,rows,monotonic()-T
        Ru=W
    l=final_norm(Ru[0],n,t,h,0);r=final_norm(Ru[1],n,t,h,1)
    assert l+r<=1
    x=exact_from_zero(n,U,t)
    assert 2*l-1<=x<=1-2*r
    err=abs((l-r)-x)
    return l-r,1-l-r,P,rows,monotonic()-T


if __name__=="__main__":
    from sys import argv
    assert all(x=="--stress" for x in argv[1:])
    assert branch_lab()==(90,45,626,122)
    print("90 exact small circuit fixtures, 626 rounded sector Galerkin cuts, 122 redundant tests",flush=True)
    for m in (3,17,64,100):
        q,e,v=carry_echo_grade(m)
        assert q==3 and abs(v-F(1,2))<=e
        print("transported grade echo",m,"physical wires",2*m+3,"branches",q,"bias radius",float(e),"mid",float(v),flush=True)
    if "--stress" in argv:
        for n,d,K in ((9,4,64),(9,6,96)):
            a,v,P,y,t=graded_stream(n,d,K)
            assert a is not None and v>F(1,20)
            print("No fixed-error certificate, exact sectors",n,d,K,"mid radius peak",
                float(a),float(v),P,"cuts",len(y),"seconds",round(t,4),flush=True)
    print("co-moving readout sectors: PASS",flush=True)
