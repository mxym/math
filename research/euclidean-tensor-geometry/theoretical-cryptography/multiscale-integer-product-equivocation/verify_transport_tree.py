"""Exact finite checks of transportation-tree scale accounting."""
from collections import defaultdict
from itertools import product
from math import prod

def tables(J):
    k = len(J)
    def row(r, left, h):
        if h == k:
            if r == 0:
                yield ()
            return
        for a in range(min(r, left[h]) + 1):
            for rest in row(r-a, left, h+1):
                yield (a,) + rest
    def complete(i, left):
        if i == k-1:
            if sum(left) == J[i]:
                yield left
            return
        for R in row(J[i], left, 0):
            for tail in complete(i+1, tuple(a-b for a, b in zip(left,R))):
                yield R + tail
    return complete(0, J)

def incidence_rank(edges, k):
    pivots = {}
    for i, j in edges:
        v = (1 << i) ^ (1 << (k+j))
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        if v:
            pivots[v.bit_length()] = v
    return len(pivots)

def endpoints(e, k):
    return divmod(e,k)

def forest(u, k):
    parents = list(range(2*k))
    def root(i):
        while i != parents[i]:
            i = parents[i]
        return i
    keep = set()
    for e in sorted(range(k*k), key=lambda e: (-u[e], e != k*k-1, e)):
        i,j = endpoints(e,k)
        R,S = root(i),root(k+j)
        if R != S:
            parents[R] = S
            keep.add(e)
    return keep

def verify_tables():
    panels = ((0,0,5),(0,1,8),(1,2,4),(1,2,12),(2,3,6),
              (1,2,64),(1,4,25),(3,3,8),(3,4,5),(4,4,4),(4,5,40),
              (0,1,2,12),(1,2,3,20))
    bc=pc=lc=gc=0
    for J in panels:
        k,cap = len(J),J[-2]
        T = tuple((min(x,cap)+1).bit_length()-1 for x in J)
        controls = defaultdict(set)
        for B in tables(J):
            bc += 1
            u = tuple((min(x,cap)+1).bit_length()-1 for x in B)
            keep = forest(u,k)
            if B[-1] > cap:
                assert k*k-1 in keep
            off = tuple(B[e] for e in range(k*k) if e not in keep)
            assert off not in controls[u]
            controls[u].add(off)
            acc = 0
            for s in range(1,T[-1]+1):
                es = {e for e in range(k*k) if u[e]>=s}
                rank = incidence_rank((endpoints(e,k) for e in es),k)
                assert rank == len(es & keep)
                acc += len(es)-rank
                lc += 1
                if all(t < s or t >= s + k.bit_length() + 1 for t in T):
                    active = {i for i,t in enumerate(T) if t>=s}
                    pairs = [endpoints(e,k) for e in es]
                    assert {i for i,j in pairs} == active == {j for i,j in pairs}
                    r = len(active)
                    assert r == 0 or len(es) <= r*(rank-r+1)
                    gc += 1
            assert acc == sum(u[e] for e in range(k*k) if e not in keep)
        for u, projections in controls.items():
            pc += 1
            keep = forest(u,k)
            max_choices = prod(1<<u[e] for e in range(k*k) if e not in keep)
            assert len(projections) <= max_choices
    assert (bc,pc,lc,gc) == EXPECTED_TABLE, (bc,pc,lc,gc)
    print("exact-margin boxes / matrices / patterns / graph layers / interior layers:",
          len(panels), bc, pc, lc, gc)

def verify_graphs():
    graphs = sharp = 0
    for r in range(1,5):
        pairs = list(product(range(r), repeat=2))
        for mask in range(1<<(r*r)):
            E = [p for e,p in enumerate(pairs) if (mask>>e)&1]
            if len({i for i,j in E}) < r or len({j for i,j in E}) < r:
                continue
            rank = incidence_rank(E,r)
            c = 2*r-rank
            assert len(E) <= (r-c+1)**2+c-1 <= r*(r-c+1)
            graphs += 1
            sharp += len(E) == r*(r-c+1)
    assert (graphs,sharp) == EXPECTED_GRAPHS, (graphs,sharp)
    print("balanced active graphs / saturating:", graphs, sharp)

def verify_extreme_capping():
    import random
    rng=random.Random(18041)
    total=active_checked=0
    for J in ((0,2**10,2**512),(2**9,2**29,2**240),
              (2**51,2**53,2**82),(1,2**11,2**97,2**501)):
        k,cap=len(J),J[-2]
        T=[(min(x,cap)+1).bit_length()-1 for x in J]
        for _ in range(25):
            B=[[J[i] if i==j else 0 for j in range(k)] for i in range(k)]
            for i,j in product(range(k),repeat=2):
                if i>=j:
                    continue
                x=min(B[i][i],B[j][j])
                if x:
                    z=1<<rng.randrange(x.bit_length())
                    B[i][i]-=z
                    B[j][j]-=z
                    B[i][j]+=z
                    B[j][i]+=z
            U=tuple((min(x,cap)+1).bit_length()-1 for row in B for x in row)
            Tedges=forest(U,k)
            assert B[-1][-1] <= cap or k*k-1 in Tedges
            for s in range(1,T[-1]+1):
                E={e for e,z in enumerate(U) if z>=s}
                pairs=[endpoints(e,k) for e in E]
                rank=incidence_rank(pairs,k)
                assert rank==len(E & Tedges)
                total+=1
                if all(t<s or t>=s+k.bit_length()+1 for t in T):
                    I={i for i,t in enumerate(T) if t>=s}
                    assert {i for i,j in pairs}==I=={j for i,j in pairs}
                    assert not I or len(E)<=len(I)*(rank-len(I)+1)
                    active_checked+=1
    assert (total,active_checked)==EXPECTED_EXTREME,(total,active_checked)
    print("extreme-ratio synthetic graph layers / interior layers:",total,active_checked)

EXPECTED_TABLE = (879,784,1706,0)
EXPECTED_EXTREME = (4725,4150)
EXPECTED_GRAPHS = (41776,36)
if __name__ == "__main__":
    verify_tables()
    verify_graphs()
    verify_extreme_capping()
