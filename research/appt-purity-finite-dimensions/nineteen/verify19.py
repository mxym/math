"""19 x n. A first global cut followed by local vertex cuts."""
from pathlib import Path
import sys
from data19 import BASE, GROUPS, PROBES, MIXTURES, WINNERS, RESERVED, CUTS, NEXT

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"seventeen"))
from verify17 import Case, candidates, check, check_curves, dot, lower, row, verify_list, pivot

def local_candidates(case,groups,reserved,cuts,extra):
    marked=dict.fromkeys(reserved)
    check(len(marked)==len(reserved))
    check(len(groups)==1)
    keep=set(extra)
    pending=keep.copy()
    count=0
    # The first stream includes all original vertices outside both
    # groups and all crossings incident to the negative group.
    for r in candidates(case,groups,marked):
        if r in keep:
            pending.discard(r)
            continue
        yield r
        count+=1
    check(None not in marked.values())
    V=set(marked.values())
    check(len(V)==len(reserved))
    H=[row(q,case.d) for q in case.base]
    h=row(groups[0][0],case.d)
    Z=set()
    for r in sorted(V):
        check(dot(h,r)>0)
        Z.update(pivot(r,H,h,case.d))
    for r in sorted(Z):
        if r in keep:
            pending.discard(r)
            continue
        yield r
        count+=1
    check(not pending and V.isdisjoint(keep))
    print("Positive side",len(V),"crossings",len(Z),"deferred crossings",len(keep),flush=True)
    V.update(keep)
    H.append(h)
    for q,keep in cuts:
        h=row(q,case.d)
        Z={r for r in V if dot(h,r)>0}
        for r in sorted(V):
            Z.update(pivot(r,H,h,case.d))
        H.append(h)
        new=Z if keep is None else set(keep)
        check(new<=Z)
        print("Local cut",q,"start",len(V),"after",len(Z),"deferred",len(new),flush=True)
        for r in sorted(Z-new):
            yield r
            count+=1
        V=new
    check(not V)
    print("List size",count,flush=True)


def run(case,groups,reserved,cuts,extra):
    dims=case.totals()
    print("Rank intervals checked",sum(check_curves(case,N) for N in dims),flush=True)
    targets=[(N,lower(case,N).numerator,lower(case,N).denominator) for N in dims]
    verify_list(case,local_candidates(case,groups,reserved,cuts,extra),targets,check_tail=False)
    print("PASS. Range of n:",case.first,case.tail-1)


if __name__ == "__main__":
    terms=[tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(19,21,117,WINNERS,BASE,(),None,terms),GROUPS,RESERVED,CUTS,NEXT)
