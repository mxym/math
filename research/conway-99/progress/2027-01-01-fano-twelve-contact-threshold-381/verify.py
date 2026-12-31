"""Exact replay on seven co-rooted axes with exactly thirteen product-two pairs."""
from pathlib import Path
from itertools import combinations
from subprocess import run,PIPE
from tempfile import TemporaryDirectory
import os,sys,hashlib

if not __debug__:raise RuntimeError('keep assertions enabled')
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'2026-12-31-fano-seven-light-sixteen'
match=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else here.parent/'2026-12-31-rank38-fano-seven-fourteen-376'/'match.cpp'
for line in """
80f9edaaee4ecb487d72bbdbde6ac9b2817fa3fa5b537797dd75baf6ab4885d2  sparse.py
4bb8fe6bf13f05d51023b4347e2730b74687f3e249589edc0f82f8089c00e897  key.cpp
b0dfadcb17df3e01cf94b9eac88bc945ed9ef158aa0a958e167eda7a476d3861  bags.cpp
2be7f0d2f166e03e6d1da98ce41119fc08ecda18f700c2e0e1ef8e538e553e81  signs.cpp
68e5df1820792bd809c94ebeaa67c84679c4ae0dbf80479c57425d220d00841d  blind.cpp
a8a73abf8355ac770c0a4bd5c3a0285efbede38f3d60a778b508bcc0434ef956  quick.cpp
faf76a2215711a1ea1181b404febfe7a293c0571dd5163ff5b2e4bf01a91c301  joint.cpp
""".strip().splitlines():
    h,name=line.split()
    assert hashlib.sha256((src/name).read_bytes()).hexdigest()==h
assert hashlib.sha256(match.read_bytes()).hexdigest()=='98d088f8a3cf67f65464566d53e414fe3ada10027ed76cc32941bc2ae647aa86'
totals={0:0,1:136,2:4196,3:66022,4:310135,5:409629,6:62457,7:20526,8:1358}
with TemporaryDirectory() as wd:
    original=Path.cwd()
    os.chdir(wd)
    Path('match.cpp').write_bytes(match.read_bytes())
    for f in ('bags','key','signs','match','quick','blind','joint'):
        if f!='match':
            code=(src/(f+'.cpp')).read_text()
            if f in ('quick','blind','joint'):
                target='for(int l=0;l<(x==2?2:1);l++)'
                assert code.count(target)==1
                code=code.replace(target,'for(int l=(x==2);l<(x==2?2:1);l++)')
            Path(f+'.cpp').write_text(code)
        run(['g++','-O3','-std=c++17',f+'.cpp','-o',f],check=True)
    def pipe(args,inp):
        return run(args,stdout=PIPE,text=True,input=inp,check=True).stdout
    run([sys.executable,'-IB',src/'sparse.py','7','13','grams'],check=True)
    for want in (0,1,8,7,2,6,3,5,4):
        pack=[]
        for row in open('grams'):
            n,b,h,word=row.split()
            if int(b)!=13 or int(h)!=want:continue
            four={pair for pair,x in zip(combinations(range(7),2),word)if x=='4'}
            H=[{j for j in range(7) if i!=j and tuple(sorted([i,j])) in four} for i in range(7)]
            if any((i in H[j] and H[i]&H[j]) or len(H[i]&H[j])>1 for i,j in combinations(range(7),2)):continue
            pack.append(row)
        masks=pipe(['./bags','200000000'],''.join(pack))
        pairs=pipe(['./match'],masks)
        encoded=[]
        for l in pairs.splitlines():
            v=[a for b in map(int,l.split()) for a in divmod(b,256)]
            assert len(v)==14
            sets=[sum((b>>i&1)<<t for t,b in enumerate(v)) for i in range(7)]
            encoded.append(' '.join(map(str,[0,0,0]+[j^1 for j in range(14)]+sets)))
        keys=pipe(['./key'],'\n'.join(encoded)+'\n')
        signed=pipe(['./signs'],keys)
        print('domain',want,len(pack),len(masks.splitlines()),len(pairs.splitlines()),len(keys.splitlines()),len(signed.splitlines()))
        assert len(signed.splitlines())==totals[want]
        stem=str(want)+'-'
        Path(stem+'signed').write_text(signed)
        del encoded,masks,pairs,keys,signed
        for prev,out,args in [('signed','init',['./quick','20']),('init','wb',['./blind','200000','5000']),('wb','res',['./joint','60000','500','5000'])]:
            with open(stem+prev)as i,open(stem+out,'w')as o:run(args,stdin=i,stdout=o,check=True)
            print(want,out,sum(1 for _ in open(stem+out)),flush=True)
        assert not Path(stem+'res').read_bytes()
        print('FIN',want,flush=True)
    os.chdir(original)
print('PASS',sum(totals.values()),'signed charts')

