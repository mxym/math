"""Check peak optimality for m >= 11, 315 <= mn <= 380, from scratch."""
from pathlib import Path
import sys
from collections import Counter
from extra import EXTRA11

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ten"))
from check import rays, selective
from certificates10 import EXTRA10
from verify import polar, mixture, check


def verify(V):
    pairs = [(m,n) for m in range(11,20) for n in range(m,381//m+1)
             if 315<=m*n<=380]
    dims = sorted(set(m*n for m,n in pairs))
    print("Pairs",len(pairs),"totals",dims,flush=True)
    check(all((N+8)*99*N>100*(N+2)**2 for N in dims))
    tests = [mixture(q,121) for q in EXTRA10+EXTRA11]
    # Put every row back in the true dimension, including its zero block.
    full = {N:[w[:56]+[w[55]]*(N-121)+w[56:] for w in tests] for N in dims}
    peak = ((1,2),(100,1))
    central = ((45,2),(100,9))
    check(peak in V and central in V)
    count = Counter()
    for r in V:
        if r==peak or r==central:
            continue
        a = sum(w for i,w in r if i>=45)
        b = sum(w for i,w in r if i>45)
        S = sum(i*w for i,w in r)
        H = sum(min(i,j)*w*v for i,w in r for j,v in r)
        h = a+b
        K = h*S-H
        if all(4*(N+8)*(K+(N-100)*a*b)>(N+2)**2*h*h for N in (315,380)):
            continue
        last = 0
        for N in dims:
            p,q = N+8,(N+2)**2
            U = S+(N-100)*b
            W = H+(N-100)*b*b
            A = p*(a-b)**2
            B = (2*p*U-q*h)*(a-b)
            C = p*U*U-q*W
            end = N-100 if a!=b else 0
            t = max(0,min(end,(-B)//(2*A))) if A else 0
            if (A*t+B)*t+C>0 and (t==end or (A*(t+1)+B)*(t+1)+C>0):
                continue
            for x in range(end+1):
                if (A*x+B)*x+C>0:
                    continue
                lifted = tuple((i if i<45 else 45+x if i==45 else i+N-100,w) for i,w in r)
                # Already lifted: set d=N and x=0, so the column map is the identity.
                last = polar(lifted,N,45,N,0,U+(a-b)*x,p,q,full[N],last)
                count[N] += 1
    print("Rows",len(tests),"lifts",sum(count.values()),sorted(count.items()))
    print("PASS")


if __name__ == "__main__":
    verify(selective(rays()))
