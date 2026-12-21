"""Complete finite arithmetic for the 10 x n theorem. Python >=3.10."""
from pathlib import Path
import sys
from collections import Counter
from curve import M, R, J, D, WINNERS, check, check_curves, lower
from local import local_check
from certificates10 import BASE10, EXTRA10, CUT, REMOVE

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"through-nine"))
from verify import cut, dot, row, mixture, join, polar


def rays():
    V = [(((i,1),),1 << (i-1)) for i in range(1,D+1)]
    for j,q in enumerate(BASE10):
        V = cut(V,row(q,D),j,D)
        print("Probe",j+1,q,"rays",len(V),flush=True)
        check(len({mask for r,mask in V})==len(V))
    tests = [row(q,D) for q in BASE10]
    for r,mask in V:
        values = [dot(h,r) for h in tests]
        check(min(values)>=0 and all(x>0 for i,x in r),r)
        supp = sum(1 << (i-1) for i,x in r)
        supp += sum(1 << (D+j) for j,v in enumerate(values) if v)
        check(supp==mask,r)
    return V


def selective(V):
    h = row(CUT,D)
    removes = set(REMOVE)
    found = [(r,A) for r,A in V if r in removes]
    check(len(found)==len(removes))
    added = []
    for a,A in found:
        s = -dot(h,a)
        check(s>0)
        for b,B in V:
            if (A|B).bit_count()>len(BASE10)+2:
                continue
            t = dot(h,b)
            if t>0:
                added.append(join(a,b,t,s))
    print("Removed",len(found),"extra directions",len(added),added,flush=True)
    return [r for r,W in V if r not in removes]+added


def tail_check(r,h,ab,K):
    N0 = 520
    k0 = K+(N0-D)*ab
    z = (D-1)*N0+M
    c0 = 4*D*(z+M)*k0-z*z*h*h
    c1 = 4*D*((z+M)*ab+(D-1)*k0)-2*(D-1)*z*h*h
    c2 = 4*D*(D-1)*ab-(D-1)**2*h*h
    check(c0>0 and c1>=0 and c2>=0,r,c0,c1,c2)


def verify_list(V,targets):
    central = ((R,2),(D,M-1))
    peak = ((1,2),(D,1))
    check(central in V and peak in V)
    rows = [mixture(terms,D) for terms in EXTRA10]
    covered,local = Counter(),Counter()
    excluded = reduced = 0
    for r in V:
        if r==central:
            continue
        a = sum(w for i,w in r if i>=R)
        b = sum(w for i,w in r if i>R)
        S = sum(i*w for i,w in r)
        H = sum(min(i,j)*w*v for i,w in r for j,v in r)
        h = a+b
        delta = a-b
        K = h*S-H
        tail_check(r,h,a*b,K)
        if r==peak:
            continue
        last = 0
        for N,p,q in targets:
            if 4*p*(K+(N-D)*a*b)>q*h*h:
                continue
            U = S+(N-D)*b
            W = H+(N-D)*b*b
            A = p*delta*delta
            B = (2*p*U-q*h)*delta
            C = p*U*U-q*W
            end = N-D if delta else 0
            t = max(0,min(end,(-B)//(2*A))) if A else 0
            if (A*t+B)*t+C>0 and (t==end or (A*(t+1)+B)*(t+1)+C>0):
                continue
            for x in range(end+1):
                if (A*x+B)*x+C>0:
                    continue
                try:
                    last = polar(r,D,R,N,x,U+delta*x,p,q,rows,last)
                    covered[N] += 1
                except ArithmeticError as err:
                    if err.args[0][0] != "uncovered":
                        raise
                    # local_check requires distinct knots 1,R,D, so the
                    # middle gap is positive and the chosen k well-defined.
                    u,v = local_check(r,N,R+x)
                    excluded += u
                    reduced += v
                    local[N] += 1
    print("Tail polynomials, n >= 52",len(V)-1)
    print("Polar rows",len(rows),"uses",sum(covered.values()),sorted(covered.items()))
    print("Local checks",sum(local.values()),sorted(local.items()))
    print("Subintervals excluded",excluded,"reduced to curve",reduced)


def verify():
    dims = range(320,520,10)
    print("Rank intervals checked",sum(check_curves(N) for N in dims),flush=True)
    targets = [(N,lower(N).numerator,lower(N).denominator) for N in dims]
    V = selective(rays())
    verify_list(V,targets)
    print("PASS. For n <= 31 use the theorem through dimension nine.")


if __name__ == "__main__":
    verify()
