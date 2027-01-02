"""Twelve active tips, an edge of load ten and a putative 22-axis star."""
from pathlib import Path
import itertools,subprocess,re,tempfile,os,sys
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
        rows={ '10':(16,533,'2f61a50bc4f4b0e63f545632cbb1475c011b72acb38a236f896f566b9ec3fe17'),
               '11':(732,35403,'a7944baf93a876a2c0bb2476f6a2f104b61b85043c900537e671541b17fe9815'),
               '11five':(5,48,'15fea6342dd644c741dfb24f246aa744f9da13316688cb344f7df269fff10638')}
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
    src=(base/'2027-01-02-ordinary-eleven-edge-excludes-twenty-two'/'extend.cpp').read_bytes()
    assert sha256(src).hexdigest()=='89454ba6ab146c209a876168b3e792f338e4396eaeb5fee4c22a7021d8c73601'
    # Ten old axes. Keep the ambient 6-space and the full matching of twelve labels.
    s=re.sub(r'\b11\b','10',src.decode())
    for a,b in [('depth==10','depth==12'),('r=10-depth','r=12-depth'),
                ('choice[10]','choice[12]'),('uniqueHere[12][22]','uniqueHere[13][22]'),
                ('sizeL(known)==44||sizeL(known)==45','sizeL(known)==40||sizeL(known)==41'),
                ('cost=41+10+depth','cost=40+10+depth'),
                ('for(int m=0;m<8192;m++)if(wt(m)==4){',
                 'int used=0;for(int b:B)used|=b;assert(wt(used)==10||wt(used)==11);for(int m=0;m<8192;m++)if(wt(m)==4&&wt(m|used)<=11){'),
                (' int prev=-1;', ' int used=0;for(int b:B)used|=b;for(int j=0;j<depth;j++)used|=X[which[choice[j]]].mask;int prev=-1;'),
                ('good=!(z&singles)','good=wt(X[u].mask|used)<=11&&!(z&singles)')]:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    with tempfile.TemporaryDirectory()as td:
        cwd=Path.cwd()
        try:
            os.chdir(td)
            build(root,10)
            Path('test.cpp').write_text(s)
            run(['c++','-O3','-std=c++17','test.cpp','-o','test'])
            for file,n,n5 in [('10',533,59),('11',35403,2524),('11five',48,48)]:
                raw=run(['./test'],Path(file+'.data').read_bytes())
                rows=raw.stdout.splitlines();assert len(rows)==n
                counts=0
                for k,r in enumerate(rows):
                    i,found,vertices,nodes,rank=map(int,r.split())
                    assert i==k and not found and vertices>=0 and nodes>0 and rank in (5,6)
                    counts+=rank==5
                assert counts==n5
                print(file,'records',n,'rank five',n5,'unresolved 0',flush=True)
        finally:os.chdir(cwd)
    print('PASS: no load ten with 12 active tips at 22 axes')
if __name__=='__main__':main()
