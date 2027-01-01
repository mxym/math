"""Zhang, Yongxian. Complete edge-template and finite graph checks."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
import subprocess
root=Path(__file__).resolve().parent

def scan_core():
    A=[53,77,83,106,154,166,169,212]
    squares=[]
    for i,j in combinations(range(8),2):
        for a,b in combinations(range(8),2):
            if (A[i]&A[j])&((1<<a)|(1<<b))==((1<<a)|(1<<b)):
                squares.append(frozenset((u,v) for u in (i,j) for v in (a,b)))
    E=set.union(*(set(s) for s in squares))
    through={e:[i for i,S in enumerate(squares) if e in S] for e in E}
    assert len(E)==32 and len(squares)==20
    prof=[sum(len(through[e])==2 for e in S) for S in squares]
    assert Counter(prof)=={1:8,2:12} and all(2<=len(v)<=3 for v in through.values())
    h=[Counter() for _ in range(7)]
    @lru_cache(None)
    def cover(edges):
        if not edges:return 0
        a,b=min(edges)
        return 1+min(cover(frozenset(e for e in edges if t not in e)) for t in (a,b))
    def rec(start,chosen,used):
        arcs=set()
        for i in chosen:
            for e in squares[i]:
                oth=sorted(x for x in through[e] if x!=i)
                if len(oth)==2:arcs.add(tuple(oth))
        h[len(chosen)][cover(frozenset(arcs))]+=1
        for j in range(start,20):
            if not (squares[j]&used):rec(j+1,chosen+[j],used|squares[j])
    rec(0,[],set())
    assert [dict(c) for c in h]==[{0:1},{2:12,3:8},{3:32,4:86,6:8},{3:8,4:80,5:148,6:52},{4:34,5:100,6:84,7:8,8:1},{4:4,5:24,6:40,7:4},{6:10,7:4}]
    assert max(60+t-k for t,c in enumerate(h) for k in c)==61
    gap=[11,8,9,10,10,10]
    assert gap==[3*(10-r)-v for r,v in enumerate((19,19,15,11,8,5))]
    assert min(sum(gap[r] for r in a) for a in product(range(6), repeat=4) if sum(a)>=5)==33
    print("C8 cover", [dict(sorted(c.items())) for c in h], "global/vertex gaps 33,16",flush=True)

def main():
    if not __debug__:raise RuntimeError("assertions required")
    scan_core()
    with TemporaryDirectory() as td:
        for nm in ('count','weight','owner','owner2'):
            path=Path(td)/nm
            subprocess.run(['c++','-std=c++17','-O3',str(root/(nm+'.cpp')),'-o',str(path)],check=True)
            s=subprocess.check_output([str(path)],text=True);print(nm, s,flush=True)
            # Each class records its maximum and number of ternary blocker assignments;
            # an incumbent is reused only within that same class.
            lines=s.strip().splitlines()
            assert len(lines)==3 and lines[0]=='domain 1480'
            for t,line in enumerate(lines[1:]):
                assert line.startswith('mate %d:'%t)
                p=[tuple(map(int,z.split('/'))) for z in line.split(':')[1].split()]
                if nm in ('owner','owner2'):
                    assert [j for i,j in p]==[1,8,24,32,16,0,0,2,16,48,64,32]
                    assert max(i for i,j in p[:6])<=5
                else:
                    assert [j for i,j in p]==[1,10,40,80,80,32]
                    assert [i for i,j in p]==({'count':[[7,7,6,4,3,2],[6,6,6,4,3,2]],'weight':[[19,19,15,11,8,5],[17,17,15,11,8,5]]}[nm][t])
    print("PASS rank38 subject to no ordinary light pair",flush=True)
if __name__=='__main__':main()

