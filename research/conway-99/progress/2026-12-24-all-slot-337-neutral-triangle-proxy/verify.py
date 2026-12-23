"""Usage: python3 -I verify.py RAW-TABLE.tar.gz. Only the Python standard library."""
import gzip, json, itertools, math, sys, tarfile
from fractions import Fraction as F
from hashlib import sha256
with tarfile.open(sys.argv[1]) as t:
    index=json.loads(gzip.decompress(t.extractfile('atom-index.json.gz').read()))['raw']
# In the T3 chart, with target (a,k1,k2,k3) and shifts (n1,n2,n3,j):
# charge shift sum n - 9j, station-height shift 4*n_i-sum n+j.
def canon(cost,heights):
    were=[]
    for sg in (-1,1):
        for k0 in itertools.permutations(heights):
            k=tuple(sg*x for x in k0)
            # Invert the four shifts at initial charge zero; see tri.py Chart(3).
            # Generic rational elimination to avoid negative-floor shortcuts.
            M=[[1,1,1,-9,0]]+[[3 if h==i else -1 for h in range(3)]+[1,k[i]] for i in range(3)]
            M=[[F(t) for t in row] for row in M]
            for i in range(4):
                h=next(h for h in range(i,4) if M[h][i]);M[i],M[h]=M[h],M[i]
                z=M[i][i];M[i]=[v/z for v in M[i]]
                for h in range(4):
                    if h!=i:
                        z=M[h][i];M[h]=[u-z*v for u,v in zip(M[h],M[i])]
            n1,n2,n3,j=(-math.floor(row[4]) for row in M); n=(n1,n2,n3);A=sum(n)
            T=cost+23*sum(x*x for x in n)+14*sum(x*y for x,y in zip(n,k))-10*sum(n[h]*n[i] for h in range(3) for i in range(h))-22*A*j+99*j*j
            were.append([A-9*j,T,*[k[i]+4*n[i]-A+j for i in range(3)]])
    return min(were)
for r,W in enumerate((4061,4058,4055,4052,4046,4043,4040,4037,4034),20):
    cost=76-2*r; z=canon(cost,[-1,0,1])
    assert z==[1,cost+9,-1,0,2]
    assert index[W]==['T3','W',z]
    cs=[i for i,e in enumerate(index) if e==['T3','C',z]]
    assert cs==([4047] if r==24 else [])
    assert (9*cost%7==0)==(r==24)
    print(r,cost,W,cs)
assert 231*math.factorial(3)==1386
print('PASS: nine signed triangle atoms; only r=24 needs C4047.')