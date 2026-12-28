"""All files are generated in an ephemeral temporary directory."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from collections import Counter
from itertools import combinations
import os,sys
H=Path(__file__).resolve().parent
def mat(h):
    m=[0]*12
    for i in range(0,2*h,2):m[i]=i+1;m[i+1]=i
    for i in range(2*h,6):m[i]=6+i-2*h;m[6+i-2*h]=i
    for i in range(12-2*h,12,2):m[i]=i+1;m[i+1]=i
    return m
def check_subchart(F,h):
    assert len(set(F))==len(F) and len(F) in (16,17,18)
    m=mat(h)
    f=[set(i for i in range(12)if z>>i&1) for z in F]
    assert all(0<z<4096 for z in F)and all(len(e)==3 and min(e)<6 for e in f)
    P=Counter(tuple(sorted(k))for e in f for k in combinations(e,2))
    assert max(P.values())==1
    assert all(P.get((i,j),0)==int(m[i]!=j) for i in range(6)for j in range(i+1,12))
    assert all(P.get(tuple(sorted((i,m[i]))),0)==0 for i in range(12))
    assert len(f)==15+h+sum(max(k)<6 for k in f)
def main():
    expect=[(156960,224),(143280,1505),(97024,775),(40704,26)]
    with TemporaryDirectory()as td:
        b=Path(td)/'boards';g=Path(td)/'gram'
        cc=os.environ.get('CXX','g++')
        for out,src in [(b,'boards.cpp'),(g,'hardgram.cpp')]:
            run([cc,'-O3','-std=c++17',str(H/src),'-o',str(out)],check=True)
        full=[];sizes=Counter()
        for h,(raw,n)in enumerate(expect):
            rows=run([str(b),str(h),'18'],stdout=-1,encoding='ascii',check=True).stdout.splitlines()
            assert f'raw={raw} reps={n}'in rows[0]
            C=[list(map(int,l.split())) for l in rows if not l.startswith('#')]
            assert len(C)==n
            for count,*f in C:
                assert len(f)==count;check_subchart(f,h);sizes[count]+=1
                full.append(' '.join(map(str,[count,*f])))
            print(rows[0],flush=True)
        assert sizes=={16:7,17:307,18:2216}
        out=run([str(g)],input='\n'.join(full)+'\n',encoding='ascii',stdout=-1,check=True).stdout.splitlines()
        assert len(out)==len(full)==2530
        totals=[0,0]
        for i,ln in enumerate(out):
            row,n,a,s,b,t=map(int,ln.split())
            assert row==i+1 and n==int(full[i].split()[0]) and a>=1 and b>=1 and s==t==0
            totals[0]+=a;totals[1]+=b
        print('Schur completions: zero for both square classes on all',len(out),'orbits. Search nodes:',totals,flush=True)
        print('PASS: at any edge the number of fivefold labels is at most five.')
if __name__=='__main__':main()
