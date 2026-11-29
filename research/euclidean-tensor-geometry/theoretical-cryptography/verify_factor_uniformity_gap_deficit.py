"""Integer replay for FactorUniformityGapDeficit.md (stdlib only)."""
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


def main():
    tested=0
    good=0
    for n in range(1,5):
        for d in range(n+1):
            j=0
            for rows in spaces(n,d):
                good+=test_code(n,d,rows,True)
                j+=1
            require(j==number(n,d))
            tested+=j
    require(tested==np_by_size())
    print("all small isotropic spaces/fully uniform cases:",tested,good)
    for t in range(1,7):
        n=2*t
        G=coupled(t)
        c=collisions(G,n)
        require(c[0]==1 and sum(c)==1)
        test_code(n,t+1,G)
    G=sharp_eight()
    for p in range(4):
        c=collisions(padding(G,8,p),8+p)
        require(sum(c)==1<<p and max(c)==1)
        test_code(8+p,6+p,padding(G,8,p))
    print("six coupled-block examples; sharp k=2 8-site code and three paddings pass")


def np_by_size():
    return sum(number(n,d) for n in range(1,5) for d in range(n+1))


if __name__=="__main__":
    main()
