"""Exhaust all six co-rooted Fano axes under the two-axis edge bound."""
from pathlib import Path
from subprocess import run,PIPE
from tempfile import TemporaryDirectory
from hashlib import sha256
import sys,os

if not __debug__:raise RuntimeError('enable assertions')
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-fano-seven-light-sixteen'
for row in """
6c49fb18e2ab7e65bec0abb3046e8a29b0b85a6889298adfa8b4341a3ff2d7b5  matchlight.py
4bb8fe6bf13f05d51023b4347e2730b74687f3e249589edc0f82f8089c00e897  key.cpp
2be7f0d2f166e03e6d1da98ce41119fc08ecda18f700c2e0e1ef8e538e553e81  signs.cpp
68e5df1820792bd809c94ebeaa67c84679c4ae0dbf80479c57425d220d00841d  blind.cpp
a8a73abf8355ac770c0a4bd5c3a0285efbede38f3d60a778b508bcc0434ef956  quick.cpp
faf76a2215711a1ea1181b404febfe7a293c0571dd5163ff5b2e4bf01a91c301  joint.cpp
""".strip().splitlines():
    digest,name=row.split()
    assert sha256((src/name).read_bytes()).hexdigest()==digest,name

def cc(f):
    target=f
    a=(src/(f+'.cpp')).read_text()
    if f=='signs':
        a=a.replace('i<7;i++)cout','i<6;i++)cout').replace('i<7;i++){if(i)cout','i<6;i++){if(i)cout').replace('done==127','done==63').replace('j<7;j++)if(!(done','j<6;j++)if(!(done').replace('k<7;k++)','k<6;k++)').replace('nf<7;','nf<6;').replace('j<7;j++){int r[3]','j<6;j++){int r[3]')
    if f in ['quick','blind','joint']:
        orig='for(int l=0;l<(x==2?2:1);l++)'
        assert a.count(orig)==1
        a=a.replace(orig,'for(int l=(x==2);l<(x==2?2:1);l++)')
        a=a.replace('i<7;i++)','i<6;i++)').replace('j<7;j++)','j<6;j++)').replace('k!=67','k!=60').replace('at=4;for(int i=0;i<6;i++)','at=4;for(int i=0;i<7;i++)')
        assert 'k!=60' in a and 'at=4;for(int i=0;i<7;i++)' in a
    Path(target+'.cpp').write_text(a)
    run(['g++','-std=c++17','-O3',target+'.cpp','-o',target],check=True)
def test(cmd,inp=None):
    return run(cmd,input=inp,text=True,stdout=PIPE,check=True).stdout
def drop(m,i):
    return (m&((1<<i)-1))+((m>>(i+1))<<i)

from itertools import combinations, permutations
def parts(n,m):
    if not n:yield ();return
    for a in range(m,n+1):
        for t in parts(n-a,a):yield(a,)+t
def shapes():
    for cycle in (0,5,6):
        for p in parts(6-cycle,1):
            h={(i,i+1)for i in range(cycle-1)}
            if cycle:h.add((0,cycle-1))
            i=cycle
            for l in p:
                h.update((j,j+1) for j in range(i,i+l-1))
                i+=l
            yield h
V=range(6)
E=list(combinations(V,2))
def gram(H,B):
    # x^T M x with off-diagonal entries 1,2 or 4 at distinct fields, diagonal 14.
    a=[[0 if i==j else 4 if (min(i,j),max(i,j))in H else 2 if (min(i,j),max(i,j))in B else 1 for j in V]for i in V]
    d=1
    for k in V:
        pair=next(((i,i) for i in range(k,6) if a[i][i]),None)
        if pair is None:pair=next(((i,j)for i in range(k,6)for j in range(i+1,6)if a[i][j]),None)
        if pair is None:return True
        i,j=pair
        if i!=j:
            for t in V:a[i][t]=(a[i][t]+a[j][t])%7
            for t in V:a[t][i]=(a[t][i]+a[t][j])%7
        if i!=k:
            a[k],a[i]=a[i],a[k]
            for row in a:row[i],row[k]=row[k],row[i]
        assert a[k][k]
        d=d*a[k][k]%7
        w=pow(a[k][k],-1,7)
        for i in range(k+1,6):
            for j in range(k+1,6):a[i][j]=(a[i][j]-w*a[k][j]*a[i][k])%7
    return d%7 in (1,2,4)
