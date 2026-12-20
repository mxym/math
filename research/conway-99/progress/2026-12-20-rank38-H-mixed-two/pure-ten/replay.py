"""H+B pure-H individual annihilator exclusions. Run in the shared H+B release directory."""
import subprocess,sys
from pathlib import Path
def run(*p):subprocess.run(p,check=True)
run(sys.executable,'frames.py')
if not Path('pair-11.gram').exists()or not Path('real-11.bin').exists():run(sys.executable,'prepare_grams.py')
run('g++','-O3','-std=c++17','ten.cpp','-o','ten')
for m in map(int,sys.argv[1:]or[12]):
 with open('pure-h-%d.tsv'%m,'w')as g:subprocess.run(['./ten',str(m),'0','209','8000000'],check=True,stdout=g)
 t=[list(map(int,l.split()))for l in Path('pure-h-%d.tsv'%m).read_text().splitlines()]
 assert len(t)==209 and all(v[0]==i and v[1]==m and v[3:6]==[400,0,0]for i,v in enumerate(t))
 print('direction, scalar charts, frames/chart, max/sum visits:',m,len(t),400,max(v[-1]for v in t),sum(v[-1]for v in t),flush=True)
