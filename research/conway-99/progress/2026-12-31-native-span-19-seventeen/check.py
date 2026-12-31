"""Pure integer/rational check of the 19-label rank-sixteen endpoint."""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
from math import gcd, prod
from functools import reduce
from operator import xor
import sys, hashlib

if not __debug__:raise RuntimeError("assertions required")
D=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-matched-octads-joint-population'
for f,h in [('verify.py','cd71e02d8147b3740d635a944cb5477b380a53356f9e82fd970af282e20a7369'),
            ('unique.json','4a3ddb01868d4f8da4b257963cabf06b5b63442144b01ac01eb7308b8f8f8c48'),
            ('outside.json','d74a98c945790a5cd1ba4c1242b57788b1ddc399620e029fa1918bed2c425e78')]:
    assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h

sys.path.insert(0,str(D.resolve()))
import verify as v
x=v.population()
assert sum(x)==99 and x[v.K.index(2304)]==1
sig=sorted(v.orbit(3670))
assert len(sig)==12
pairs=[(0,1),(2,5),(3,6),(4,7),(8,11),(9,12),(10,13)]
assert all(sum(v.at(m,i) for i in p)==1 for p in pairs for m in sig)
N=[sum((a==1)<<i for i,a in enumerate(r))for r in v.U]
def parity(m):return m.bit_count()&1
def rows(bits):return tuple(parity(q&bits) for q in sig)
def old(bits):return sum(parity(a&bits)<<j for j,a in enumerate(N))
trans={}
for tr in product(*pairs):
    mask=sum(1<<i for i in tr)
    assert trans.setdefault(old(mask),rows(mask))==rows(mask)
assert len(trans)==2

# Schur complement, including the exact diagonal before scaling.
cross=[[4-9*v.at(s,i) for i in range(14)] for s in sig]
lift=[v.lift(e) for e in cross]
assert all(v.mv(v.H,d)==e and 11*(22-v.dot(d,e))==156 for d,e in zip(lift,cross))
off=[[(44-11*v.dot(u,c))/3 for c in lift] for u in cross]
assert all(p.denominator==1 for row in off for p in row)
off=[list(map(int,r)) for r in off]

def matrices():
    for a in combinations_with_replacement(range(12),5):
        key=reduce(xor,(sig[i] for i in a))
        if key not in trans:continue
        need=[trans[key][i] for i in a]
        for s in range(64):
            A=[[0]*5 for i in range(5)]
            for b,(i,j) in enumerate(combinations(range(4),2)):
                A[i][j]=A[j][i]=s>>b&1
            for i in range(4):A[i][4]=A[4][i]=need[i]^(sum(A[i])&1)
            assert sum(A[4])%2==need[4]
            yield [[52 if i==j else off[u][w]-33*A[i][j]
                    for j,w in enumerate(a)]for i,u in enumerate(a)]

def psd_rank(A):
    rank=0
    while A:
        p=A[0][0]
        if p<0 or (not p and any(A[0])):return -1
        if p:
            rank+=1
            A=[[p*y-r[0]*z for y,z in zip(r[1:],A[0][1:])]for r in A[1:]]
        else:A=[r[1:]for r in A[1:]]
    return rank

def det(A):
    if not A:return 1
    return sum((-1)**j*t*det([r[:j]+r[j+1:]for r in A[1:]])
               for j,t in enumerate(A[0])if t)
def primitive(S):
    for i in range(5):
        z=[(-1)**j*det([r[:j]+r[j+1:]for r in S[:i]+S[i+1:]]) for j in range(5)]
        g=gcd(*z)
        if not g:continue
        assert not any(v.mv(S,z))
        return [a//g for a in z]
    raise AssertionError('not rank four')

C=Counter()
for S in matrices():
    k=psd_rank(S)
    C[k]+=1
    if k!=4:continue
    z=primitive(S)
    if not all(i%2 for i in z):continue
    C['odd']+=1
    if sum(z)<0:z=[-i for i in z]
    assert sorted(z)==[-1,1,1,5,5]
    assert all(11*sum(b*i for b,i in zip(bits,z))!=3*sum(z) for bits in product((0,1),repeat=5))
print(C)
assert C=={-1:11052,5:3456,4:852,'odd':96}
print('PASS: every remaining odd relation misses the station with core mark 2304')
