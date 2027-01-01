"""Rebuild the entire first cubic atlas, then run the exact two-octet search."""
import os, subprocess, tempfile
from itertools import combinations, permutations
from pathlib import Path

def cubic(d=(3,)*8,i=0):
    if i==8:
        assert not any(d)
        yield ()
        return
    for row in combinations([j for j in range(i+1,8) if d[j]],d[i]):
        nxt=list(d)
        nxt[i]=0
        for j in row:nxt[j]-=1
        for tail in cubic(nxt,i+1):
            yield tuple((i,j) for j in row)+tail

def atlas():
    pool=set(cubic())
    assert len(pool)==19355
    data=[]
    while pool:
        g=min(pool)
        orbit=set();aut=[]
        for p in permutations(range(8)):
            h=tuple(sorted((min(p[i],p[j]),max(p[i],p[j])) for i,j in g))
            orbit.add(h)
            if h==g:aut.append(p)
        assert len(orbit)*len(aut)==40320 and orbit<=pool
        pool-=orbit
        print("orbit",len(orbit),"stabilizer",len(aut),flush=True)
        data.append(" ".join(map(str,[len(aut)]+[v for e in g for v in e])))
        data.extend(" ".join(map(str,p)) for p in aut)
    return "6\n"+"\n".join(data)+"\n"

if __name__=="__main__":
    if not __debug__:raise ValueError("assertions required")
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/"check"
        src=Path(__file__).resolve().with_name("check.cpp")
        subprocess.run([os.getenv("CXX","g++"),"-std=c++17","-O3",src,"-o",exe],check=True)
        subprocess.run([exe],input=atlas(),text=True,check=True)

