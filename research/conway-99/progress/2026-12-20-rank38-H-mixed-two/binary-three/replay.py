from pathlib import Path
from collections import Counter
import subprocess,sys
def run(*cmd):subprocess.run(list(cmd),check=True)
run(sys.executable,'rows.py')
if not Path('real-11.bin').exists()or not Path('pair-11.gram').exists():run(sys.executable,'prepare_grams.py')
run('g++','-O3','-std=c++17','binary_star.cpp','-o','star')
with open('checked.tsv','w')as out:subprocess.run(['./star','binary3-allwords.tsv','200000'],stdout=out,check=True)
rows=lambda f:[tuple(map(int,l.split()))for l in Path(f).read_text().splitlines()]
r=rows('checked.tsv');assert r==rows('binary-star3-all.tsv')
assert len(set((i,s)for i,s,*_ in r))==len(r)==418 and all(x[-2]>=0 for x in r)
print('joint charts',len(r),'empty links',len(r),'max nodes',max(x[-1]for x in r),'total visits',sum(x[-1]for x in r))
