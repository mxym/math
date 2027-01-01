from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
J=list(range(14));pairs=[p for p in combinations(J,2)if p[0]^1!=p[1]]
@lru_cache(None)
def labelings(masks):
    out=[];best=None
    for p in permutations(range(5)):
        a=[sum(1<<i for i,t in enumerate(p)if masks[t]>>j&1)for j in J]
        Y=[(j,j+1) if a[j]<a[j+1] else (j+1,j) for j in range(0,14,2)]
        assert all(a[i]&a[j]==0 and a[i]!=a[j]for i,j in Y)
        m=tuple(sorted((a[x],a[y])for x,y in Y))
        if best is not None and m>best:continue
        if best!=m:out=[];best=m
        options=[list(permutations([e for e in Y if (a[e[0]],a[e[1]])==v])) for v in sorted(set(m))]
        for u in product(*options):
            order=sum(sum(u,()),())
            assert sorted(order)==J
            out.append((p,[order.index(j)for j in J]))
    return best,out
def key(T,R):
    k,L=labelings(tuple(T))
    return k,min(tuple(tuple(sorted(tuple(sorted((x[a],x[b])))for a,b in R[i]))for i in p)for p,x in L)
def direct(line):
    f=list(map(int,line.split()))[1:];assert len(f)==20
    return key(f[::4],[[pairs[x] for x in f[i+1:i+4]]for i in range(0,20,4)])

# Optional representative for the longest orbit, in a fixed labelling.
# It is checked like any other record, and must canonically match generated records.
LONG = '0 1300 17 11 64 4117 61 68 73 9536 1 14 25 4138 66 63 76 10880 12 3 34'
def bank(rows):
    reps={}; mult=Counter()
    for line in rows:
        k=direct(line);mult[k]+=1
        reps.setdefault(k,line)
    target=direct(LONG)
    assert len(reps)==9358 and mult[target]==4 and sum(mult.values())==11426
    del reps[target]
    return ('\n'.join(reps.values())+'\n').encode(),(LONG+'\n').encode()
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import comb
import sys,os
if not __debug__:raise RuntimeError("Use assertions")
root=Path(__file__).resolve().parent
def counts():
    def bound(f):
        if not f:return 0
        assert f<=26
        deg=min(5,(106-4*f)//2)
        return f*deg//2
    def fee(f):return 292*(comb(f,2)-bound(f))-18600*f
    assert 4*29-14+4==106 and 106-4*27<0
    assert bound(26)==13 and bound(25)==37
    assert min(map(fee,range(26)))==-388204
    assert fee(26)==-392496
    for c,n,r in [(1845815,606,475),(1834825,602,1869)]:
        assert 2399*n-(c+fee(26))==r and 0<=r<2399
        assert 2399*n<c-388204
    assert 475//292==1 and 1869//292==6
    for h in range(6,14):
        assert 52-4*h<8*4
        for z in range(9):
            b=16-2*z
            for t in range(z%2,z+1,2):
                e=13-h-b-2*t
                if not (0<=e<=comb(b,2) and 2*t<=b*z):continue
                assert h<=9 or (h,z,t,b,e)==(13,8,0,0,0)
    print('PASS k<=4, F<=26; T>=606 when N=0; T+13N>=602')
if __name__=='__main__':
    with TemporaryDirectory() as t:
        z=Path(t)
        g=run([sys.executable,'-IB',root/'generate.py'],capture_output=True,check=True)
        s=[l.split()for l in g.stderr.decode().splitlines()]
        assert [l for l in s if l[0]=='sum']==[['sum','6','2','10420'],['sum','7','3','1006']]
        assert sum(l[0]=='domain' for l in s)==14 and len(g.stdout.splitlines())==11426
        run([os.environ.get('CXX','g++'),'-std=c++17','-O3',root/'check.cpp','-o',z/'check'],check=True)
        for data,n in zip(bank(g.stdout.decode().splitlines()),[9357,1]):
            r=run([z/'check'],input=data,stdout=-1,check=True)
            assert r.stdout.split()[:2]==[b'PASS',str(n).encode()]
            print(r.stdout.decode().strip())
    counts()