def mask(p):return (1<<p[0])|(1<<p[1])

def generate(u,h):
    for H in shapes():
        if len(H)!=h:continue
        d=[4-2*sum(i in e for e in H) for i in V]
        b=12-u//2-2*h
        if b<0:continue
        seen=set()
        edges=[e for e in E if e not in H]
        autos=[]
        for p in permutations(V):
            if {tuple(sorted((p[i],p[j])))for i,j in H}==H:
                autos.append({(i,j):tuple(sorted((p[i],p[j])))for i,j in edges})
        for B in combinations(edges,b):
            if B in seen: continue
            r=[d[i]-sum(i in e for e in B)for i in V]
            if min(r)<0:continue
            seen.update(tuple(sorted(m[e]for e in B))for m in autos)
            row=[mask(e)for e in list(H)*2+list(B)]
            for i,c in enumerate(r):row.extend([1<<i]*c)
            row=[0]*(14-len(row))+sorted(row)
            assert len(row)==14 and all(sum((x>>i)&1 for x in row)==4 for i in V)
            yield row,gram(H,B)

def check(u,h,expect):
    allrows=list(generate(u,h))
    good=[r for r,ok in allrows if ok]
    print('class',u,h,'multigraphs',len(allrows),'Gram survivors',len(good),flush=True)
    assert (len(allrows),len(good))==expect
    if not good:return
    with open('tips','w')as out:
        for r in good:print(*r,file=out)
    paired=test([sys.executable,'-IB',src/'matchlight.py','tips'])
    data=[]
    for line in paired.splitlines():
        v=[z for b in map(int,line.split())for z in divmod(b,256)]
        assert len(v)==14
        fs=[sum((b>>i&1)<<t for t,b in enumerate(v))for i in range(7)]
        assert [s.bit_count()for s in fs]==[4]*6+[0]
        data.append(' '.join(map(str,[0,0,0]+[j^1 for j in range(14)]+fs)))
    assert data
    key=test(['./key'],'\n'.join(data)+'\n')
    trim=[]
    for line in key.splitlines():
        a=[divmod(int(x),256)for x in line.split()]
        i,=[i for i in range(7)if not any((x|y)>>i&1 for x,y in a)]
        trim.append(' '.join(str(256*drop(x,i)+drop(y,i))for x,y in a))
    assert trim
    signed=test(['./signs'],'\n'.join(trim)+'\n')
    Path('signed').write_text(signed)
    hist=[len(data),len(trim),len(signed.splitlines())]
    for prev,out,args in [('signed','init',['./quick','20']),('init','wb',['./blind','200000','5000']),('wb','unresolved',['./joint','60000','500','5000'])]:
        with open(prev)as i,open(out,'w')as o:
            run(args,stdin=i,stdout=o,check=True)
        hist.append(len(Path(out).read_text().splitlines()))
    print('counts',u,h,*hist,flush=True)
    assert Path('unresolved').read_bytes()==b''

stats={
    0:[(1,0),(1,1),(2,0),(4,1),(3,1),(0,0),(1,1)],
    2:[(3,3),(6,5),(18,14),(17,13),(8,4),(1,0)],
    4:[(9,8),(23,15),(51,34),(39,24),(10,8),(2,2)]}
with TemporaryDirectory() as scratch:
    before=Path.cwd()
    os.chdir(scratch)
    for f in ('key','signs','quick','blind','joint'):cc(f)
    for u in (0,2,4):
        assert len(stats[u])==1+(12-u//2)//2
        for h,expect in enumerate(stats[u]):check(u,h,expect)
    os.chdir(before)
print('PASS: no six co-rooted Fano axes.')
