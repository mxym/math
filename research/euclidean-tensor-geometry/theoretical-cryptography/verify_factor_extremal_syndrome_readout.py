"""Integer and cyclotomic replay for FactorExtremalSyndromeReadout.md."""
from itertools import combinations, product


def require(test):
    if not test:
        raise RuntimeError("certificate failed")


def symp(u, v, n):
    mask = (1 << n) - 1
    return (((u & mask) & (v >> n)) ^ ((v & mask) & (u >> n))).bit_count() & 1


def spaces(n, d):
    # All isotropic RREF bases, choosing the bottom row first.
    for pivots in combinations(range(2 * n), d):
        free = []
        for p in pivots:
            js = [j for j in range(p + 1, 2 * n) if j not in pivots]
            s = [0]
            for j in js:
                s += [u | (1 << j) for u in s]
            free.append([u | (1 << p) for u in s])

        def go(k, rows):
            if k < 0:
                yield rows
                return
            for u in free[k]:
                if all(not symp(u, v, n) for v in rows):
                    yield from go(k - 1, rows + (u,))

        yield from go(d - 1, ())


def words(rows):
    ans = [0]
    for u in rows:
        ans += [v ^ u for v in ans]
    return ans[1:]


def collisions(rows, n):
    mask = (1 << n) - 1
    counts = [0] * (1 << n)
    weighted = 0
    for u in words(rows):
        a, b = u & mask, u >> n
        if a & ~b:
            continue
        free = mask ^ b
        weighted += 1 << free.bit_count()
        v = free
        while True:
            counts[a | v] += 1
            if not v:
                break
            v = (v - 1) & free
    require(sum(counts) == weighted)
    require(all((c & (c + 1)) == 0 for c in counts))
    return counts


def hereditary(counts, n, width):
    mask = (1 << n) - 1
    # For x good and y bad, inspect their smallest containing coordinate cube.
    for x, c in enumerate(counts):
        if c:
            continue
        for y, d in enumerate(counts):
            if not d:
                continue
            varying = x ^ y
            sub = varying
            found = False
            while sub:
                if sub.bit_count() <= width and counts[x ^ sub]:
                    found = True
                    break
                sub = (sub - 1) & varying
            require(found)


def number(n, d):
    num, den = 1, 1
    for i in range(d):
        num *= (1 << (2 * (n - i))) - 1
        den *= (1 << (d - i)) - 1
    require(num % den == 0)
    return num // den



def rr(rows):
    basis = {}
    for v in rows:
        while v:
            bit=v.bit_length()
            if bit not in basis:
                basis[bit]=v
                break
            v ^= basis[bit]
    return len(basis)


def good_point(rows, n):
    B=list(rows)
    ans=0
    for i in range(n):
        m=n-i
        # If Z alone is absent, test Z; otherwise Y alone is absent.
        z=1<<m
        is_y=rr(B+[z])==len(B)
        if is_y:
            require(rr(B+[z|1])==len(B)+1)
            ans|=1<<i
        P=[u for u in B if (u&1)^((u>>m&1) if is_y else 0)]
        if P:
            f=P[0]
            B=[(v^f if v in P else v) for v in B if v!=f]
        low=((1<<m)-1)
        C=[((v&low)>>1)|(((v>>m)>>1)<<(m-1)) for v in B]
        require(rr(C)==len(B))
        B=C
    require(not B)
    return ans


def rotate(rows, n, a):
    return [u ^ ((u >> n) & a) for u in rows]


def test_code(n, d, rows, exhaustive=False):
    k=n-d
    width=min(n,1<<(k+1))
    c=collisions(rows,n)
    a=good_point(rows,n)
    require(not c[a])
    if any(c):
        require(sum(bool(v) for v in c) >= (1 << (n-width)))
        p=rotate(rows,n,a)
        m=(1<<n)-1
        require(len({m&u for u in words(p)})==(1<<d)-1)
        require(any(x.bit_count()<=width and not(x&~(u>>n))
                    for u in words(p) for x in [u&m]))
        if exhaustive:
            hereditary(c,n,width)
    return not any(c)


