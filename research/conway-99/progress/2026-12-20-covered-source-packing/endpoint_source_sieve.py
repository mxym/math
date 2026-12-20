"""Arithmetic effect of source-line packing at n=1638 (standard Python)."""
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-20-crossing-bound-1638'))
from endpoint_arithmetic import rows

@lru_cache(None)
def discount(g,X,j,k,ell):
    # i and s count both cheap chart classes, irrespective of their actual h.
    best=-1
    for i in range(j+k,X-ell+1):
        if 3*i-2*(i//2)>g:
            break
        s=min(X-i,(2*g-4*i)//3)
        while s>=ell and 7*i+5*s-3*((i+s-j)//2)>99:
            s-=1
        if s>=ell:
            best=max(best,6*i+4*s)
    return best

def survives(g,V):
    n=1638
    d=n+9*g-2079
    U=V+d
    H=9*(2*n-2772-8*g)-12*V-2*U
    cap=max(i for i in range(100) if 3*i-2*(i//2)<=g)
    for j in range(min(cap,2*U//9)+1):
        for k in range(cap-j+1):
            for ell in range(2*g//3-j-k+1):
                y=min(99,d+(4*V-18*j-2*k-6*ell)//3)
                X=max(j+k+ell,99-y)
                raw=14*X-6*j-5*k-3*ell
                if X>99 or raw-4*X-2*cap>H:
                    continue
                dis=discount(g,X,j,k,ell)
                if dis>=0 and raw-dis<=H:
                    return True
    return False

if __name__=='__main__':
    base=list(rows(1638))
    kept=[(g,v) for g,v in base if survives(g,v)]
    assert (len(base),len(kept))==(239,169)
    print(len(base),'previous pairs;',len(kept),'after source packing.')
