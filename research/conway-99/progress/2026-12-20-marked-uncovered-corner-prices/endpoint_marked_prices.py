"""Exact arithmetic for the n=1638 endpoint under the marked-corner charge."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-20-covered-source-packing'))
from endpoint_source_sieve import rows, survives, discount

def new(g,V):
    n=1638
    delta=n+9*g-2079
    U=V+delta
    H=9*(2*n-2772-8*g)-12*V-2*U
    iso=max(i for i in range(100) if 3*i-2*(i//2)<=g)
    for j in range(min(iso,2*U//9)+1):
        for k in range(iso-j+1):
            for ell in range(2*g//3-j-k+1):
                upper_y=min(99,delta+(4*V-18*j-2*k-6*ell)//3)
                X=max(j+k+ell,99-upper_y)
                if X>99:
                    continue
                E=max(0,12*(99-X)-12*V-8*delta)
                raw=14*X-6*j-5*k-3*ell
                if 7*(raw-4*X-2*iso)+E>7*H:
                    continue
                b=discount(g,X,j,k,ell)
                if b>=0 and 7*(raw-b)+E<=7*H:
                    return True
    return False

if __name__=='__main__':
    base=[(g,V) for g,V in rows(1638) if survives(g,V)]
    assert len(base)==169
    out=[(g,V) for g,V in base if new(g,V)]
    assert out==[(56,14),(57,6),(57,7),(57,8),(58,0),(58,1),(58,2),(58,3)],out
    print('Necessary arithmetic pairs at n=1638:',out)
