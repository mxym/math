"""Replay Bell-syndrome uniformity reduction with integer arithmetic."""
from itertools import combinations, product


def require(ok):
    if not ok:
        raise RuntimeError("certificate failed")


def A(x):
    # x+2z packing: 0=I, 1=X, 2=Z, 3=Y.
    return (0, 2, 3, 1)[x]


def triple(c,t):
    return (c, A(c) ^ (3*t), A(A(c)) ^ (2*t))


def label(v, E, word):
    tags=[(word>>i)&1 for i in range(v)]
    C=[(word>>(v+2*i))&3 for i in range(v)]
    P=[]
    for i in range(v):
        P += [((C[i]>>j)&1) | (tags[i]<<1) for j in range(2)]
    P += [tags[i] | (tags[(i+1)%v]<<1) for i in range(v)]
    for i in range(v):
        P += triple(C[i], tags[i])
    for i,j in E:
        P += triple(C[i]^C[j]^tags[i],tags[i])
    return P


def pack(L):
    return sum(c<<(2*i) for i,c in enumerate(L))


def allowed_count(v,E):
    return sum(all(c[a]!=c[b] for a,b in E)
               for c in product((0,2,3),repeat=v))


def check(v,E,full=False):
    d=3*v
    g=[label(v,E,1<<j) for j in range(d)]
    P=6*v+3*len(E)
    N=2*P
    W=10*v+4*len(E)
    delta=max(sum(i in z for z in E) for i in range(v))
    b=((1<<d)-(1<<v))|(len(E)&1)
    require(all(len(row)==P and 2*sum(bool(c) for c in row)<=12+6*delta for row in g))
    pairs=[pack(row) for row in g]
    L=[0]
    for u in pairs:
        L += [u^w for w in L]
    require(len(set(L))==1<<d)
    forb=((1<<(2*P))-1)//3
    ans=0
    for u,z in enumerate(L[1:],1):
        x=z&forb
        w=(z>>1)&forb
        if x&~w:
            continue
        require(u&((1<<v)-1)==(1<<v)-1)
        require(2*(x|w).bit_count()==W)
        require((x&w).bit_count()%2==(b&u).bit_count()%2)
        ans+=1
    require(ans==allowed_count(v,E))
    require(ans**4 * (1<<N) < 1<<(2*W))
    if full:
        # Independently use product Bell probabilities [1,2,1,0]/4
        # (packed outcomes XX bit + twice ZZ bit) and convolve syndromes.
        gamma=[0]*(1<<d)
        gamma[0]=1
        for i in range(P):
            a=sum((x[i]&1)<<j for j,x in enumerate(g))
            z=sum((x[i]>>1)<<j for j,x in enumerate(g))
            gamma=[gamma[u]+2*gamma[u^a]+gamma[u^z] for u in range(1<<d)]
        scale=4**P
        require(sum(gamma)==scale)
        require(all(c>0 for c in gamma))
        err=[(x<<d)-scale for x in gamma]
        require((err[b]<<(W//2))==ans*scale)
        require((max(map(abs,err))<<(W//2))==ans*scale)
        require((sum(x*x for x in err)<<W)==ans*(scale*scale<<d))
    return len(L), ans


def degree4(n,E):
    J=[[] for i in range(n)]
    for i,j in E:
        J[i].append(j)
        J[j].append(i)
    edges=set()
    incidence={}
    k=0
    for i,row in enumerate(J):
        if not row:
            k+=1
            continue
        con=list(range(k,k+len(row)+1))
        k+=len(row)+1
        for j,h in enumerate(row):
            u,p,q=k,k+1,k+2
            k+=3
            incidence[i,h]=u
            for x in (con[j],u,con[j+1]):
                edges.add(tuple(sorted((p,x))))
                edges.add(tuple(sorted((q,x))))
            edges.add((p,q))
    for i,j in E:
        edges.add(tuple(sorted((incidence[i,j],incidence[j,i]))))
    return k,sorted(edges)


def check_degree():
    g=0
    for term in product(range(3),repeat=3):
        vals=[1 for a,b in product(range(3),repeat=2)
              if a!=b and all(c not in (a,b) for c in term)]
        require(len(vals)==(2 if len(set(term))==1 else 0))
    for n,E in [(1,[]),(2,[(0,1)]),(5,list(combinations(range(5),2)))]:
        k,H=degree4(n,E)
        require(max(sum(i in z for z in H) for i in range(k))<=4)
        if k<=10:
            require(allowed_count(k,H)==(1<<(2*len(E)))*allowed_count(n,E))
        g+=1
    return g


def main():
    total=graphs=0
    for v in range(1,5):
        P=list(combinations(range(v),2))
        for b in range(1<<len(P)):
            E=[z for j,z in enumerate(P) if b>>j&1]
            n,colors=check(v,E,full=False)
            total+=n
            graphs+=1
    print("all labelled small graphs, latent words:",graphs,total)
    direct=[(1,[]),(2,[(0,1)]),(3,list(combinations(range(3),2))),
            (4,[(0,1),(1,2),(2,3),(0,3)]),(4,list(combinations(range(4),2)))]
    print("independent exact-syndrome convolutions:",[check(v,E,True)[1] for v,E in direct])
    print("exact local degree-four gadget, complete transformed examples:",check_degree())
    print("Bell uniformity/counting reduction exact checks pass")


if __name__=="__main__":
    main()
