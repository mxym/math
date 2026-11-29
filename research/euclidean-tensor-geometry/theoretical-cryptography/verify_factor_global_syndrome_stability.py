"""Integer replay for FactorGlobalSyndromeStability.md (stdlib only)."""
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


for n in range(1, 6):
    for deficit in range(2):
        d, width = n - deficit, 2 + 2 * deficit
        examined, bad_min, chi_min = 0, 1 << n, 1 << n
        nonuniform = 0
        # Full rank n=5 is smaller than deficit one; larger n excluded.
        for rows in spaces(n, d):
            examined += 1
            c = collisions(rows, n)
            w = sum(c)
            if not w:
                continue
            nonuniform += 1
            bad_min = min(bad_min, sum(bool(v) for v in c))
            chi_min = min(chi_min, w)
            require(sum(bool(v) for v in c) >= (1 << max(0, n - width)))
            if n <= 4:
                hereditary(c, n, width)
        require(examined == number(n, d))
        if d:
            require(nonuniform > 0 and bad_min == chi_min == (1 << max(0, n - width)))
        else:
            require(not nonuniform)
        print(n, d, examined, nonuniform, bad_min if d else None, chi_min if d else None, flush=True)

# Sharp family at every n>=4, with only one matching nonidentity word
# (YYYY on first four sites), and optionally any number of X checks.
for n in range(4, 12):
    rows = [1 | (8 << n), 2 | (4 << n), 4 | (2 << n), 8 | (1 << n)]
    code = [rows[0] ^ rows[1], rows[2], rows[3]]
    code.extend(1 << i for i in range(4, n))
    c = collisions(code, n)
    require(set(c) == {0, 1} and sum(c) == 1 << (n - 4))
    nz = [u for u in words(code) if ((u & ((1 << n) - 1)) & ~(u >> n)) == 0]
    require(nz == [15 | (15 << n)])
print("global syndrome defect bounds: exact checks pass")
