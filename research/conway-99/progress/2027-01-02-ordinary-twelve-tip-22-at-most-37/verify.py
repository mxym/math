"""Twelve active tips, nine axes on an unpaired active edge and at most one unused active pair."""
from pathlib import Path
import itertools,subprocess,tempfile,os,sys
from hashlib import sha256
def run(args,data=None):
 return subprocess.run(args,input=data,capture_output=True,check=True)
def build(root,b):
 canon=(root/'canon.cpp').read_text()
 for before,after in [('using A=array<int,12>',f'using A=array<int,{b}>'),('l<12;l++',f'l<{b};l++'),('i<12;i++',f'i<{b};i++'),('4095,4095<<12',f'4095,{(1<<b)-1}<<12')]:
    assert before in canon
    canon=canon.replace(before,after)
 Path('can.cpp').write_text(canon)
 for file,name in [(Path('can.cpp'),'can'),(root/'screen.cpp','scr'),(root/'gram.cpp','gram')]:
    run(['c++','-std=c++17','-O3',str(file),'-o',name])
 for m in (10,11):
    rootcode=(root/'rooted.cpp').read_text()
    for a,t in [('if(x==12){go();return;}',f'if(x=={m}){{go();return;}}'),('d<=4;','d<=5;'),('argc==5','argc==6'),('j<=4;j++','j<=5;j++'),('norm[4]==12&&',f'norm[4]+norm[5]=={m}&&'),('4*norm[4]==36);',f'4*norm[4]+5*norm[5]=={3*b});')]:
        assert a in rootcode
        rootcode=rootcode.replace(a,t)
    Path('root.cpp').write_text(rootcode)
    run(['c++','-O3','-std=c++17','root.cpp','-o','root'])
    for n5 in range(1+(m==11)):
        boards=set()
        for n1,n2 in itertools.product(range(m+1),repeat=2):
            n4=3*b-3*m+2*n1+n2-2*n5
            n3=m-n1-n2-n4-n5
            if min(n3,n4)<0:continue
            lines=run(['./root',*map(str,(n1,n2,n3,n4,n5))]).stdout
            ok=run(['./scr',str(b)],lines).stdout
            inp=b''.join(b' '.join(r.split()[1:])+b'\n'for r in ok.splitlines())
            boards.update(run(['./can'],inp).stdout.splitlines())
        ordered=sorted(boards)
        s=f'{m}' + ('five' if n5 else '')
        inp=b''.join(x+b'\n'for x in ordered)
        print('boards',s,len(ordered),flush=True)
        gram=run(['./gram',str(b),'1'],inp).stdout
        with open(s+'.data','wb') as f:
            for x,g in map(bytes.split,gram.splitlines()):f.write(ordered[int(x)]+b' '+g+b'\n')
        rows={'10':(108,5493,'a9634403a9c7a163ee79f27f5b3d2f48000fbcd78fdf04390339ffce9cc75835'),
              '11':(3007,301393,'419d38c4bd6ea340b1f9b54d46a0a85ef9b5dadf41c810195fcddd831ba2df6e'),
              '11five':(13,356,'aac52d560da1362f129ec32efa5f1aa3d7a1e2ca29cb9efde532588ccc134667')}
        assert rows[s]==(len(ordered),len(gram.splitlines()),sha256(Path(s+'.data').read_bytes()).hexdigest())

def main():
    if not __debug__:raise RuntimeError("enable assertions")
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    assert len(sys.argv)<=2
    root=base/'2027-01-02-ordinary-twelve-endpoint'
    for f,h in {'rooted.cpp':'03df2bfbc74d859b4d06eb07b488603835f4362ead0c17c90d780a6482f7f82e',
                'canon.cpp':'ad96e7ec6442edf9792250e950f17bc2b062defb3386b0665f91666a72d5d3fb',
                'screen.cpp':'4cec7a933ccd0d3826d13c2e3652bdf5e8303396002c044f209944ef0f04f5c9',
                'gram.cpp':'d8fe1582263167519f1e38ce52c588abcf98eea29bd79cc69062d2f98b98ff7b'}.items():
        assert sha256((root/f).read_bytes()).hexdigest()==h
    src=Path(__file__).resolve().parent/'unpaired.cpp'
    with tempfile.TemporaryDirectory()as td:
        cwd=Path.cwd()
        try:
            os.chdir(td)
            build(root,9)
            run(['c++','-O3','-std=c++17',str(src),'-o','test'])
            for file,expected in [('10',(0,1926,3567)),('11five',(0,356,0)),('11',(59,15134,286200))]:
                records=Path(file+'.data').read_bytes().splitlines(keepends=True)
                assert len(records)==sum(expected)
                histogram=[0,0,0]
                for a in range(0,len(records),5000):
                    rows=run(['./test'],b''.join(records[a:a+5000])).stdout.splitlines()
                    assert len(rows)==min(5000,len(records)-a)
                    for k,r in enumerate(rows):
                        i,found,vertices,nodes,rank=map(int,r.split())
                        assert i==k and not found and vertices>=0 and nodes>=0 and rank in (4,5,6)
                        histogram[rank-4]+=1
                    print(file,a+len(rows),'of',len(records),histogram,flush=True)
                assert tuple(histogram)==expected
        finally:os.chdir(cwd)
    print('PASS: 307242 Gram records; none extends to 22 in this case')
if __name__=='__main__':main()
