"""Full e=0/1 replay using the published 28-parent and exact 39-core enumerators."""
from pathlib import Path
import argparse,sys,tempfile,os,hashlib,json,zlib,base64,subprocess
from itertools import combinations
from collections import Counter
import numpy as np

HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--orbit',type=Path,default=HERE.parent/'2027-01-01-three-shores-two-blind-caps')
p.add_argument('--blind',type=Path,default=HERE.parent/'2027-01-01-three-shores-one-edge-inventory')
p.add_argument('--edges',type=int,choices=[0,1])
args=p.parse_args();ORBIT=args.orbit.resolve();BLIND=args.blind.resolve()
edges=[args.edges] if args.edges is not None else [0,1]

def sha(b):return hashlib.sha256(b).hexdigest()
def run(cmd,inp=None,out=None):
    with open(inp or os.devnull,'rb') as x,open(out or os.devnull,'wb') as y:
        return subprocess.run(list(map(str,cmd)),stdin=x,stdout=y,stderr=subprocess.PIPE,check=True).stderr
def whole():
    files=json.loads((HERE/'upstream.json').read_text())
    for nm,hh in files.items():
        f=ORBIT/nm
        if not f.exists():f=BLIND/nm
        assert sha(f.read_bytes())==hh,(f,hh)
    run([sys.executable,'-IB',ORBIT/'orbits.py'])
    for a,d in [('general',ORBIT),('flexblindhist',BLIND),('solodirect',HERE),('solo-deep',HERE)]:
        run(['g++','-std=c++17','-O3',d/(a+'.cpp'),'-o',a])
    sys.path.insert(0,str(ORBIT));from gframes import canon
    tabh=[['827807160486be552031e0e20bf4d64a79210b9aca066b1967065db8d906c0be','d01262398e0426b6e98274070dfc34d51cd2cf595591b437cf44e3dfecb58659'],
          ['f6bd4b41bffa2f51029e184f1424db508885ceb86fef7be3723b8b29a7275f95','d4f3fdda83efd73cf14d75223e13eb1013a12fbbb1c9605456209fce1c1d993f']]
    coreh=['0d9631d145a94c2b41f063f0ca29dd2d8ef6d370ace333b87bb935c5c26bbf2d','fdbfc7590f2888c4e56a13cecee64907388340afc9dfe16503d8ec75a6d78744']
    for e in edges:
        run(['./general','0','330',e],out=f'g{e}.rows')
        fs=canon(e);assert len(fs)==[3270,5642][e]
        Path(f'canon{e}.txt').write_text(''.join(' '.join(map(str,x))+'\n' for x in fs))
        for k,prog in enumerate(['nolarge-boards.py','fewlarge-boards.py']):
            code='import sys,runpy;sys.path.insert(0,sys.argv[1]);sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name="__main__")'
            run([sys.executable,'-IB','-c',code,ORBIT,HERE/prog,e]+([1] if k else []),out='tables')
            s=Path('tables').read_bytes();assert sha(s)==tabh[k][e]
            S=run(['./flexblindhist','show'],'tables','cores').decode().splitlines()
            t=Path('cores').read_bytes();assert len(S)==len(s.splitlines()) and sum(int(z.split()[-1]) for z in S)==len(t.splitlines())
            assert len(t.splitlines())==([[0,0],[928,18147]][k][e])
            print('edge/large/tables/39-cores',e,k,len(S),len(t.splitlines()),flush=True)
            if k:
                assert sha(t)==coreh[e]
                run(['./solodirect'],'cores','40.txt')
                headers=[line for line in Path('40.txt').read_bytes().splitlines(keepends=True) if line.startswith(b'BOARD ')]
                assert len(headers)==[7,550][e]
                Path('boards').write_bytes(b''.join(headers))
                run(['./solo-deep','4000','49'],'boards','receipts')
                rec=[list(map(int,l.split())) for l in Path('receipts').read_bytes().splitlines()]
                assert len(rec)==len(headers) and all(x[2]==0 and x[3]<=4000 and x[4]==0 and sum(x[6:])==x[3] and x[6]==1 for x in rec)
                assert [x[:2] for x in rec]==[list(map(int,l.split()[1:3])) for l in headers]
                assert [sum(x[k] for x in rec) for k in range(6,16)]==[[7,40,6,0,0,0,0,0,0,0],[550,1653,773,308,46,26,0,0,0,0]][e]
                print('forty-cores/nodes/depth-populations/open/terminal',len(rec),sum(x[3] for x in rec),[sum(x[k] for x in rec) for k in range(6,16)],sum(x[2] for x in rec),sum(x[4] for x in rec),flush=True)
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp);whole()
