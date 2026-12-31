from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import os,sys,json
P=Path(__file__).resolve().parent
with TemporaryDirectory() as td:
 d=Path(td)
 a=run([sys.executable,'-IB',str(P/'domain.py')],cwd=d,check=True,capture_output=True,text=True)
 assert a.stdout.strip()=='402-0 ((0, 1), (2, 3)) ((0, 2), (0, 3), (1, 2), (1, 3)) 7590 7 1404 116'
 print(a.stdout,end='',flush=True)
 charts=(d/'402-0.signed').read_text()
 assert [json.loads(line)[3] for line in charts.splitlines()]==list(range(116))
 exe=d/'solver'
 run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(P/'search.cpp'),'-o',str(exe)],check=True)
 r=run([str(exe),'30000'],input=charts,text=True,check=True,capture_output=True)
 assert r.stdout=='' and r.stderr.splitlines()[-1]=='FINAL 116 0 116 0'
 rows=[list(map(int,l.split())) for l in r.stderr.splitlines()[:-1]]
 assert len(rows)==116 and all(len(row)==7 and row[:4]==[i,0,1,1] for i,row in enumerate(rows))
 assert sum(x[4]for x in rows)==781 and sum(x[5]for x in rows)==105 and all(x[5]==x[6]for x in rows)
 assert [(x[0],x[5])for x in rows if x[5]]==[(21,35),(23,35),(25,35)]
 print('116 input orbits, 781 row-search nodes, 105 physical leaves all of modular rank >38; zero unresolved',flush=True)
 run([sys.executable,'-IB',str(P/'population.py')],check=True)
