"""Replay one completely closed scalar chart, using the actual witness root at each compulsory word."""
from pathlib import Path
import subprocess as sp, sys
chart=int(sys.argv[1]); got=Path('witness-%03d.tsv'%chart);req=[tuple(map(int,r.split()))for r in got.read_text().splitlines()if r and not r.startswith('#')]
sp.run([sys.executable,'prepare_strict.py','pair-11.txt','anchor-observations-%03d.tsv'%chart,'original-%03d.txt'%chart,'good-%03d.txt'%chart],check=True)
if not Path('real-11.bin').exists() or not Path('pair-11.gram').exists():sp.run([sys.executable,'prepare_grams.py'],check=True)
sp.run(['g++','-O3','-std=c++17','capadj2.cpp','-o','capadj'],check=True)
sp.run(['./capadj',str(chart)],check=True)
sp.run(['g++','-O3','-std=c++17','forcedstar3.cpp','-o','star'],check=True)
inp=Path('anchor-%03d.txt'%chart).read_text().splitlines();assert len(req)==len(inp) and [r[0]for r in req]==list(range(len(req)))
allnodes=0
for index,raw,q,nodes in req:
    assert int(inp[index].split()[0])==raw and 0<=q<36 and nodes>0
    cp=sp.run(['./star',str(chart),'1000000000',str(index),str(index+1),str(q)],text=True,capture_output=True,check=True)
    vals=[l.split()for l in cp.stdout.strip().splitlines()];line=vals[-1];assert line[0]=='end'
    c,i,j,state,site,visited=map(int,line[1:]);assert (c,i,j,state,site,visited)==(chart,index,raw,0,q,nodes)
    allnodes+=visited;print('tested',chart,index,raw,'site',site,'empty; nodes',visited,flush=True)
print('forced domain covered:',len(req),'words; total nodes',allnodes)
