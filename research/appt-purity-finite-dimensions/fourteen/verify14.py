"""14 x n. Verify a finite range. The tail uses the exact-onset theorem."""
from pathlib import Path
import sys
from data14 import BASE, GROUPS, PROBES, MIXTURES, WINNERS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ten"))
from check import Case, check, check_curves, dot, join, lower, rays, row, verify_list
from verify import bits


def grouped(V,case,groups):
    limit = len(case.base)+1
    owner = {}
    for j,(q,G) in enumerate(groups):
        for k in G:
            check(type(k) is int and 0<=k<len(V) and k not in owner)
            owner[k] = j
    check(all(A.bit_count()<=limit for r,A in V))
    earlier = []
    extra = []
    for q,G in groups:
        h = row(q,case.d)
        index = {}
        irregular = []
        removed = []
        for k in G:
            v,A = V[k]
            s = -dot(h,v)
            check(s>0,v)
            check(all((A|B).bit_count()>limit+1 for B in earlier))
            removed.append((v,A,s))
            if A.bit_count()<limit:
                irregular.append((v,A,s))
            else:
                for i in bits(A):
                    index.setdefault(A^(1<<i),[]).append((v,A,s))
        earlier.extend(A for v,A,s in removed)
        old = len(extra)
        for w,B in V:
            t = dot(h,w)
            if t<=0:
                continue
            if B.bit_count()==limit:
                # Two distinct full supports pass the union test iff they
                # have one common deletion of size limit-1.
                for i in bits(B):
                    for v,A,s in index.get(B^(1<<i),()):
                        check((A|B).bit_count()==limit+1)
                        extra.append(join(v,w,t,s))
                others = irregular
            else:
                others = removed
            for v,A,s in others:
                if (A|B).bit_count()<=limit+1:
                    extra.append(join(v,w,t,s))
        print("Test",q,"removed",len(G),"added",len(extra)-old,flush=True)
    return [r for k,(r,A) in enumerate(V) if k not in owner]+extra


def run(case,groups):
    dims = case.totals()
    print("Rank intervals checked",sum(check_curves(case,N) for N in dims),flush=True)
    targets = [(N,lower(case,N).numerator,lower(case,N).denominator) for N in dims]
    V = grouped(rays(case),case,groups)
    print("List size",len(V),flush=True)
    verify_list(case,V,targets,check_tail=False)
    print("PASS. Range of n:",case.first,case.tail-1)


if __name__ == "__main__":
    terms = [tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(14,28,69,WINNERS,BASE,(),None,terms),GROUPS)
