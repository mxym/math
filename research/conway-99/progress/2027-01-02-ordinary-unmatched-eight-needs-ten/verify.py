"""Generate eight through-blocks, matchings and all extensions from scratch."""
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
        if len(chosen) == 8:
            n = [sum(t >> i & 1 for t in chosen) for i in range(D)]
            if min(n) > 0 and max(n) == k:
                yield tuple(sorted(chosen))
            return
        if len(chosen) + len(left) < 8:
            return
        for j, t in enumerate(left):
            addable = [u for u in left[j+1:] if fits(t, u)]
            yield from add(chosen + (t,), addable)
    choices = [mask(a) for a in combinations(range(1, D), 3)]
    yield from add(star, [t for t in choices if all(fits(t, u) for u in star)])

def rooted_bases(k):
    # Permute the k pairs of the initial star, their ends and the unused labels.
    raw = set(triples(k))
    print('initial',D,k,len(raw),flush=True)
    pairs = [(2*i+1, 2*i+2) for i in range(k)]
    perms = []
    for ordering in permutations(pairs):
        for flips in product(*(permutations(p) for p in ordering)):
            for rest in permutations(range(2*k+1, D)):
                perms.append((0,) + sum(flips, ()) + rest)
    while raw:
        x = min(raw)
        yield x
        for g in perms:
            raw.discard(tuple(sorted(mask(g[i] for i in points(t)) for t in x)))

def matchings(x):
    # Enumerate the group preserving the list of eight triples.
    degree = [sum(t >> i & 1 for t in x) for i in range(D)]
    closing = [[points(t)[:2] for t in x if max(points(t)) == i] for i in range(D)]
    def autos(p):
        k = len(p)
        if k == D:
            assert set(mask(p[i] for i in points(t)) for t in x) == set(x)
            yield p
            return
        for i in range(D):
            if i not in p and degree[i] == degree[k]:
                if all(mask((p[a],p[b],i)) in x for a,b in closing[k]):
                    yield from autos(p+(i,))
    group = [g + h for g in autos(()) for h in permutations(range(D,11))]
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


def verify(d,temp):
    global D
    D=d
    bases = sorted({x for k in range(3,1+(D-1)//2) for x in rooted_bases(k)})
    rows=[(i,*x,*map(mask,mat))for i,x in enumerate(bases)for mat in matchings(x)]
    data=''.join(' '.join(map(str,row))+'\n' for row in rows).encode('ascii')
    digest=hashlib.sha256(data).hexdigest()
    assert (len(bases),len(rows),digest)=={
       8:(1,4,'af934033e3e2c98f96d1ce6685ba7248713896ae8508038c8e78d1944242197e'),
       9:(65,5614,'2f69b723a3d34f6d799c0f3328bb967392ec966690bf8e6de82c4ee941e74d9e')}[D]
    print('partners',D,'bases',len(bases),'matched frames',len(rows),flush=True)
    with subprocess.Popen([str(temp/'extend')],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as p:
        # The executable takes one line per labelled frame.
        ans=p.communicate(data)[0].splitlines()
    assert p.returncode==0 and len(ans)==len(rows)
    nodes=0
    for i,ln in enumerate(ans):
        idx,b,n,ct,status=map(int,ln.split())
        assert idx==i and b==rows[i][0] and n<=120 and ct>0 and status==0
        nodes+=ct
    print('PASS:',D,'partners;',nodes,'nodes; no extension',flush=True)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    with tempfile.TemporaryDirectory() as td:
        t=Path(td)
        subprocess.run(['c++','-O3','-std=c++17',str(Path(__file__).resolve().with_name('extend.cpp')),'-o',str(t/'extend')],check=True)
        for d in (8,9):
            verify(d,t)
