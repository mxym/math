from pathlib import Path
import subprocess,sys
def run(*c):return subprocess.run(c,check=True,capture_output=True,text=True).stdout
if not Path('pair-11.gram').exists():print(run(sys.executable,'prepare_grams.py'))
print(run(sys.executable,'input.py','189'));print(run(sys.executable,'gram.py'))
print(run('g++','-std=c++17','-O3','five.cpp','-o','five'));print(run('g++','-std=c++17','-O3','search.cpp','-o','join'))
o=run('./five','sp10-189.txt','100000000','sp10-189');print(o)
assert [[int(x)for x in v.split()]for v in o.splitlines()]==[[1,483,1641517,420171],[-1,485,1601459,423737]]
o=run('./join','189');print(o)
assert o.strip().splitlines()==['side cid 189 si 0 rows 420171 frames 321717','side cid 189 si 1 rows 423737 frames 336672','done 189 L -1 keys 110 fullrank 703817366 local 14 survives 0 lowrank 343157']
# If --reverse is supplied, choose the five negatives as the coordinate frame; reachable rare final pairs are also checked by direct binary completion.
if '--reverse' in sys.argv:
 s=Path('search.cpp').read_text().replace('auto&left=p.g[0],&right=p.g[1]','auto&left=p.g[1],&right=p.g[0]').replace('if(t){lo++;','if(t){assert((t==2)==fallback10(a,b));lo++;')
 Path('reverse.cpp').write_text(s);print(run('g++','-std=c++17','-O3','reverse.cpp','-o','reverse'))
 o=run('./reverse','189');print(o);assert ' survives 0 lowrank 'in o
