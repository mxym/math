from itertools import combinations
from math import comb
from pathlib import Path
import tempfile,subprocess
if not __debug__:raise RuntimeError('assertions required')
E=list(combinations(range(8),2))
S=list(map(set,combinations(range(8),4)))
for h in range(3):
    a=5-2*h
    n=0
    for g in combinations(E,a):
        d=[sum(i in v for v in g) for i in range(8)]
        if not all(2-h<=d[i]+d[j]<=3-h for i,j in g):continue
        if h==0:
            assert sum(all((i in s)!=(j in s) for i,j in g)for s in S)<=8
        if h==1:assert max(d)==1
        n+=1
    assert n==[2520,420,0][h],(h,n)
    print('b=19, h=',h,'graphs',n)
for k in range(10):
    u=22-2*k
    assert 8+k+max((2*u+2)//3,(16*u+u+14)//(u+15))>=21
for h in range(3):
    assert 34-3*(4-2*h)-6*h==22
    assert 34-3*(5-2*h)-6*h==19
assert comb(8,4)//2==35 and 2**4==16
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'check'
    subprocess.run(['g++','-O3','-std=c++17',str(Path(__file__).with_name('matched.cpp')),'-o',str(exe)],check=True)
    subprocess.run([str(exe)],check=True)
print('PASS b>=22, effective codimension >=21 without 127/226')
