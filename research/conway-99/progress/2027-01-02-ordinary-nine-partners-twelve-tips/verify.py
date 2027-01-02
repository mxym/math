"""Generate nine through-blocks, matchings and all extensions from scratch."""
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib, subprocess, tempfile

def mask(a):
    return sum(1 << i for i in a)

def points(m):
    return tuple(i for i in range(11) if m >> i & 1)

def triples(k):
    star = tuple(1 | 6 << (2*i) for i in range(k))
    def fits(t, u):
        return (t & u).bit_count() <= 1
    def add(chosen, left):
        if len(chosen) == 9:
            n = [sum(t >> i & 1 for t in chosen) for i in range(9)]
            if min(n) > 0 and max(n) == k:
                yield tuple(sorted(chosen))
            return
        if len(chosen) + len(left) < 9:
            return
        for j, t in enumerate(left):
            addable = [u for u in left[j+1:] if fits(t, u)]
            yield from add(chosen + (t,), addable)
    choices = [mask(a) for a in combinations(range(1, 9), 3)]
    yield from add(star, [t for t in choices if all(fits(t, u) for u in star)])

def rooted_bases(k):
    # Permute the k pairs of the initial star, their ends and the unused labels.
    raw = set(triples(k))
    assert len(raw) == {3:176, 4:2368}[k]
    pairs = [(2*i+1, 2*i+2) for i in range(k)]
    perms = []
    for ordering in permutations(pairs):
        for flips in product(*(permutations(p) for p in ordering)):
            for rest in permutations(range(2*k+1, 9)):
                perms.append((0,) + sum(flips, ()) + rest)
    while raw:
        x = min(raw)
        yield x
        for g in perms:
            raw.discard(tuple(sorted(mask(g[i] for i in points(t)) for t in x)))

def matchings(x):
    # Enumerate the group preserving the list of nine triples.
    degree = [sum(t >> i & 1 for t in x) for i in range(9)]
    closing = [[points(t)[:2] for t in x if max(points(t)) == i] for i in range(9)]
    def autos(p):
        k = len(p)
        if k == 9:
            assert set(mask(p[i] for i in points(t)) for t in x) == set(x)
            yield p
            return
        for i in range(9):
            if i not in p and degree[i] == degree[k]:
                if all(mask((p[a],p[b],i)) in x for a,b in closing[k]):
                    yield from autos(p+(i,))
    group = [g + h for g in autos(()) for h in ((9,10),(10,9))]
    banned = {a for t in x for a in combinations(points(t),2)}
    def perfect(r):
        if not r:
            yield ()
            return
        i = r[0]
        for j in r[1:]:
            if (i,j) not in banned:
                for tail in perfect(tuple(h for h in r[1:] if h != j)):
                    yield ((i,j),)+tail
    out = set()
    for u in range(11):
        for y in perfect(tuple(i for i in range(11) if i!=u)):
            out.add(min(tuple(sorted(tuple(sorted((g[i],g[j]))) for i,j in y)) for g in group))
    return sorted(out)

def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    bases = sorted(set(rooted_bases(3)) | set(rooted_bases(4)))
    rows = []
    for i,x in enumerate(bases):
        for mat in matchings(x):
            rows.append((i, *x, *map(mask,mat)))
    data = ''.join(' '.join(map(str,row))+'\n' for row in rows).encode('ascii')
    assert len(bases)==14 and len(rows)==197
    assert hashlib.sha256(data).hexdigest()=='a9d3704df4e6259c34ee1864447fee2d89d71ba2aac3b31efd0c11fd4f3fb84f'
    print('bases',len(bases),'matched frames',len(rows),flush=True)
    with tempfile.TemporaryDirectory() as temp:
        exe = Path(temp)/'extend'
        src = Path(__file__).resolve().with_name('extend.cpp')
        subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',str(exe)],check=True)
        out = subprocess.run([str(exe)],input=data,stdout=subprocess.PIPE,check=True).stdout.splitlines()
    assert len(out)==len(rows)
    nodes = 0
    for i,line in enumerate(out):
        idx,base,count,visited,found=map(int,line.split())
        assert (idx,base)==(i,rows[i][0]) and 0<count<=128 and visited>0 and found==0
        nodes += visited
    assert nodes==41911873
    print('PASS: 197 frames,',nodes,'nodes, no extension')

if __name__=='__main__':
    main()
