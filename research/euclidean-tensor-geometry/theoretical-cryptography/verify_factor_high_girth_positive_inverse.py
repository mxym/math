"""Finite rational tests for high-girth positive inverse reduction."""
from collections import deque
from fractions import Fraction as F
from itertools import combinations
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O.")
rng=Random(137819)


def mat(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def sol(A,rhs):
    x=[row[:]+[b] for row,b in zip(A,rhs)]
    n=len(x)
    for i in range(n):
        p=next(j for j in range(i,n) if x[j][i])
        x[i],x[p]=x[p],x[i]
        q=x[i][i]
        for j in range(i+1,n):
            if x[j][i]:
                r=x[j][i]/q
                for k in range(i,n+1):
                    x[j][k]-=r*x[i][k]
    ans=[F(0)]*n
    for i in range(n-1,-1,-1):
        ans[i]=(x[i][-1]-sum(x[i][j]*ans[j] for j in range(i+1,n)))/x[i][i]
    return ans


def diag_inv(A,v):
    return sol(A,[F(int(v==j)) for j in range(len(A))])[v]


def ldl(A):
    n=len(A)
    H=[row[:] for row in A]
    for i in range(n):
        z=H[i][i]
        assert z>0
        J=[j for j in range(i+1,n) if H[j][i]]
        for j in J:
            for k in J:
                H[j][k]-=H[j][i]*H[i][k]/z


def degree(A,i):
    return sum(bool(c) for j,c in enumerate(A[i]) if i!=j)


def edge_indices(A):
    return [(i,j) for i,j in combinations(range(len(A)),2) if A[i][j]]


def setedge(M,i,j,w):
    M[i][j]=M[j][i]=F(w)


def degree_split(A,k,J):
    n=len(A)
    B=mat(n*k)
    N=[[j for j,c in enumerate(row) if j!=i and c] for i,row in enumerate(A)]
    for i in range(n):
        for r in range(k):
            B[i*k+r][i*k+r]=A[i][i]
        for r in range(k-1):
            a,b=i*k+r,i*k+r+1
            B[a][a]+=J
            B[b][b]+=J
            setedge(B,a,b,-J)
    for i,j in edge_indices(A):
        u=i*k+N[i].index(j)
        v=j*k+N[j].index(i)
        setedge(B,u,v,k*A[i][j])
    assert all(degree(B,i)<=3 for i in range(n*k))
    return B


def subdivide(A,L):
    n=len(A)
    E=edge_indices(A)
    B=mat(n+len(E)*(L-1))
    for i in range(n):
        B[i][i]=A[i][i]-sum(abs(c) for j,c in enumerate(A[i]) if i!=j)
    for h,(i,j) in enumerate(E):
        w=abs(A[i][j])
        vs=[i]+list(range(n+h*(L-1),n+(h+1)*(L-1)))+[j]
        for t,(u,v) in enumerate(zip(vs,vs[1:])):
            setedge(B,u,v,L*A[i][j] if t==0 else -L*w)
            B[u][u]+=L*w
            B[v][v]+=L*w
    return B


def random_A(n,d):
    A=mat(n)
    for i in range(n):
        A[i][i]=F(1)
    E=list(combinations(range(n),2))
    rng.shuffle(E)
    for i,j in E:
        if degree(A,i)<d and degree(A,j)<d and rng.randrange(3):
            setedge(A,i,j,F(rng.choice((-2,-1,1,2)),8*d))
    return A


def matrix_replay():
    split=paths=0
    k,C,b=5,11,1234567
    for n in (3,4,5,6):
        for _ in range(3):
            A=random_A(n,5)
            B=degree_split(A,k,k*k*(b+C))
            ldl(B)
            for i in range(n):
                for p in (0,2,4):
                    e=abs(diag_inv(B,i*k+p)-diag_inv(A,i)/k)
                    assert e<=40*C*C/F(b)
                    split+=1
    for n in (3,4,5):
        for L in (2,4,6):
            A=random_A(n,3)
            B=subdivide(A,L)
            ldl(B)
            for i in range(n):
                v=[F(int(i==j)) for j in range(len(B))]
                S=sol(B,v)
                assert S[:n]==sol(A,v[:n])
                paths+=1
    return split,paths


ID=(1,0,0,1)
US=(1,2,0,1)
UI=(1,-2,0,1)
VS=(1,0,2,1)
VI=(1,0,-2,1)
GEN=(US,UI,VS,VI)


def mm(a,b,m):
    return ((a[0]*b[0]+a[1]*b[2])%m,
            (a[0]*b[1]+a[1]*b[3])%m,
            (a[2]*b[0]+a[3]*b[2])%m,
            (a[2]*b[1]+a[3]*b[3])%m)


def unit_at(i):
    return 3*(i//2)+i%2+1


def unit_index(x):
    return 2*(x//3)+x%3-1


def group_count(m):
    return 8*m**3//9


def decode(x,m):
    sh=2*m//3
    if x<sh*m*m:
        t,b=divmod(x,m)
        z,c=divmod(t,m)
        a=unit_at(z)
        d=(pow(a,-1,m)*(1+b*c))%m
    else:
        y=x-sh*m*m
        t,d=divmod(y,m)
        z,c=divmod(t,sh)
        a,c=3*z,unit_at(c)
        b=(pow(c,-1,m)*(a*d-1))%m
    return a,b,c,d


def encode(G,m):
    a,b,c,d=G
    sh=2*m//3
    if a%3:
        return (unit_index(a)*m+c)*m+b
    return sh*m*m+(a//3*sh+unit_index(c))*m+d


def cap(k):
    m=3**k
    N=group_count(m)
    t=2*encode(ID,m)
    r=2*N
    G=[[] for _ in range(r+1)]
    for j in range(N):
        W=decode(j,m)
        for d in (0,1):
            u=2*j+d
            G[u]=[2*encode(mm(W,g,m),m)+d for g in GEN[2*d:2*d+2]]
            G[u].append(r if j==t//2 else (u^1))
    G[r]=[t,t^1]
    assert all(v in G[w] for v,L in enumerate(G) for w in L)
    return G,r


def comp_size(G,u):
    todo=[u]
    done={u}
    for v in todo:
        for w in G[v]:
            if w not in done:
                done.add(w)
                todo.append(w)
    return len(done)


def group_replay():
    entries=0
    for k in (1,2,3):
        m=3**k
        ids=range(group_count(m))
        if k==3:
            ids=rng.sample(ids,300)
        for i in ids:
            a,b,c,d=G=decode(i,m)
            assert (a*d-b*c)%m==1 and encode(G,m)==i
            entries+=1
        g,root=cap(k)
        assert comp_size(g,root)==len(g)
        assert all(len(g[i])==3 for i in range(root)) and len(g[root])==2
        t=encode(ID,m)
        p=t
        uset=set()
        for i in range(m):
            assert p not in uset
            uset.add(p)
            p=encode(mm(decode(p,m),US,m),m)
        assert p==t and m&1
    words=0
    for k in range(2,11):
        m=3**k
        stack=[(ID,-1,0)]
        while stack:
            g,p,j=stack.pop()
            if j:
                assert g!=ID
                words+=1
            if j+1<k:
                for s,h in enumerate(GEN):
                    if p>=0 and s==p^1:
                        continue
                    stack.append((mm(g,h,m),s,j+1))
    return entries,words


def root_mom(G,r,L):
    q={r:1}
    ret=[]
    for i in range(L+1):
        ret.append(q.get(r,0))
        T={}
        for a,v in q.items():
            for b in G[a]:
                T[b]=T.get(b,0)+v
        q=T
    return ret


def cap_scalar():
    G,r=cap(1)
    n=len(G)
    moments=root_mom(G,r,6)
    assert not moments[1] and not moments[3]
    exact=[]
    for sign in (1,-1):
        B=mat(n)
        for i in range(n):
            B[i][i]=F(5)
            for j in G[i]:
                B[i][j]=F(sign)
        g=diag_inv(B,r)
        approx_vals=[]
        for j in range(7):
            a=sum(t*F(-sign,5)**k/5 for k,t in enumerate(moments[:j+1]))
            assert abs(a-g)<= F(1,2)*F(3,5)**(j+1)
            approx_vals.append(a)
        exact.append((g,approx_vals))
    g1,a1=exact[0]
    g2,a2=exact[1]
    assert a1[:5]==a2[:5] and g1!=g2
    # Compare both full marked inverses against separate direct Schur
    # complements, using a core with the two sheets' sign gauges.
    checks=0
    c=a1[4]
    for w in (F(2,9),-F(3,11)):
        for s,g in [(1,g1),(-1,g2)]:
            P=mat(n+2)
            P[0][0]=2+c
            P[1][1]=F(2)
            setedge(P,0,1,s*w)
            setedge(P,0,2+r,F(s))
            for i in range(n):
                P[i+2][i+2]=F(5)
                for j in G[i]:
                    P[i+2][j+2]=F(s)
            S=[[F(2)+c-g,w],[w,F(2)]]
            assert diag_inv(P,0)==diag_inv(S,0)
            main=diag_inv([[F(2),w],[w,F(2)]],0)
            assert abs(main-diag_inv(S,0))<=2*abs(c-g)
            checks+=1
    return moments,checks


def add_cap_all(G,cap_edge,r):
    H=[list(x) for x in G]
    for i,row in enumerate(G):
        for _ in range(3-len(row)):
            n=len(H)
            H.extend([[n+j for j in a] for a in cap_edge])
            H[i].append(n+r)
            H[n+r].append(i)
    return H


def girth(G):
    ret=len(G)+1
    for u in range(len(G)):
        depth={u:0}
        parent={u:-1}
        q=[u]
        for v in q:
            if 2*depth[v]>=ret:
                continue
            for w in G[v]:
                if w not in depth:
                    depth[w]=depth[v]+1
                    parent[w]=v
                    q.append(w)
                elif parent[v]!=w:
                    ret=min(ret,depth[v]+depth[w]+1)
    return ret


def topo_replay():
    c,r=cap(1)
    # Six-cycle corresponds to an even 2-subdivision of a triangle.
    U=[[(j-1)%6,(j+1)%6] for j in range(6)]
    G=add_cap_all(U,c,r)
    H=[[2*v+(s^1) for v in G[u]]
       for u in range(len(G)) for s in (0,1)]
    n=len(H)
    for v,row in enumerate(H):
        assert len(row)==len(set(row))==3 and v not in row
        assert all((v^u)&1 and v in H[u] for u in row)
    assert comp_size(H,0)==n
    g=girth(H)
    assert g>=girth(G) and g%2==0
    # All low weighted moments ignore off-diagonal sign choices.
    seq=[]
    for flip in (0,1):
        w={v: F(1) for v in [0]}
        cur=[]
        for _ in range(g):
            cur.append(w.get(0,F(0)))
            nxt={}
            for i,a in w.items():
                nxt[i]=nxt.get(i,F(0))+a*3
                for j in H[i]:
                    s=-1 if flip and min(i,j)%5==0 else 1
                    nxt[j]=nxt.get(j,F(0))+s*a
            w=nxt
        seq.append(cur)
    assert seq[0]==seq[1]
    return n,g


if __name__=="__main__":
    print("marked split and exact subdivision inverses:",matrix_replay())
    print("prime-power label and reduced-word checks:",group_replay())
    print("cap return moments and sector inverse comparisons:",cap_scalar())
    print("cubic bipartite completed order and girth:",topo_replay())
    print("PASS high-girth positive inverse")
