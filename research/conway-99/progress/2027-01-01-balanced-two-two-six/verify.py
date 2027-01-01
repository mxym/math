"""All labelled high-weight boards; no graph solver."""
from itertools import combinations
from math import comb
from collections import Counter

def cost(k,s,t):
    q,r=divmod(s,k)
    return (k-r)*(3*q-t)**2+r*(3*q+3-t)**2

def check():
    cells=[(i,j) for i in range(5) for j in range(5) if i>=2 or j>=2]
    assert len(cells)==21
    seen=Counter()
    for e in (15,16):
        for chosen in combinations(cells,e):
            rows=[0]*5;cols=[0]*5
            for i,j in chosen:
                rows[i]|=1<<j;cols[j]|=1<<i
            if any(x.bit_count()>4 for x in rows+cols):continue
            if any((x&y).bit_count()>2 for a in (rows,cols) for x,y in combinations(a,2)):continue
            seen[e]+=1
            assert e==15 and all(any(x.bit_count()==4 for x in a) for a in (rows,cols))
    assert 7*18+16*comb(7,2)==462 and 9*462-84*49==42<49
    B=[cost(16,56-2*t,7)+cost(2,t,14) for t in range(7,15)]
    assert B==[75,48,39,30,39,48,111,174] and 2*min(B)>42
    print("PASS codegree-compatible boards at 15,16 edges:",seen[15],seen[16],"; all 15-edge boards dual blind; residual 60 > 42")
if __name__=='__main__':
    if not __debug__:raise RuntimeError("assertions required")
    check()
