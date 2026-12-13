from itertools import combinations
from pathlib import Path
import sys
FULL=(1<<21)-1
d=lambda a,b:(a^b).bit_count()
def four(edges,n=4):
    if n==0:return True
    for i in range(len(edges)-1,n-2,-1):
        a,b=edges[i]
        left=[(x,y) for x,y in edges[:i] if min(d(a,x),d(a,y),d(b,x),d(b,y))>=10]
        if len(left)>=n-1 and four(left,n-1):return True
    return False
rows=[s.split()[2:] for s in Path(sys.argv[1]).read_text().splitlines() if s.startswith("pre-mate 4 ")]
assert len(rows)==12
for k,row in enumerate(rows,1):
    a=[(p<<12)|h for p,h in (map(int,z.split(':')) for z in row)]
    X=a+[z^4095 for z in a]
    assert len(set(X))==24 and all(x.bit_count()%2==0 for x in X)
    Y={z for z in range(1<<21) if z.bit_count()%2==0 and all(d(z,x) in (10,12) for x in X)}
    pairs=sorted((y,z) for y in Y for i in range(21) if (z:=y^FULL^(1<<i)) in Y and y<z)
    assert four(pairs)
    possible=[]
    for I in combinations(range(21),3):
        x=a[-1]^FULL^sum(1<<i for i in I)
        if all(d(x,t) in (10,12,14) and ((d(x,t)==12)==(d(x,t^4095)==12)) for t in X if t!=a[-1]):
            possible.append(x)
    assert len(possible)==1
    retained=[(y,z) for y,z in pairs if min(d(y,possible[0]),d(z,possible[0]))>=10]
    assert not four(retained)
    print(k,len(Y),len(pairs),possible[0],len(retained),flush=True)
print('ROOT_ALL_12_LITERAL_EXIT_0')
