from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations as C
import argparse,subprocess
D=Path(__file__).resolve().parent
GOALS={10:35,11:32,12:32,13:31,14:29}
seen=set()
for row in (D/'examples.tsv').read_text().splitlines():
    v=row.split();n,T=map(int,v[:2]);assert n not in seen and GOALS[n]==T;seen.add(n)
    h=[int(x,16)for x in v[2:12]];blocks=[int(x,16)for x in v[12:]]
    edges={(i,j)for i,j in C(range(10),2)if h[i]>>j&1}
    assert len(edges)==27 and all((h[i]>>j&1)==(h[j]>>i&1)for i,j in C(range(10),2))
    assert all(not(mask>>i&1) and 0<=mask<1024 for i,mask in enumerate(h))
    assert sum(set(C(t,2))<=edges for t in C(range(10),3))==T and len(blocks)==n
    holes=[];assert all((a&b).bit_count()<3 for a,b in C(blocks,2))
    for b in blocks:
        p=tuple(j for j in range(10)if b>>j&1);assert len(p)==4
        e=set(C(p,2))-edges;assert len(e)==1;holes+=list(e)
    assert len(set(holes))==n
assert seen==set(GOALS)
P=argparse.ArgumentParser();P.add_argument('--case',type=int,choices=[10,11,13,14]);args=P.parse_args()
with TemporaryDirectory()as td:
    prog=str(Path(td)/'ten');subprocess.run(['g++','-std=c++17','-O3','-march=native',str(D/'ten.cpp'),'-o',prog],check=True)
    for n in ([args.case]if args.case else[10,11,13,14]):
        s=subprocess.run([prog,str(GOALS[n]+1),str(n)],text=True,capture_output=True,check=True).stdout
        assert s.strip() in (D/'expected.txt').read_text().splitlines() and s.rstrip().endswith('models 0')
        print(s.strip(),flush=True)
print('PASS',flush=True)
