"""All normalized real C8 x three cube frames, and the saturated alternating colors.
No assertion of graph realization; only relabelings and necessary contacts are used.
"""
from itertools import permutations, product, combinations
from collections import Counter
P=list(permutations(range(4)))
index={p:i for i,p in enumerate(P)}
mul=[[index[tuple(a[b[k]] for k in range(4))] for b in P] for a in P]
inv=[next(j for j in range(24) if mul[i][j]==0) for i in range(24)]
four=[i for i,p in enumerate(P) if len({0,p[0],p[p[0]],p[p[p[0]]]})==4]
def matches(w):
    p,q,r,s=w; a={}
    for (i,j),(u,v) in zip(((0,1),(0,2),(1,2)),((0,q),(0,r),(p,s))):
        a[i,j]=u,v;a[j,i]=inv[u],inv[v]
    return a
def orbit(w):
    a=matches(w); out=set()
    for i,j,k in permutations(range(3)):
        for f in (0,1):
            U,V=a[i,j][f],a[i,k][f]
            z=(mul[inv[V]][mul[a[j,k][f]][U]],mul[inv[U]][a[i,j][1-f]],
               mul[inv[V]][a[i,k][1-f]],mul[inv[V]][mul[a[j,k][1-f]][U]])
            for g in range(24):
                out.add(tuple(mul[g][mul[x][inv[g]]] for x in z))
    return out

def field(b):
    return sum(1<<j for j in b)

def ids(m):
    while m: b=m&-m; yield b.bit_length()-1; m-=b
S=0x0f0f0f; A=2**24-1; R=range(24)
def ck(w):
    nb=[0]*24
    L=[field(8*(i//8)+j for j in range(8) if j//4!=i%8//4 and j%4!=i%4) for i in R]
    for (i,j),pp in matches(w).items():
        for s,rr in enumerate(pp):
            for a,b in enumerate(P[rr]):nb[8*i+4*s+a]|=1<<(8*j+4*s+b)
    NN=[a|b for a,b in zip(L,nb)]
    local={q:[field(x) for x in combinations(range(8),q) if q!=3 or 0<(field(x)&15).bit_count()<3] for q in (1,2,3,4)}
    def make(q):
        tr=[{g:sum(nb[a+8*i] for a in ids(g)) for g in local[q]} for i in range(3)]
        out=[]
        for a in local[q]:
            for b in local[q]:
                if tr[0][a]&b<<8:continue
                z=a|b<<8;forb=tr[0][a]|tr[1][b]
                for c in local[q]:
                    if forb&c<<16:continue
                    m=z|c<<16
                    d=tuple(3-(L[v]&m).bit_count() if m>>v&1 else 1+(L[v]&m).bit_count()-(nb[v]&m).bit_count() for v in R)
                    if min(d)>=0:out.append((m,d))
        return out
    o=make(4)
    if not o:return Counter()
    hist=Counter()
    for a,d in o:
        if 12+sum((L[v]&a).bit_count() for v in ids(a))//2!=20:continue
        pp=verify(a,d,NN)
        hist[pp]+=1
    return hist

def verify(a,d,NN):
    # u_i and z_i on known frame R. Inner products of z_i use the full true sources.
    sig=a^S;u=[[(1 if sig>>v&1 else -1)*int((a^(255<<(8*j)))>>v&1) for v in R] for j in range(3)]
    z=[[sum(u[s][v] for s in range(3))-2*u[i][v] for v in R] for i in range(3)]
    nt=Counter();rr=[]
    for i in range(3):
        for p in ids(field(v for v in R if z[i][v]==2)):
            for m in ids(field(v for v in R if z[i][v]==-2)):
                if NN[p]>>m&1:continue
                W=tuple(z[i][v]-3*(v==p)+3*(v==m)+(NN[v]>>p&1)-(NN[v]>>m&1) for v in R)
                assert all(abs(t)<=1 for t in W)
                rr.append((i,p,m,W));nt[i]+=1
    assert sorted(nt.values())==[1,1,2]
    def dd(x,y):
        return 21*(x==y)-7*(NN[x]>>y&1)+2
    for (i,p,m,W),(j,h,k,V) in combinations(rr,2):
        # W=z_i-d_p+d_m, V=z_j-d_h+d_k, with z.d_x=7z(x).
        dv=(42 if i==j else 10)+7*(-z[i][h]+z[i][k]-z[j][p]+z[j][m])+dd(p,h)-dd(p,k)-dd(m,h)+dd(m,k)
        if i!=j:
            assert dv==10
            continue
        assert dv==0
        mark={p:-1,m:1,h:1,k:-1}
        assert all(sum(1 for j in mark if NN[t]>>j&1)==1 and sum(mark[j] for j in mark if NN[t]>>j&1)==mark[t] for t in mark)
        assert all(d[t]==2 for t in mark)
        # Both simultaneous flips have opposite cube signs, same majority set.
        assert all(W[v]+V[v]==0 for v in range(8*i,8*i+8))
        assert all(abs(W[v]+V[v])==(not (a>>v&1)) for v in R if v//8!=i)
    return tuple(sorted(nt.values()))
D={(p,q,r,mul[p][s]) for p,q,r,s in product(range(24),four,four,four)}
hist=Counter();raw=0;orbits=0
while D:
    w=min(D);o=orbit(w);assert o<=D;D-=o;orbits+=1;raw+=len(o);hist.update(ck(w))
assert raw==5184 and orbits==36 and hist=={(1,1,2):8}
print('PASS:',raw,'frames /',orbits,'types;',dict(hist))
