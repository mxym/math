"""Exhaust six co-rooted Fano axes with exactly 12 product-two pairs."""
from pathlib import Path
from subprocess import run,PIPE
from tempfile import TemporaryDirectory
from hashlib import sha256
import sys,os

if not __debug__:raise RuntimeError('enable assertions')
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-fano-seven-light-sixteen'
for row in """
80f9edaaee4ecb487d72bbdbde6ac9b2817fa3fa5b537797dd75baf6ab4885d2  sparse.py
6c49fb18e2ab7e65bec0abb3046e8a29b0b85a6889298adfa8b4341a3ff2d7b5  matchlight.py
4bb8fe6bf13f05d51023b4347e2730b74687f3e249589edc0f82f8089c00e897  key.cpp
b0dfadcb17df3e01cf94b9eac88bc945ed9ef158aa0a958e167eda7a476d3861  bags.cpp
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

with TemporaryDirectory() as scratch:
    before=Path.cwd()
    os.chdir(scratch)
    for f in ('bags','key','signs','quick','blind','joint'):cc(f)
    print(test([sys.executable,'-IB',src/'sparse.py','6','12','gram']))
    for h,nb,nm,nk,ns in [(0,0,0,0,0),(1,10,3208,706,5536),(3,96,7581,1122,50277),(2,122,25574,2292,105464)]:
        print('four-contacts',h,'bags, matchings, keys, signed',nb,nm,nk,ns,flush=True)
        rows=test(['./bags','200000000'],''.join(s for s in open('gram') if s.startswith(f'6 12 {h} ')))
        assert len(rows.splitlines())==nb
        Path('rows').write_text(rows)
        paired=test([sys.executable,'-IB',src/'matchlight.py','rows'])
        assert len(paired.splitlines())==nm
        data=[]
        for l in paired.splitlines():
            v=[z for b in map(int,l.split())for z in divmod(b,256)]
            fs=[sum((b>>i&1)<<t for t,b in enumerate(v))for i in range(7)]
            data.append(' '.join(map(str,[0,0,0]+[j^1 for j in range(14)]+fs)))
        key=test(['./key'],'\n'.join(data)+'\n')
        assert len(key.splitlines())==nk
        trim=[]
        for l in key.splitlines():
            a=[divmod(int(x),256)for x in l.split()]
            i,=[i for i in range(7)if not any((x|y)>>i&1 for x,y in a)]
            trim.append(' '.join(str(256*drop(x,i)+drop(y,i))for x,y in a))
        signed=test(['./signs'],'\n'.join(trim)+'\n')
        assert len(signed.splitlines())==ns
        Path('signed').write_text(signed)
        for prev,out,args in [('signed','init',['./quick','20']),('init','wb',['./blind','200000','5000']),('wb','unresolved',['./joint','60000','500','5000'])]:
            with open(prev)as i,open(out,'w')as o:
                run(args,stdin=i,stdout=o,check=True)
            print(out,len(Path(out).read_text().splitlines()),flush=True)
        assert Path('unresolved').read_bytes()==b''
    os.chdir(before)
print('PASS: no six co-rooted axes with exactly 12 pairs of absolute product two')

