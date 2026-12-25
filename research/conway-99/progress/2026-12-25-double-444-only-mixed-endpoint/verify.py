from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter,defaultdict
from labels import frames
from deck import decks
from orbits import canon
import sys,subprocess
H=Path(__file__).resolve().parent
def run():
    label=list(frames())
    assert len(label)==76 and len(decks())==640
    with TemporaryDirectory() as td:
        exe=Path(td)/'mixed'
        subprocess.run(['c++','-O2','-std=c++17',str(H/'check.cpp'),'-o',str(exe)],check=True)
        a=subprocess.run([sys.executable,'-B',str(H/'writeframes.py')],text=True,capture_output=True,check=True)
        b=subprocess.run([str(exe)],input=a.stdout,text=True,capture_output=True,check=True)
        main=[list(map(int,t.split()))for t in b.stdout.splitlines()]
        board=[list(map(int,t.split()))for t in b.stderr.splitlines()]
    assert len(main)==76 and len(board)==1024
    keep=[(i,n)for i,*n in main if n[2]]
    assert {i for i,s in keep}=={20,32,48,66}
    for i,s in keep:
        assert s==[16,16,256,0,256,1024]
        a,b,c,w=label[i][3]
        assert sum(a)==1 and sum(b)==7 and sum(c)==2 and w==[1]*4
        # Real relabelings exchanging the two W,M matched-index names
        # within either half of the split move the occupied and missing
        # cross bins among all four corners.
        a0=a.index(1); assert b.index(1)==3-a0
        assert c[0]+c[1]==c[2]+c[3]==1
    V,g,F,_=label[20];cl=defaultdict(list)
    for v in range(60):cl[(v if v<8 else V[v-8],g[v],F[0][v],F[1][v])].append(v)
    hist=Counter(canon(a,list(cl.values()))for a in board)
    assert len(hist)==16 and set(hist.values())=={64}
    print('PASS: 76 equality frames, 640 labeled 016 cores; 4 equivalent source frames x 256 glues, all mixed and adjacent; 1024 exact double-site extensions on the standard frame, 16 named-root orbits, 288 physical color profiles.')
if __name__=='__main__':run()
