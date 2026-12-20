# Three further Conway 1605 endpoint subcases

Research progress, 2026-12-20. Zhang, Yongxian. The n=1605 endpoint remains open.

Definitions and flag calculations: [g=53](2026-12-20-endpoint-g53/README.md), [g=56](2026-12-20-endpoint-g56/README.md), and the [extra-eight flag note](2026-12-20-endpoint-extra8/README.md). No graph automorphism is assumed. The calculations below use c0=57/130, c1=1826/4095, surplus B=300/13, and the untouched covered-center reserve (2/13)Hcov. A low root has v=0,u=2. Write m(e),v(e) for unsigned squares of each corresponding kind using e as a side.
## g=55, V=1: exact hand obstruction
Here U=22, delta=21. Precisely 4 of the U have one switching corner and all other 18 have zero. Let pq be any edge of the sole V square, and r its triangle cap. At p and q the V switches to its uniquely determined U sides pr and qr. The two switched U from adjacent V corners share just r, not an edge. Because r is not a core point of V, both are unmatched at r. If m(pr)=m(qr)=1, the first U, having no other partner at r using side pr, must locally pair on its other side, substituting q for p (their mate relation in N(r)); the partner then uses qr. The only U on qr does not share any second common site. Contradiction. At r both line-side count parities agree, by the unmatched pairs argument (no V at r). Thus m(pr)+m(qr)>=4. The four lines represented by the V sides are distinct and together use >=16 U-side incidences. None of these lines is one of the low-root lines in the low-count proof: a low's odd line has no V side; its heavy line (edges xp with m=2 and xp' with m=0) cannot have a V on its remaining side pp', because switching at p' would give an U on xp'. The odd lines have >=5 uses each and the heavy sides of different low roots use 2 more each and are not on these odd lines. Consequently 7ell<=4U-16=72 and ell<=10.
Furthermore each of those four sides pq must have at least one endpoint carrying unmatched U. If neither had an unmatched U, both p and q would be on just their one U (their single switched U) and we would have m(pr)=m(qr)=1, already eliminated. These endpoints cover the four edges of a 4-cycle, so >=2 core endpoints have unmatched U. The number u_x-v_x of such corners at a point is even; hence >=4 unmatched incidences are consumed by the four cores of V. Outside those 4 sites, positive support costs 2 for a low and >=4 otherwise. Therefore y (all roots on U) is at most 4+21+floor(10/2)-1=29. Hence Hcov>=99-y-floor(9g/10)>=21. Total mandatory charge is >=40*(57/130)+4*(1826/4095)+48/91+42/13=13502/585, strictly exceeding B=13500/585 by 2/585. No partner or adjacency reserve is used here.
## g=54, V=0: a finite, very small square-closure exclusion
Here U=12, delta=12. If there are no low roots, each used point costs at least four incidences, so y<=12 and Hcov>=ceil(2/3*(2079-9*54-14*99-7*12))=82. Thus 24*(57/130)+164/13=1504/65 > 300/13=1500/65. Otherwise pick a low root. The previous support bound ell<=floor(U/2)<=6 gives y<=12+floor(6/2)=15 (also follows from the earlier 7ell<=4U). Relabel the low as 0, its two U as the cycles (0,1,4,2), (0,1,5,3) and its unique odd triangle as 0,2,3. Points 4,5 are nonadjacent: were they adjacent, their flip at the fixed parent 1 would provide a prism on both marked faces. Each of 2,3 has only one U using the side to 0. All U are unmatched. Hence the two paired squares at 2 and 3 must be, respectively, (2,3,6,4) and (3,2,7,5). These are distinct, since otherwise 4 and 5 would be neighbors. The odd-line parity forces at least three U using 23; take a third one (2,3,9,8). All 2-end neighbors 4,7,8 on these three squares are distinct (otherwise a shared nonadjacent diagonal determines the same square), and likewise 3-end neighbors 6,5,9. The groups are disjoint since a common neighbor of 2 and 3 is necessarily 0. None is 1 (opposite 2,3 in the initial faces). Thus sites 0,...,9 differ. Finally the mate of 1 at 0 is a vertex 10 in the U support. Indeed the two U on 01 cannot pair to each other at 1 since their neighbors 4 and 5 there are not mates. There is no third U on 01, so both must pair at 1 using their other sides, switching 0 to 10. Thus 10 is the unique triangle cap of the adjacent pair 1,0. In particular 10~0,10~1, it is distinct from 2,3 because they are paired at 0 and distinct from 4,5,6,7,8,9 since all six meet 2 or 3, whose edges to 0 already have their sole common neighbors 3,2. These extra U give uncovered diagonals 4-10 and 5-10, neither an edge.
The tree low_close.cpp starts with those 11 sites, five forced squares, edges 0-10 and 1-10 and the above nonedges. It need not impose all other positive requirements. For every marked U face and a corner x with its two neighbors p,v, demand at least one paired U. A pair sharing side xp must use the triangle cap w on xv and the unique second common neighbor z of p,w beyond x; the new square is (x,p,z,w). Or interchange p,v. Enumerate all possible w,z on known labels or *one* fresh label per successive choice, if fitting the 15-site cap; if a common-neighbor quota is already exhausted the witness is forced. If a face is already present do not count it twice. Reject loops, incompatible edges/nonedges, any adjacent pair with >1 common neighbor, another pair with >2, a marked face admitting either prism direction via visible caps, a third U at 0, or more than twelve U. An edge can be marked impossible if adding that one edge alone violates a codegree upper bound. At every node choose a demand with the smallest number of legal continuations; choosing one necessary demand does not lose solutions. The true global family would supply at least one extension until all local demands close. Existing witnessed partner pairs are left alone. The search even accepts a closed proper subfamily of fewer than 12, and does NOT require completion to 99, so a survivor would not prove existence. For N=12,13,14,15 the complete node/leaf counts at FMAX=12 are 5/0,13/0,31/0,85/0. Thus already the relaxation is impossible.
Replay: c++ -std=c++17 -O2 low_close.cpp -o low_close && ./low_close 15 12. SHA256 452d21371936297ff18841d5bb89212d374be2f819a2262ffc9c427522d69f82. Separately written low_support_smt.py plus low_patch.py encode a 15-vertex adjacency and uncovered-opposite-pair matrix directly (not a DFS): graph codegree upper bounds, every marked diagonal nonadjacent with two witnesses and equal opposite-pair marking, 24 marked nonedges total, even U-degree per root, local same-side pairing, the independent low anchor, and anti-prism for the five anchor faces. Isolated fillers permit a smaller support. Free sites arranged by degree and lexicographic transposition symmetry breaking (sorting by U-degree then adjacency degree first; unnecessary to the C++ proof). Linux libz3.so.4 result: N 15 faces 12 low 1, Z3 unsat (1,161,454 bytes SMT-LIB). The standalone checker below includes a positive relaxation control and a negative exposed-prism control. A no-low Z3 run on the unanchored 12-site instance hit its timeout and is not used; the hand bound already excludes it. No claim on the larger 26-point/21-face tree until it finishes.
## g=54, V=1: only 90 closure nodes
Now U=13, delta=12. The four-line reserve and unmatched-core bound in the first section apply identically: 7ell <= 52-16=36 gives ell<=5, and the four V cores take at least four unmatched incidences. Thus y<=4+12+floor(5/2)-1=17. The twelve distinct required sites are the punctured grid (four core sites c=2i+j, tips Ri=4+i and Cj=6+j) and the four second common neighbors Zij=8+c of Ri,Cj beyond c. Initialize four marked uncovered faces (c,Ri,Zij,Cj). On the eight K sites set the induced punctured-grid adjacency exactly; each Zij sees precisely its two indicated tips among K, and among the four Z at most one edge is permitted. These requirements are the earlier no-Fano-assumption finite-graph square-mark theorem. In the previous closure test exempt corner c ONLY on its indicated face, the four and only four active incidences of global V=1. Every other marked face corner must still find a same-cell partner. Accepting a closed subfamily remains a relaxation. At N=17 and at most 13 marked faces, one_double_close.cpp visits exactly 90 nodes, 0 survivors. A separately encoded labeled 17-point adjacency relaxation one_double_smt.py with 26 marked diagonals, odd incidence on four cores and even on the rest, K/Z and the same four active exemptions, returned Z3 UNSAT (1,914,274 bytes SMT-LIB). SHA256 c8667b4e6b1749c9ed9938a53169c44dae73df5347daf604e959bd8b15143f74 and 5ca64c4a105addd80142235e9550ebf2f9919d989ef6f25d30fc005b182c9037 respectively. So g=54 presently has V=2,...,7 only, subject to existing flag and low support lemmas.

