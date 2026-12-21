"""16 x n. Indexed adjacency, ordered group cuts and a streaming last stage."""
from pathlib import Path
import sys
from data16 import BASE, GROUPS, PROBES, MIXTURES, WINNERS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ten"))
from check import Case, check, check_curves, dot, join, lower, row, verify_list
from verify import bits


def crossings(V,h,j,d):
    L = d+j
    pos,neg,flat = [],[],[]
    for r,W in V:
        s = dot(h,r)
        if s>0:
            pos.append((r,W,s))
        elif s<0:
            neg.append((r,W,-s))
        else:
            flat.append((r,W,0))
    for r,W,_ in flat:
        yield r,W
    for r,W,_ in pos:
        yield r,W|(1<<L)
    if len(pos)>len(neg):
        pos,neg = neg,pos
    irregular_a = [v for v in pos if v[1].bit_count()!=j+1]
    irregular_b = [v for v in neg if v[1].bit_count()!=j+1]
    for start in range(0,len(pos),50000):
        index = {}
        for v in pos[start:start+50000]:
            A = v[1]
            if A.bit_count()==j+1:
                for i in bits(A):
                    index.setdefault(A^(1<<i),[]).append(v)
        for b,B,t in neg:
            if B.bit_count()!=j+1:
                continue
            for i in bits(B):
                for a,A,s in index.get(B^(1<<i),()):
                    yield join(a,b,t,s),A|B
    for a,A,s in irregular_a:
        for b,B,t in neg:
            if (A|B).bit_count()>j+2:
                continue
            if B.bit_count()!=j+1 and sum((W|A|B)==(A|B) for r,W in V)!=2:
                continue
            yield join(a,b,t,s),A|B
    for b,B,t in irregular_b:
        for a,A,s in pos:
            if A.bit_count()==j+1 and (A|B).bit_count()<=j+2:
                yield join(a,b,t,s),A|B


def candidates(case,groups,marked=None):
    d = case.d
    limit = len(case.base)+1
    base = [row(q,d) for q in case.base]
    V = [(((i,1),),1<<(i-1)) for i in range(1,d+1)]
    for j,h in enumerate(base[:-1]):
        V = list(crossings(V,h,j,d))
        check(len({W for r,W in V})==len(V))
        check(all(W.bit_count()<=j+2 for r,W in V))
        print("Probe",j+1,case.base[j],"rays",len(V),flush=True)

    def last():
        return crossings(V,base[-1],len(base)-1,d)

    # Identify the selected vertices, then regenerate the same order.
    tests = [row(q,d) for q,G in groups]
    owner = {}
    for i,(q,G) in enumerate(groups):
        for k in G:
            check(type(k) is int and k>=0 and k not in owner)
            owner[k] = i
    chosen = {}
    count = 0
    for k,(r,A) in enumerate(last()):
        count += 1
        if k in owner:
            j = owner[k]
            check(all(dot(tests[i],r)>0 for i in range(j)))
            s = -dot(tests[j],r)
            check(s>0)
            chosen[k] = (r,A,s,j)
    check(len(chosen)==len(owner))
    print("Probe",len(base),case.base[-1],"rays",count,flush=True)
    # The final group index is shared by all the rows. The sign used
    # at a hit is always that of the row assigned to the deleted vertex.
    index = {}
    other = []
    for rec in chosen.values():
        A = rec[1]
        if A.bit_count()==limit:
            for i in bits(A):
                index.setdefault(A^(1<<i),[]).append(rec)
        else:
            other.append(rec)
    added = [0]*len(groups)
    seen = 0
    for k,(w,B) in enumerate(last()):
        seen += 1
        check(B.bit_count()<=limit)
        v = [dot(h,w) for h in base]
        check(min(v)>=0 and all(x>0 for i,x in w))
        mask = sum(1<<(i-1) for i,x in w)
        mask |= sum(1<<(d+i) for i,x in enumerate(v) if x)
        check(mask==B)
        if k in chosen:
            check(chosen[k][:2]==(w,B))
        elif marked is not None and k in marked:
            check(all(dot(h,w)>0 for h in tests))
            marked[k]=w
        else:
            yield w
        if B.bit_count()==limit:
            for i in bits(B):
                for r,A,s,j in index.get(B^(1<<i),()):
                    t = dot(tests[j],w)
                    if t>0:
                        check((A|B).bit_count()==limit+1)
                        added[j] += 1
                        yield join(r,w,t,s)
            exceptions = other
        else:
            exceptions = chosen.values()
        for r,A,s,j in exceptions:
            if (A|B).bit_count()<=limit+1:
                t = dot(tests[j],w)
                if t>0:
                    added[j] += 1
                    yield join(r,w,t,s)
    check(seen==count)
    for j,(q,G) in enumerate(groups):
        print("Test",q,"removed",len(G),"added",added[j])
    if marked is None:
        print("List size",count-len(chosen)+sum(added),flush=True)


def run(case,groups):
    dims = case.totals()
    print("Rank intervals checked",sum(check_curves(case,N) for N in dims),flush=True)
    targets = [(N,lower(case,N).numerator,lower(case,N).denominator) for N in dims]
    verify_list(case,candidates(case,groups),targets,check_tail=False)
    print("PASS. Range of n:",case.first,case.tail-1)


if __name__ == "__main__":
    terms = [tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(16,24,87,WINNERS,BASE,(),None,terms),GROUPS)
