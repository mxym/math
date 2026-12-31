"""Check five-axis pencils with two single tips and no strong pair."""
from hashlib import sha256
from tempfile import TemporaryDirectory
from subprocess import run
import os
from itertools import combinations,permutations,product
from pathlib import Path
import json,sys
def pair(x,y):return min(x,y),max(x,y)
def lab(n,u,h):
    E=list(combinations(range(n),2))
    V=range(n)
    b=2*n-u//2-2*h
    seen=set()
    for H in combinations(E,h):
        for B in combinations([e for e in E if e not in H],b):
            if (H,B)in seen:continue
            d=[4-sum(i in x for x in B)-2*sum(i in x for x in H)for i in V]
            if min(d)<0:continue
            perms=[]
            for pi in permutations(V):
                fun=lambda X:tuple(sorted(pair(pi[i],pi[j]) for i,j in X))
                a=fun(H),fun(B)
                seen.add(a)
                if a==(H,B):perms.append(pi)
            L=[frozenset(p)for p in H*2+B]+[frozenset({i})for i in V for _ in range(d[i])]
            L+=[frozenset()]*(14-len(L))
            assert len(L)==14
            yield H,B,L,perms
def generate(v,matching=()):
    if not v:
        cross={pair(i,j) for a,b in matching for i in labels[a] for j in labels[b]}
        if set(edges)<=cross:yield matching
        return
    a,*r=v
    for b in r:
        if not (labels[a]&labels[b]):
            yield from generate([j for j in r if j!=b],matching+((a,b),))
def matching_key(m):
    return min(tuple(sorted(pair(v[i],v[j])for i,j in m)) for v in codes)
def signed(m):
    tips=[v for e in m for v in e]
    masks=[sum(1<<j for j,v in enumerate(tips)if v>>i&1)for i in F]
    pos={e for b in masks for e in combinations([t for t in range(14) if b>>t&1],2)}
    neg=[]
    for b in masks:
        u=[2*i for i in range(7) if not (b>>(2*i)&3)]
        assert len(u)==3
        options=[]
        for a,c,d in product((0,1),repeat=3):
            x,y,z=[v+h for v,h in zip(u,(a,c,d))]
            row=((x,y),(x^1,z),(y^1,z^1))
            if not pos.intersection(row):options.append(row)
        neg.append(options)
    for rows in product(*neg):
        if len(set().union(*rows))!=3*len(F):continue
        yield [[(2*i,2*i+1)for i in range(7)],masks,rows]




def autos(M,perms):
    def rec(i,used,idx):
        if i==7:
            yield pi,tuple(idx)
            return
        x,y=mm[i]
        for j in range(7):
            if j in used:continue
            for z in (0,1):
                if (x,y)==(M[j][z],M[j][1-z]):
                    yield from rec(i+1,used|{j},idx+[2*j+z,2*j+1-z])
    for pi in perms:
        conv=lambda b:sum(1<<pi[k]for k in range(len(pi))if b>>k&1)
        mm=[(conv(x),conv(y))for x,y in M]
        if tuple(sorted(pair(a,b)for a,b in mm))==M:
            yield from rec(0,set(),[])

def signedkey(board,A):
    def permute(p,t):
        out=[None]*len(p)
        for i,R in enumerate(board[2]):
            out[p[i]]=tuple(sorted(pair(t[x],t[y])for x,y in R))
        return tuple(out)
    return min(permute(p,t)for p,t in A)

if not __debug__:raise RuntimeError("enable assertions")
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-fano-seven-light-sixteen'
for row in """
68e5df1820792bd809c94ebeaa67c84679c4ae0dbf80479c57425d220d00841d  blind.cpp
a8a73abf8355ac770c0a4bd5c3a0285efbede38f3d60a778b508bcc0434ef956  quick.cpp
""".strip().splitlines():
    digest,name=row.split()
    assert sha256((src/name).read_bytes()).hexdigest()==digest,name

def cc(f):
    target=f
    a=(src/(f+'.cpp')).read_text()
    if f in ['quick','blind']:
        orig='for(int l=0;l<(x==2?2:1);l++)'
        assert a.count(orig)==1
        a=a.replace(orig,'for(int l=(x==2);l<(x==2?2:1);l++)')
        a=a.replace('i<7;i++)','i<5;i++)').replace('j<7;j++)','j<5;j++)').replace('k!=67','k!=53').replace('at=4;for(int i=0;i<5;i++)','at=4;for(int i=0;i<7;i++)')
        assert 'k!=53' in a and 'at=4;for(int i=0;i<7;i++)' in a
    Path(target+'.cpp').write_text(a)
    run(compiler+[target+'.cpp','-o',target],check=True)

F=range(5)
target={(0,0):(1668,37,1725,961,961,852)}
compiler=[os.environ.get('CXX','g++'),'-std=c++17','-O3']
if os.getenv('NATIVE')=='1':compiler.append('-march=native')
source=(Path(sys.argv[2]).resolve() if len(sys.argv)>2 else Path(__file__).resolve().parent.parent/'2027-01-01-fano-two-tips-all-weak')/'rows.cpp'
assert sha256(source.read_bytes()).hexdigest()=='a68a60100415f8f9afda68703ecea7bec9f1f5b73cbc03b6f261839be79fe126'
with TemporaryDirectory() as scratch:
    before=Path.cwd()
    os.chdir(scratch)
    for f in ('quick','blind'):cc(f)
    run(compiler+[str(source),'-o','rows'],check=True)
    total=nodes=0
    for h in (0,):
     graphs=list(lab(5,2,h))
     assert len(graphs)==1
     for j,(H,edges,labels,perms) in enumerate(graphs):
        codes=[[sum(1<<p[j]for j in s)for s in labels]for p in perms]
        raw=list(generate(list(range(14))))
        mk=sorted(set(map(matching_key,raw)))
        ns=nu=0
        with open('signed','w')as out:
            for m in mk:
                A=list(autos(m,perms))
                seen=set()
                for board in signed(m):
                    ns+=1
                    sig=signedkey(board,A)
                    if sig in seen:continue
                    seen.add(sig)
                    print(json.dumps([0,0,0,nu,*board]),file=out)
                    nu+=1
        hist=[len(raw),len(mk),ns,nu]

        for x,y,cmd in [('signed','qt',['./quick','14']),('qt','bl',['./blind','100000','3000'])]:
            with open(x)as i,open(y,'w')as o:run(cmd,stdin=i,stdout=o,check=True)
            hist.append(len(Path(y).read_text().splitlines()))
        print('pencil',h,j,*hist,flush=True)
        assert tuple(hist)==target[h,j]
        items=Path('bl').read_bytes().splitlines(True)
        assert len(items)==852
        for at in range(0,len(items),16):
            data=items[at:at+16]
            res=run(['./rows','12000'],input=b''.join(data),capture_output=True,check=True)
            if res.stdout:print('Undecided',res.stdout,flush=True)
            assert not res.stdout
            log=res.stderr.decode().splitlines()
            assert log[-1]==f'FINAL {len(data)} 0 {len(data)} 0'
            calls=[list(map(int,line.split())) for line in log[:-1]]
            assert [c[0] for c in calls]==[json.loads(z)[3] for z in data]
            assert all(c[1]==c[5]==c[6]==0 and c[4]<=12000 for c in calls)
            total+=len(calls)
            nodes+=sum(c[4]for c in calls)
            print('cumulative rows and nodes',total,nodes,flush=True)
    os.chdir(before)
assert total==852
print('PASS: two-single all-weak cases impossible.',total,nodes)

