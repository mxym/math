from collections import Counter
from itertools import combinations,product
from pathlib import Path
import sys
hist=Counter(); pairs_by={}
def xorlist(L):
    s=0
    for x in L:s^=x
    return s
for line in Path(sys.argv[1]).read_text().splitlines():
    frame,i,r,u,v,budget,mixed,*X=map(int,line.split())
    assert len(X)==len(set(X))==36
    cells=[[v%256 for v in X if v//256==j] for j in range(4)]
    assert list(map(len,cells))==[18,6,6,6] and all(xorlist(c)==128 for c in cells)
    for j in range(10):
        assert xorlist(q for q in X if (q>>j)&1)==((v if (u>>j)&1 else 0)^(u if (v>>j)&1 else 0))
    C=[Counter(x^y for x,y in combinations(c,2)) for c in cells]
    fixed=sum(sum(n*(n-1)//2 for n in c.values()) for c in C)//3
    fixed+=sum(sum(n*b[k] for k,n in a.items()) for a,b in combinations(C,2))
    assert budget==9-fixed
    F=Counter(x^y for x,y in product(cells[0],cells[1]))
    assert mixed==sum(F[x^y] for x,y in product(cells[2],cells[3]))
    assert mixed!=budget
    hist[(budget,mixed)]+=1
    pairs_by.setdefault((frame,i),[]).append((r,tuple(map(tuple,cells))))
assert len(pairs_by)==844 and sum(hist.values())==1688
for (a,ca),(b,cb) in pairs_by.values():
    assert a^b==128 and ca[:3]==cb[:3] and set(t^128 for t in ca[3])==set(cb[3])
print('Verified actual coordinates, Gram, plane counts, and both shifts in all 1,688 rows.')
print(sorted(hist.items()))
print('ROOT_SIDON_R0_LITERAL_EXIT_0')
