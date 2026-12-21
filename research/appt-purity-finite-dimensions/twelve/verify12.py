"""12 x n proof, using disjoint groups of nonadjacent vertex sets."""
from pathlib import Path
import sys
from data12 import BASE, GROUPS, PROBES, MIXTURES, WINNERS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ten"))
from check import Case, check, check_curves, dot, join, lower, rays, row, verify_list


def grouped(V,case,groups):
    """Cover a further intersection by deleting vertices in separate groups."""
    owner = {}
    for j,(q,G) in enumerate(groups):
        for v in G:
            check(v not in owner)
            owner[v] = j
    masks = {r:A for r,A in V if r in owner}
    check(len(masks)==len(owner))
    limit = len(case.base)+2
    for u,A in masks.items():
        for v,B in masks.items():
            if owner[u]!=owner[v]:
                check((A|B).bit_count()>limit,u,v)
    extra = []
    for q,G in groups:
        h = row(q,case.d)
        pos = [(w,B,t) for w,B in V if (t:=dot(h,w))>0]
        old = len(extra)
        for v in G:
            A = masks[v]
            s = -dot(h,v)
            check(s>0,v)
            for w,B,t in pos:
                if (A|B).bit_count()<=limit:
                    extra.append(join(v,w,t,s))
        print("Test",q,"removed",len(G),"added",len(extra)-old,flush=True)
    return [r for r,A in V if r not in masks]+extra


def run(case,groups):
    dims = case.totals()
    print("Rank intervals checked",sum(check_curves(case,N) for N in dims),flush=True)
    targets = [(N,lower(case,N).numerator,lower(case,N).denominator) for N in dims]
    V = grouped(rays(case),case,groups)
    verify_list(case,V,targets)
    print("PASS. First n handled here:",case.first)


if __name__ == "__main__":
    terms = [tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(12,32,90,WINNERS,BASE,(),None,terms),GROUPS)
