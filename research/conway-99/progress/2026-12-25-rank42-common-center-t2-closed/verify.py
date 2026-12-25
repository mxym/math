"""Python 3.10+, C++17 and pinned preceding board enumeration; no packages/solver."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib,subprocess,sys
src=Path(__file__).resolve().parent
# Isolated mode deliberately omits the source directory: load this one helper explicitly.
import runpy
prepare=runpy.run_path(str(src/'prepare.py'))['prepare']
def coverage(rows):
    X=[{0,1+(v&1),*[3+j for j in range(35)if v>>(j+1)&1]}for v in rows]
    D=[14,10,4,*[2]*35];steps=0
    def go(R,D):
        nonlocal steps;steps+=1
        while R:
            chosen=set();remove=set()
            for j,b in enumerate(D):
                hits={r for r in R if j in X[r]}
                if b<0 or len(hits)<b:return False
                if b==0:remove|=hits
                elif len(hits)==b:chosen|=hits
            if chosen&remove:return False
            if not chosen and not remove:break
            for r in chosen:
                for j in X[r]:D[j]-=1
            R-=chosen|remove
        if not R:return not any(D)
        j=min((k for k,b in enumerate(D)if b),key=lambda k:sum(k in X[r]for r in R)-D[k])
        r=min(u for u in R if j in X[u]);other=R-{r};dd=D.copy()
        for j in X[r]:dd[j]-=1
        return go(other.copy(),D.copy())or go(other,dd)
    return go(set(range(len(X))),D),steps
def main():
    inp=Path(sys.argv[1]);old=src/'excluded-ids.txt'
    assert hashlib.sha256(old.read_bytes()).hexdigest()=='9c477550f0bceabd3f42b401bbe9ad8b2ef78ebecf5368ff3b9561e8a310982c'
    if len(sys.argv)>2:
        import json
        pp=Path(sys.argv[2]);previous=set(map(int,(pp/'previous-ids.txt').read_text().split()))|{int(s.split()[0])for s in (pp/'moment.txt').read_text().splitlines()}|set(map(int,json.loads((pp/'covers.json').read_text())))
        assert previous==set(map(int,old.read_text().split()))
    with TemporaryDirectory()as tmp:
        t=Path(tmp);n,k=prepare(inp,t/'templates',old);print('individual templates, nine-site shapes:',n,k,flush=True)
        for ex in ('search','labels'):
            subprocess.run(['c++','-std=c++17','-O3',str(src/(ex+'.cpp')),'-o',str(t/ex)],check=True)
        with (t/'full').open('w')as o:
            subprocess.run([str(t/'search'),str(t/'templates'),'0',str(n),'1'],stdout=o,check=True)
        full=(t/'full').read_text().splitlines();assert len(full)==246
        with (t/'candidates').open('w')as o:
            subprocess.run([str(t/'labels'),str(t/'full'),'1'],stdout=o,check=True)
        layers=[list(map(int,s.split()))for s in (t/'candidates').read_text().splitlines()]
        assert len(layers)==246
        assert sum(row[1]for row in layers)==73168 and sum(len(row)-7 for row in layers)==5144
        sparse=0;hard=[]
        for idx,n,h0,h1,m,p_y,p_v,*rows in layers:
            assert len(rows)==len(set(rows))==h0+h1
            if m<2 or h0<10 or h1<4 or p_y<2 or p_v<2:
                sparse+=1;continue
            ok,nodes=coverage(rows);assert not ok;hard.append(nodes)
        assert sparse==244 and len(hard)==2
        print('PASS whole (2,2,0,0,0):',sparse,'shortages,',len(hard),'complete empty binary covers; search nodes',hard)
if __name__=='__main__':main()
