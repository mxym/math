from collections import Counter
from pathlib import Path
from itertools import combinations,product
import subprocess,tempfile
from cores import unions
from orbits import reps
here=Path(__file__).resolve().parent
def view(a,z):
    F=[r&65535 for r in a]+list(z)
    for b in (0,4):
        for i,j in product(range(b,b+4),range(8+b,12+b)):
            m=(1<<i)|(1<<j);F.extend([m]*(2-sum(v&m==m for v in z)))
    F += [0]*15
    assert len(F)==99
    axes=[]
    for b in (0,4):
        vs=list(range(b,b+4))+list(range(8+b,12+b))
        for k in (2,3):
            y={v:1 if h//2 in (0,k)else -1 for h,v in enumerate(vs)}
            w=[(3*y.get(t,0)-sum(s for u,s in y.items()if n>>u&1))//2 for t,n in enumerate(F)]
            assert Counter(w)=={1:14,-1:14,0:71};axes.append(w)
    return axes
def main():
    with tempfile.TemporaryDirectory()as tmp:
        exe=Path(tmp)/'four'; original=Path(tmp)/'boards'; kept=Path(tmp)/'kept'
        subprocess.run(['c++','-std=c++17','-O2',str(here/'fourhits.cpp'),'-o',str(exe)],check=True)
        with original.open('w') as f:
            for a in unions():print(*a,file=f)
        with original.open()as f,kept.open('w')as g:subprocess.run([str(exe),'first'],stdin=f,stdout=g,check=True)
        allq=[list(map(int,l.split()))for l in kept.read_text().splitlines()]
        base=reps(allq)
        print('generated 148996; eight-site prefilter',len(allq),'root-isomorphism representatives',len(base),flush=True)
        r=subprocess.run([str(exe)],input=''.join(' '.join(map(str,a))+'\n'for a in base),capture_output=True,text=True,check=True)
        rows=[list(map(int,l.split()))for l in r.stdout.splitlines()]
        seen=set();h=Counter();eq=[]
        for b,*z in rows:
            seen.add(b);A=view(base[b],z)
            for i,j in product((0,1),(2,3)):
                t=Counter((v,w) for v,w in zip(A[i],A[j])if v and w)
                assert sum(v*w*n for (v,w),n in t.items())==0
                h[t.total()]+=1
                if t.total()==12:eq.append(sorted(t.values()))
        assert len(seen)==len(base)==143 and len(rows)==299
        assert sum(h.values())==1196 and eq==[[2,3,3,4]]
        print('PASS: 299 fully named 16-root profiles; 1196 cross-axis pairs; overlap sizes',dict(sorted(h.items())),'signed 12-cell counts',eq)
if __name__=='__main__':main()
