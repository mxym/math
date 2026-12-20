# Portable exact certificates: two abstractly nonisomorphic SRG(243,22,1,2)

Research progress, 2026-12-20. Zhang, Yongxian. This is a 243-vertex certificate, not a result on the existence of SRG(99,14,1,2). No historical priority claim is made.

Below is a standalone certificate and verifier using only Python 3 standard library. Contains BOTH complete graph6 adjacencies, zlib-compressed and base64 only to shorten the text. The raw graph6 data, excluding newline, are 4,905 bytes each. SHA-256 original 115ca32a078e61b2e4fcd761d02aa92833f480108a8c02c3bf65959b4cbfe60f ; alternate 91a1c0a6bcf1259289416da93c9eced811f6b236502c8051e5c1c5812b2d3a8b.

Validation does not use Gram decompositions, the search procedures, spectrum, or a general graph-isomorphism solver. Independently counts actual degrees and common neighbors of every vertex pair directly from graph6 data. For each vertex x, its neighbors induce 11 disjoint edges (the x-lines). A rooted induced 3×3 rook grid necessarily uses exactly two such lines; fixing the lines forces its four other corners, each the unique common neighbor of the corresponding first-wing pair apart from x. Conversely the explicit 36 adjacency/nonadjacency comparisons against the standard rook relation certify a complete induced grid. Thus every rooted grid counted once with no overcount; dividing the total by nine gives the number of unmarked induced grids, both exact isomorphism invariants.

Computed output independently from decoded graph6: original per-point counts 55 at all 243 vertices, 1,485 grids total; alternate 55 at 3 vertices, 19 at 60 vertices, 13 at 180 vertices, 405 grids total. Therefore no abstract graph isomorphism exists, even if exterior points are not fixed. Both have degree 22 everywhere, with exactly one common neighbor for each adjacent pair and exactly two for each nonadjacent pair. Raw first failed local grid in graph6 number two: root 3 with 3×3 row-major vertex table (3,97,98,69,71,146,70,44,78), first mismatch at slots (4,5), corresponding to 71 and 146. This alone contradicts the all-pairs property of the first graph at each root. This is a proven finite distinction for these two artifacts; not a claim about novelty, exhaustiveness of all graphs of this parameter set, or Conway(99). See the [construction from a common exterior](2026-12-20-unmarked-243-exact-double-extension.md) for the attachment argument and clique enumeration.

```python
DATA = {"original":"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","alternate":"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"}
from collections import Counter
from itertools import combinations
from hashlib import sha256
import base64,zlib,json
def decode(z):
    buf=zlib.decompress(base64.b64decode(z)); assert len(buf)==4905
    assert buf[:4]==bytes([126,63,66,114]);n=243
    bits=''.join(f'{c-63:06b}'for c in buf[4:]);assert not int(bits[n*(n-1)//2:] or '0',2)
    adj=[set()for _ in range(n)];ix=0
    for j in range(n):
        for i in range(j):
            if bits[ix]=='1':adj[i].add(j);adj[j].add(i)
            ix+=1
    assert all(len(row)==22 for row in adj)
    for u,v in combinations(range(n),2):assert len(adj[u]&adj[v])==2-(v in adj[u])
    return buf,adj
def grids(adj):
    vals=[];witness=None
    for x,nx in enumerate(adj):
        axes=[(a,b)for a,b in combinations(sorted(nx),2)if b in adj[a]]
        assert len(axes)==11 and len({v for pair in axes for v in pair})==22
        c=0
        for (a,b),(d,e) in combinations(axes,2):
            cells=(x,d,e,a,next(iter((adj[a]&adj[d])-{x})),next(iter((adj[a]&adj[e])-{x})),b,next(iter((adj[b]&adj[d])-{x})),next(iter((adj[b]&adj[e])-{x})))
            assert len(set(cells))==9
            mismatch=next(((i,j)for i,j in combinations(range(9),2)if
                (cells[j] in adj[cells[i]]) != (i//3==j//3 or i%3==j%3)),None)
            if mismatch is None:c+=1
            elif witness is None:witness=(x,cells,mismatch)
        vals.append(c)
    return vals,witness
for name,z in DATA.items():
    raw,adj=decode(z);vv,w=grids(adj)
    print(name, sha256(raw).hexdigest(), Counter(vv), 'total induced rook grids', sum(vv)//9, 'root3',vv[3], 'first non-grid',w)

```