def coupled(t):
    n=2*t
    ans=[(3<<(2*j)) | (2<<(n+2*j)) for j in range(t)]
    ans.append(((1<<n)-1)<<n)
    require(rr(ans)==t+1)
    require(all(not symp(a,b,n) for a,b in combinations(ans,2)))
    return ans


def sharp_eight():
    B=[152, 22, 114, 121, 15, 44, 12, 129]
    n=8
    require(all(B[i]>>j&1==B[j]>>i&1 for i,j in combinations(range(n),2)))
    R=[255,204,240]
    D=[x for x in range(1,256) if all(not ((x&r).bit_count()&1) for r in R)]
    require(len(D)==31)
    G=[255<<n]
    for x in D:
        z=sum(((x&B[i]).bit_count()&1)<<i for i in range(n))
        require((x&z) not in (0,x))
        v=x|(z<<n)
        if rr(G+[v])>len(G):
            G.append(v)
    require(len(G)==n-2 and all(not symp(a,b,n) for a,b in combinations(G,2)))
    c=collisions(G,n)
    require(c[0]==1 and sum(c)==1)
    return G


def padding(rows,n,more):
    m=n+more
    p=[(u&((1<<n)-1))|((u>>n)<<m) for u in rows]
    return p+[1<<(n+i) for i in range(more)]




ZERO = (0,) * 8
ONE = (1,) + (0,) * 7


def scale(a, k):
    return tuple(k * x for x in a)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def zpower(a, r):
    ans = [0] * 8
    for i, v in enumerate(a):
        j = (i + r) % 16
        ans[j % 8] += -v if j >= 8 else v
    return tuple(ans)


def multiply(a, b):
    ans = [0] * 8
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            k = i + j
            ans[k % 8] += u * (-v if k >= 8 else v)
    return tuple(ans)


def conj(a):
    return (a[0],) + tuple(-a[8 - i] for i in range(1, 8))


COS = add(zpower(ONE, 1), zpower(ONE, -1))
ISIN = add(zpower(ONE, 1), scale(zpower(ONE, -1), -1))


def pivot(P, n):
    return P & ((1 << n) - 1), P >> n


def symp(a, b, n):
    x, z = pivot(a, n)
    y, w = pivot(b, n)
    return ((x & w) ^ (y & z)).bit_count() & 1


def trans(a, b, n):
    return a ^ b if symp(a, b, n) else a


def pauli(A, P, n):
    x, z = pivot(P, n)
    i = (x & z).bit_count()
    out = [ZERO] * len(A)
    for v, a in enumerate(A):
        out[v ^ x] = zpower(a, 4 * i + 8 * ((v & z).bit_count() & 1))
    return out


def rot(A, P, sign, n):
    return [add(multiply(a, COS), scale(multiply(b, ISIN), sign))
            for a, b in zip(A, pauli(A, P, n))]




def affine(B):
    if not B:
        return False
    a=next(iter(B))
    return (1<<rr([a^b for b in B]))==len(B)


def cube_equality():
    counts=[]
    for n in range(1,5):
        w_counts=[]
        N=1<<n
        ALL=(1<<N)-1
        for w in range(n+1):
            CNT=0
            width_table={}
            for S in range(N):
                near=[]
                t=S
                while True:
                    if t.bit_count()<=w:
                        near.append(t)
                    if not t:
                        break
                    t=(t-1)&S
                for x in range(N):
                    width_table[x,S]=sum(1<<(x^z) for z in near)
            for terms in combinations(range(N),1<<(n-w)):
                B=sum(1<<v for v in terms)
                anchors=ALL^B
                ok=True
                while anchors:
                    a=anchors&-anchors
                    anchors^=a
                    x=a.bit_length()-1
                    if any(not(B&width_table[x,x^y]) for y in terms):
                        ok=False
                        break
                require(ok==affine(set(terms)))
                if ok:
                    CNT+=1
            w_counts.append(CNT)
        counts.append(w_counts)
    return counts


