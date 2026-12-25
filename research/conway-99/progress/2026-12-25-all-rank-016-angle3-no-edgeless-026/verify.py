"""Exact replay; output of joins.cpp is always regenerated in a temporary directory."""
import base64, hashlib, os, re, subprocess, tempfile, zlib
from pathlib import Path
D=Path(__file__).resolve().parent
CASES={(9,9):(102,90),(9,10):(120,110),(9,12):(192,0),(10,10):(144,122),(10,12):(192,0),(12,12):(324,0)}
def run(args):
    return subprocess.run(list(map(str,args)),check=True,capture_output=True,text=True).stdout
with tempfile.TemporaryDirectory() as tmp:
    T=Path(tmp)
    for stem in ['joins','stations']:
        run([os.environ.get('CXX','c++'),'-std=c++17','-O2',D/(stem+'.cpp'),'-o',T/stem])
    total=0
    for (a,b),(allx,n) in CASES.items():
        board=T/'board'; out=run([T/'joins',0,0,3,b,0,board,a,0])
        assert tuple(map(int,re.search(r'solutions (\d+) survivor (\d+)',out).groups()))==(allx,n)
        assert len(board.read_bytes().splitlines())==n
        if not n: print(a,b,allx,n);continue
        data=zlib.decompress(base64.b64decode((D/f'price-{a}-{b}.b64').read_bytes()))
        digest,sep,table=data.partition(b'\n'); assert sep and digest.decode()==hashlib.sha256(board.read_bytes()).hexdigest()
        prices=T/'prices';prices.write_bytes(table);counts=run([T/'stations',board,prices]);print(a,b,allx,n,counts.strip());total+=int(re.search(r'(\d+) true-superset',counts).group(1))
    print('PASS: six complete joins; 322 physical cores excluded;',total,'priced external words')
