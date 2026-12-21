"""17 x n. Local polytope cuts at explicitly verified simple vertices."""
from pathlib import Path
import sys
from data17 import BASE, GROUPS, PROBES, MIXTURES, WINNERS, RESERVED, CUTS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sixteen"))
from verify16 import Case, candidates, check, check_curves, dot, lower, row, verify_list
from fractions import Fraction
from math import gcd,lcm

def inverse(A):
    k=len(A)
    E=[[Fraction(x) for x in a]+[Fraction(i==j) for j in range(k)] for i,a in enumerate(A)]
    for i in range(k):
        p=next(j for j in range(i,k) if E[j][i])
        E[i],E[p]=E[p],E[i]
        E[i]=[x/E[i][i] for x in E[i]]
        for j in range(k):
            if j!=i and E[j][i]:
                E[j]=[y-E[j][i]*x for x,y in zip(E[i],E[j])]
    scale=lcm(*(x.denominator for e in E for x in e[k:]))
    return scale,[[int(x*scale) for x in e[k:]] for e in E]

def pivot(r,H,h,D):
    # Coordinates 1,...,D-1 and x_D fixed. Active probes have
    # one square invertible submatrix on the positive coordinates.
    check(r[-1][0]==D and all(x>0 for i,x in r))
    support=[i for i,x in r[:-1]]
    wide=[(f,dot(f,r)) for f in H]
    active=[f for f,v in wide if v==0]
    loose=[(f,v) for f,v in wide if v>0]
    k=len(support)
    check(len(active)==k and len(active)+len(loose)==len(H),r,k,len(active))
    scale,inv=inverse([[f[i] for i in support] for f in active])
    # Directions loosen one tight inequality by 'scale'.
    u=dot(h,r)
    check(u!=0)
    sign=1 if u<0 else -1
    ids=[i for i in range(1,D) if i not in support]
    drs=[[inv[i][j] for i in range(k)] for j in range(k)]
    weights=[sum(v*h[i] for v,i in zip(d,support)) for d in drs]
    for idx in range(-k,len(ids)):
        if idx<0:
            a=0
            d=drs[idx+k]
            val=sign*weights[idx+k]
        else:
            a=ids[idx]
            vals=[f[a] for f in active]
            val=sign*(h[a]*scale-sum(x*w for x,w in zip(vals,weights)))
            if val<=0:continue
            d=[-sum(v*x for v,x in zip(row,vals)) for row in inv]
        if val<=0:continue
        amt=abs(u)
        out=[(i,x*val+y*amt) for (i,x),y in zip(r,d+[0])]
        if min(x for i,x in out)<0:continue
        if a:out.append((a,amt*scale))
        if not all(dot(f,out)>=0 for f,v in loose):continue
        g=gcd(*(x for i,x in out))
        yield tuple(sorted((i,x//g) for i,x in out if x))

def local_candidates(case,groups,reserved,cuts):
    marked=dict.fromkeys(reserved)
    check(len(marked)==len(reserved))
    count=0
    for r in candidates(case,groups,marked):
        yield r
        count+=1
    check(None not in marked.values())
    V=set(marked.values())
    check(len(V)==len(reserved))
    H=[row(q,case.d) for q in case.base]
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


def run(case,groups,reserved,cuts):
    dims=case.totals()
    print("Rank intervals checked",sum(check_curves(case,N) for N in dims),flush=True)
    targets=[(N,lower(case,N).numerator,lower(case,N).denominator) for N in dims]
    verify_list(case,local_candidates(case,groups,reserved,cuts),targets,check_tail=False)
    print("PASS. Range of n:",case.first,case.tail-1)


if __name__ == "__main__":
    terms=[tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(17,23,96,WINNERS,BASE,(),None,terms),GROUPS,RESERVED,CUTS)