def structure(n,rows):
    d=n-1
    mask=(1<<n)-1
    c=collisions(rows,n)
    B={i for i,u in enumerate(c) if u}
    require(sum(c)==1<<(n-4) and max(c)==1)
    require(affine(B) and len(B)==1<<(n-4))
    t=next(iter(B))
    A=sum(1<<i for i in range(n) if t^(1<<i) not in B)
    I=mask^A
    require(A.bit_count()>=4)
    t ^= A&-A
    require(all(tau&A != t&A for tau in B))
    G=[0]+words(rows)
    U=[w for w in G if not (w&~A)]
    require(len(U)==1<<(A.bit_count()-4))
    require({w>>n for w in G[1:] if not ((w&mask)&~(w>>n))}=={A})
    pre=[w for w in G if not ((w^(w>>n&t))&A)]
    res=[(w&I)|((w>>n&I)<<n) for w in pre]
    require(len(set(res))==len(res))
    require(len(res).bit_length()-1 in (I.bit_count(),I.bit_count()-1))
    require(all((w&I)&~(w>>n) for w in res if w))
    return A,I,t,U


# Work with signed Pauli triples (x,z,k): i^k X^x Z^z.
def pm(p,q):
    x,z,k=p
    a,b,j=q
    return x^a,z^b,(k+j+2*((z&a).bit_count()&1))%4


def pack(p,n):
    return p[0]|(p[1]<<n)


def ag(state,p):
    x,z,k=p
    B=[ZERO]*len(state)
    for u,a in enumerate(state):
        B[u^x]=zpower(a,4*k+8*((u&z).bit_count()&1))
    return B


def factor(state,op):
    return [add(a,b) for a,b in zip(state,ag(state,op))]


def product_projection(state,L):
    for p in L:
        state=factor(state,p)
    return state


def basis(p,n):
    g=[];G=[]
    for q in p:
        t=pack(q,n)
        if rr(G+[t])>len(G):
            G.append(t);g.append(q)
    return g


def signed_group(rows,n,b):
    ans=[(0,0,0)]
    gens=[]
    for j,u in enumerate(rows):
        x,z=pivot(u,n)
        g=(x,z,((x&z).bit_count()+2*(b>>j&1))%4)
        gens.append(g)
        ans += [pm(g,p) for p in ans]
    return ans,gens


def local_axis(s,y):
    if y:
        return ONE, zpower(ONE,4+8*s)
    return (ZERO,ONE) if s else (ONE,ZERO)


def local_input(n,A,t,s):
    vals=[ONE]
    for i in range(n):
        M=local_axis(s>>i&1,t>>i&1) if A>>i&1 else (COS,ISIN)
        vals=[multiply(z,M[0]) for z in vals]+[multiply(z,M[1]) for z in vals]
    return vals


def coeffs(n,A,t,spaces,Phases):
    # Columns of a four-bit syndrome for U on the active coordinates.
    wt=[i for i in range(n) if A>>i&1]
    allowed=[z for z in range(1<<n) if not (z&~A)]
    R=basis([(x,0,0) for x in allowed if all(not((x&u).bit_count()&1) for u in spaces)],n)
    R=[p[0] for p in R]
    require(len(R)==4)
    ell=next(x for x in allowed if all(((x&u).bit_count()&1)==Phases[u] for u in spaces))
    def syndrome(z):
        return sum(((z&r).bit_count()&1)<<i for i,r in enumerate(R))
    reps={}
    for z in allowed:
        reps.setdefault(syndrome(z),z)
    require(len(reps)==16)
    for s in reps.values():
        F=[ONE]+[ZERO]*15
        def term(i,j):
            e=local_axis(s>>i&1,t>>i&1)
            g=add(multiply(conj(e[0]),ISIN if j else COS),
                  multiply(conj(e[1]),COS if j else ISIN))
            return scale(g,(-1 if j and ell>>i&1 else 1))
        for i in wt:
            si=syndrome(1<<i)
            K0,K1=term(i,0),term(i,1)
            F=[add(multiply(F[u],K0),multiply(F[u^si],K1)) for u in range(16)]
        ref=ZERO
        for u in spaces:
            z=ONE
            for i in wt:
                z=multiply(z,term(i,u>>i&1))
            ref=add(ref,z)
        require(F[0]==ref)
        yield s,F[0]


