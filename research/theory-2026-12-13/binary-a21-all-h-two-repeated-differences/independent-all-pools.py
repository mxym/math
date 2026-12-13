from pathlib import Path
from itertools import combinations
from collections import Counter
import sys
n=0
bins=Counter()
for line in Path(sys.argv[1]).open():
    fields=line.split(); i,j,chart,a,b,k=map(int,fields[:6]); p=[tuple(map(int,x.split(":"))) for x in fields[6:]]
    assert i==n+1
    n+=1
    assert k==len(p)
    pool=p
    assert len(set(pool))==k and all(x<y and (x^y).bit_count()==20 for x,y in pool)
    for (u,v),(x,y) in combinations(pool,2):
        assert min((u^x).bit_count(),(u^y).bit_count(),(v^x).bit_count(),(v^y).bit_count())<10
    bins[chart,k]+=1
assert n==59136
print(sorted(bins.items()))
print('ROOT_A21_D2_ALL_POOLS_EXIT_0')
