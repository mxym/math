"""Exact 3-hard closure in both palettes; regeneration in temporary directory."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os,runpy
H=Path(__file__).resolve().parent
def validate(lines,x,h):
    ch=[tuple(map(int,z.split()))for z in lines]
    for n,*f in ch:
        assert n==len(f)==len(set(f))
        k=12 if x==0 else 12-x
        S=[{i for i in range(k)if u>>i&1}for u in f]
        assert all(1<=u<1<<k for u in f) and all(a and min(a)<3 for a in S)
        assert all(sum(i in a for a in S)==5 for i in (0,1,2))
        assert sum(len(a)==2 for a in S)==x and all(len(a)in(2,3)for a in S)
        cnt=Counter(p for a in S for p in combinations(sorted(a),2))
        assert max(cnt.values())==1
        if x==0:
            m=[None]*12
            for i in range(0,2*h,2):m[i]=i+1;m[i+1]=i
            for i in range(2*h,3):m[i]=3+i-2*h;m[3+i-2*h]=i
            for i in range(6-2*h,12,2):m[i]=i+1;m[i+1]=i
            bad={tuple(sorted((i,m[i])))for i in range(12)}
        elif x==2:bad={(0,3),(4,5),(6,7),(8,9)}
        else:bad={(3,4),(5,6),(7,8)}
        assert not bad.intersection(cnt)
        assert all(cnt.get((i,j),0)==int((i,j)not in bad) for i in range(3)for j in range(i+1,k))
    return len(ch)
def gram(exe,ls):
    P=run([str(exe),'0','10000000','1'],input='\n'.join(ls)+'\n',stdout=-1,encoding='ascii',check=True)
    R=[list(map(int,z.split()))for z in P.stdout.splitlines()]
    assert len(R)==len(ls)
    for i,(a,n,b,sol,d,oth)in enumerate(R):
        assert a==i+1 and n==int(ls[i].split()[0])and min(b,d)>0 and sol==oth==0
    print('both square classes empty for',len(R),'boards; nodes',sum(r[2]for r in R),sum(r[4]for r in R),flush=True)
def main():
    with TemporaryDirectory()as td:
        cc=os.environ.get('CXX','g++');b=Path(td)/'boards';g=Path(td)/'gram'
        for exe,src in [(b,'boards.cpp'),(g,'gram.cpp')]:run([cc,'-O3','-std=c++17',str(H/src),'-o',str(exe)],check=True)
        W=[]
        for h,(raw,n)in enumerate([(165888,614),(501504,678)]):
            rows=run([str(b),'3',str(h),'18'],encoding='ascii',stdout=-1,check=True).stdout.splitlines()
            assert f'raw={raw} reps={n}'in rows[0]
            ls=[z for z in rows if not z.startswith('#')]
            assert validate(ls,0,h)==n
            print('x=0',rows[0],flush=True);W+=ls
        assert Counter(int(z.split()[0])for z in W)=={12:369,13:923}
        gram(g,W)
        charts=runpy.run_path(str(H/'threeprivate.py'))['charts']
        for x,n in [(2,720),(3,48)]:
            W=[' '.join(map(str,[len(f),*f]))for f in charts(x)]
            assert len(set(W))==len(W)==n and validate(W,x,0)==n
            print('x',x,'literal',n,flush=True);gram(g,W)
        print('PASS: at most two fivefold squares through any edge.')
if __name__=='__main__':main()