def coherent(n,rows,b):
    A,I,t,U=structure(n,rows)
    G,gens=signed_group(rows,n,b)
    pu={x:k//2 for x,z,k in G if z==0 and not (x&~A)}
    require(set(pu)==set(U))
    g0=basis([p for p in G if not ((p[0]^(p[1]&t))&A)],n)
    full=basis(g0+gens,n)
    f=full[len(g0):]
    cmp=[ZERO]*(1<<n)
    nY=(t&A).bit_count()
    count=0
    for s,c in coeffs(n,A,t,U,pu):
        state=local_input(n,A,t,s)
        pri=product_projection(state,g0)
        high=[]
        for x,z,k in g0:
            # The active Hermitian Pauli factors in this term have eigenvalue
            # (-1)^dot(s,z_A). Re-express phase on the inactive operator.
            ph=(k-(x&z&A).bit_count()+2*((s&z&A).bit_count()&1))%4
            high.append((x&I,z&I,ph))
        require(product_projection(state,high)==pri)
        target=product_projection(pri,f)
        B=pri
        for j,p in enumerate(f):
            g=next((z&t,z,((z&t).bit_count()+2*((z&s).bit_count()&1))%4)
                   for z in range(1<<n) if not(z&~A) and
                   all(symp(pack((z&t,z,0),n),pack(q,n),n)==int(i==j)
                       for i,q in enumerate(f)))
            B=factor(B,pm(p,g))
        require(target==B)
        cmp=[add(d,multiply(c,x)) for d,x in zip(cmp,B)]
        count+=1
    direct=product_projection(local_input(n,0,0,0),gens)
    require(cmp==[scale(x,1<<nY) for x in direct])
    return count


def extend(n,rows,P):
    require(all(not symp(h,P,n) for h in rows))
    x,z=pivot(P,n)
    g=[(h&((1<<n)-1))|((h>>n)<<(n+1)) for h in rows]
    g.append((1<<n)|x|(z<<(n+1)))
    return tuple(g)


def run_pauli():
    n=4
    count=0
    for row in spaces(n,n-1):
        c=collisions(row,n)
        if sum(c)==1:
            structure(n,row)
            count+=1
    require(count==288)
    # Four-site extremal, five active sites, and five sites with a
    # genuinely unpeelable inactive site, respectively.
    G=[(4,tuple(coupled(2))),(5,(899,36,40,80)),(5,(56,84,770,641))]
    require(structure(5,G[-1][1])[1]==16)
    require(any((h>>5)&16 for h in G[-1][1]))
    n,base=G[-1]
    for _ in range(2):
        P=next(p for p in range(1,1<<(2*n)) if p not in words(base)
               and all(not symp(p,h,n) for h in base))
        base=extend(n,base,P)
        n+=1
        G.append((n,base))
    checks=0
    for n,rows in G:
        for b in (0,1,(1<<(n-1))-1):
            checks+=coherent(n,rows,b)
    return count,checks


if __name__=="__main__":
    print("all cube equality sets by n and codimension:",cube_equality(),flush=True)
    print("four-site extreme spaces / exact coherent terms:",run_pauli(),flush=True)
    print("extremal closed-threshold Pauli reduction: exact checks pass")
