"""Exact replay for six literal fields of an odd pentad."""
from pathlib import Path
from itertools import combinations,permutations
from collections import Counter
import argparse,os,subprocess,sys,tempfile,hashlib
if not __debug__: raise RuntimeError('assertions required')
P=Path(__file__).resolve().parent
V=range(5)
E=list(combinations(V,2))
def pair(a,b):return tuple(sorted((a,b)))
def admissible(L):
    n=[{j for j in V if pair(i,j) in L}for i in V]
    if any(len(x)>3 for x in n):return False
    g=[set()for _ in range(15)]
    def edge(i,j):
        assert i!=j
        g[i].add(j);g[j].add(i)
    for i,(x,y) in enumerate(E):
        z=sorted(n[x]&n[y])
        if len(z)>2:return False
        for a in z:edge(5+i,a)
        if len(z)==2:edge(5+i,5+E.index(tuple(z)))
    for i in range(15):
        seen={i};wave={i}
        for h in range(3):
            nxt=[v for j in wave for v in g[j]if v not in seen]
            if len(nxt)>len(set(nxt)) or any(g[j]&wave for j in wave):return False
            seen.update(nxt);wave=set(nxt)
    return True
def labels():
    n=Counter()
    for L in combinations(E,6):
        if not admissible(L):continue
        key=min(sum(1<<E.index(pair(p[i],p[j])) for i,j in L)for p in permutations(V))
        n[key]+=1
    assert n=={187:60,221:60}
    print('six-edge orbits:',n,flush=True)
def run():
    labels()
    ap=argparse.ArgumentParser()
    ap.add_argument('--mask',type=int,choices=[187,221])
    ap.add_argument('--start',type=int,default=0)
    ap.add_argument('--stop',type=int)
    ap.add_argument('--native',action='store_true')
    args=ap.parse_args()
    assert args.mask or (not args.start and args.stop is None)
    with tempfile.TemporaryDirectory() as tmp:
        ex={}
        for s in ['pent-glue','canon','stage66']:
            ex[s]=str(Path(tmp)/s)
            subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17']+(['-march=native']if args.native else [])+[str(P/(s+'.cpp')),'-o',ex[s]],check=True)
        tot=0
        for k,n,c in [(187,168992,14585),(221,117528,10316)]:
            if args.mask and args.mask!=k:continue
            txt=subprocess.run([ex['pent-glue'],str(k),'save'],check=True,stdout=subprocess.PIPE).stdout
            assert len(txt.splitlines())==n
            reps=subprocess.run([ex['canon'],str(k)],input=txt,check=True,stdout=subprocess.PIPE).stdout.splitlines(True)
            assert len(reps)==len(set(reps))==c and all(len(a)==25 for a in reps)
            lo=args.start;hi=c if args.stop is None else args.stop
            assert 0<=lo<hi<=c
            t=0
            for i in range(lo,hi,256):
                y=reps[i:min(i+256,hi)]
                z=subprocess.run([ex['stage66'],str(k)],input=b''.join(y),check=True,capture_output=True)
                if z.stdout:raise RuntimeError('a completion remains')
                lines=z.stderr.decode().splitlines()
                assert len(lines)==len(y)
                for j,(row,ref) in enumerate(zip(lines,y),1):
                    col=row.split()
                    assert col[0].encode()==ref.strip() and col[1]=='evaluated'
                    assert col[3:6]==['hit=0',str(j),'hits=0']
                t+=int(col[2]);tot+=len(y)
                print('checked',k,lo,min(i+256,hi),'final tests',t,flush=True)
        if not args.mask:assert tot==24901
        print('INTERVAL ONLY'if args.mask else 'PASS full domain',tot,'without completion')
if __name__=='__main__':run()