## Standalone certificate replay

Save as `replay_small_supports.py` and run with Python 3. The script uses only the standard library. Expected node/survivor pairs: (85,0) and (90,0), after a positive relaxation control and an exposed-prism negative control.

```python
"""Finite support closure for two endpoint slices of the Conway 99-graph problem.
Pure Python >=3.10.  This is a necessary-condition search, not a graph generator.
The vertices adjoined by the search must lie on actual uncovered squares.
"""
from dataclasses import dataclass
from itertools import combinations

def edge(a, b):
    assert a != b
    return (min(a,b), max(a,b))

def cycle(a,b,c,d):
    v = (a,b,c,d)
    return min(tuple(v[(j+t*i)%4] for i in range(4)) for j in range(4) for t in (1,-1))

@dataclass(frozen=True)
class State:
    n: int
    edges: frozenset
    nonedges: frozenset
    faces: frozenset

def extend_facts(state, edges=(), nonedges=(), faces=(), n=None):
    positive, negative = set(state.edges), set(state.nonedges)
    choices = set(state.faces)
    for f in faces:
        if len(set(f)) != 4:
            return None
        choices.add(cycle(*f))
        positive.update(edge(f[i],f[(i+1)%4]) for i in range(4))
        negative.update((edge(f[0],f[2]), edge(f[1],f[3])))
    positive.update(edge(i,j) for i,j in edges)
    negative.update(edge(i,j) for i,j in nonedges)
    if positive & negative: return None
    return State(state.n if n is None else n, frozenset(positive),
                 frozenset(negative), frozenset(choices))

def neighbors(state):
    result = [set() for i in range(state.n)]
    for a,b in state.edges:
        result[a].add(b); result[b].add(a)
    return result

def codegrees_legal(n, ne):
    return all(len(ne[i] & ne[j]) <= 2-int(j in ne[i]) for i,j in combinations(range(n),2))

def refine(st, setup):
    if st is None or len(st.faces)>setup['faces']: return None
    ne = neighbors(st)
    if not codegrees_legal(st.n,ne): return None
    negatives=set(st.nonedges)
    for f in st.faces:
        for i in range(2):
            cap0=ne[f[i]] & ne[f[i+1]]
            cap1=ne[f[i+2]] & ne[f[(i+3)%4]]
            if cap0 and cap1:
                a,b=next(iter(cap0)),next(iter(cap1))
                if a==b or b in ne[a]:return None
                negatives.add(edge(a,b))
    if setup['low'] and sum(0 in f for f in st.faces)!=2:return None
    if setup['double'] and sum(edge(i,j) in st.edges for i,j in combinations(range(8,12),2))>1:
        return None
    # Monotone propagation: forbidden if the single edge already exceeds a codegree cap.
    for a,b in combinations(range(st.n),2):
        if b in ne[a] or (a,b) in negatives: continue
        ne[a].add(b);ne[b].add(a)
        if not codegrees_legal(st.n,ne):negatives.add((a,b))
        ne[a].remove(b);ne[b].remove(a)
    return State(st.n,st.edges,frozenset(negatives),st.faces)

def candidates(st,ne,a,b,exclude,limit):
    fixed=(ne[a] & ne[b]) - ({exclude} if exclude is not None else set())
    if fixed:return list(sorted(fixed))
    vals=[]
    for x in range(min(st.n+1,limit)):
        if x in (a,b,exclude):continue
        if edge(a,x) in st.nonedges or edge(b,x) in st.nonedges:continue
        vals.append(x)
    return vals

def partner_present(st,ne,x,p,v):
    cap=ne[x] & ne[v]
    if not cap:return False
    w=next(iter(cap))
    for f in st.faces:
        if x not in f:continue
        i=f.index(x)
        if {f[(i+1)%4],f[(i+3)%4]}=={p,w}:return True
    return False

def partner_extensions(st,x,p,v,setup):
    out=[];ne=neighbors(st)
    for w in candidates(st,ne,x,v,None,setup['N']):
        if w==p:continue
        h=extend_facts(st,edges=((x,w),(v,w)),n=max(st.n,w+1))
        if h is None:continue
        nh=neighbors(h)
        if not codegrees_legal(h.n,nh):continue
        for z in candidates(h,nh,p,w,x,setup['N']):
            k=extend_facts(h,faces=((x,p,z,w),),n=max(h.n,z+1))
            k=refine(k,setup)
            if k is not None:out.append(k)
    return out

def tree(start,setup):
    nodes=survivors=0
    def visit(st):
        nonlocal nodes,survivors
        nodes+=1; ne=neighbors(st); cheapest=None
        for f in sorted(st.faces):
            for i,x in enumerate(f):
                if (f,x) in setup['active']:continue
                p,v=f[(i+1)%4],f[(i+3)%4]
                if partner_present(st,ne,x,p,v) or partner_present(st,ne,x,v,p):continue
                branches=partner_extensions(st,x,p,v,setup)+partner_extensions(st,x,v,p,setup)
                if not branches:return
                if cheapest is None or len(branches)<len(cheapest):cheapest=branches
        if cheapest is None:survivors+=1;return
        for new in cheapest:visit(new)
    check=refine(start,setup);assert check is not None
    visit(check)
    return nodes,survivors

def seed_low():
    empty=State(11,frozenset(),frozenset(),frozenset())
    return extend_facts(empty,edges=((0,10),(1,10)),
        nonedges=((4,5),(4,10),(5,10)),
        faces=((0,1,4,2),(0,1,5,3),(2,3,6,4),(3,2,7,5),(2,3,9,8)))

def seed_double():
    K=set()
    for c in range(4):
        for j in (c^1,c^2,4+c//2,6+c%2):K.add(edge(c,j))
    K.update(((4,5),(6,7)))
    no=set(combinations(range(8),2))-K
    ff=[];active=set()
    for c in range(4):
        r,j,z=4+c//2,6+c%2,8+c
        ff.append((c,r,z,j));active.add((cycle(*ff[-1]),c))
        no.update(edge(i,z) for i in range(8) if i not in (r,j))
    return extend_facts(State(12,frozenset(),frozenset(),frozenset()),edges=K,nonedges=no,faces=ff),active

def control():
    # A real counterexample to the *relaxed* inference "local pairing by itself forbids a low".
    # No SRG can contain this graph: 39 edges on 16 vertices violate the standard spectral bound.
    data='0,1,4,2 0,1,5,3 1,4,6,10 1,5,7,12 1,5,11,10 1,12,9,15 2,3,5,7 2,3,6,4 2,3,9,8 2,4,12,7 2,7,11,13 3,5,11,6 3,5,15,9 4,6,9,12 4,6,11,13 6,9,14,11 7,8,9,12 7,11,14,12'
    es='0-1 0-2 0-3 2-3 1-4 2-4 1-5 3-5 3-6 4-6 2-7 5-7 2-8 7-8 3-9 6-9 8-9 0-10 1-10 6-10 5-11 6-11 7-11 10-11 1-12 4-12 7-12 9-12 2-13 4-13 11-13 9-14 11-14 12-14 13-14 1-15 5-15 8-15 9-15'
    ff=[tuple(map(int,q.split(',')))for q in data.split()]
    edges=[tuple(map(int,q.split('-')))for q in es.split()]
    st=extend_facts(State(16,frozenset(),frozenset(),frozenset()),edges=edges,faces=ff)
    out=tree(st,dict(N=16,faces=18,low=True,double=False,active=set()))
    assert out==(1,1)
    assert len(st.edges)==39 and 27*st.n+st.n**2-18*len(st.edges)<0
    print('Positive relaxation control: 16 sites, 18 faces, 39 edges, one closed leaf.')
    # Independently verify that a square of a fully displayed triangular prism is rejected.
    g=extend_facts(State(6,frozenset(),frozenset(),frozenset()),edges=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)],faces=[(0,1,4,3)])
    assert refine(g,dict(faces=2,low=False,double=False)) is None
    print('Negative control: an exposed prism on a proposed uncovered face is rejected.')
if __name__=='__main__':
    control()
    one,active=seed_double()
    for st,params,expected in [
        (seed_low(),dict(N=15,faces=12,low=True,double=False,active=set()),(85,0)),
        (one,dict(N=17,faces=13,low=False,double=True,active=active),(90,0))]:
        actual=tree(st,params)
        print('site cap',params['N'],'face cap',params['faces'],'nodes, survivors',actual)
        assert actual==expected


```
