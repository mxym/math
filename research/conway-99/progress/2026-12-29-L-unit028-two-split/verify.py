"""Independent fresh directory replay of the full catalog, six domains and every physical charge."""
from tempfile import TemporaryDirectory
from subprocess import run
from pathlib import Path
import json
p=Path(__file__).resolve().parent
with TemporaryDirectory()as d:
 t=Path(d);r=run(['node',p/'catalog.cjs'],cwd=t,text=True,capture_output=True,check=True)
 assert [int(s.split()[2])for s in r.stdout.splitlines()if s.startswith('level ')]==[1,3,10,41,188,777,1746,981,68]
 C=json.loads((t/'core18.json').read_text());assert len(C)==26
 for n in ['rootface','keys']:run(['c++','-std=c++17','-O3',p/(n+'.cpp'),'-o',t/n],check=True)
 a=run([t/'rootface'],cwd=t,input='\n'.join(' '.join(map(str,c))for c in C),text=True,capture_output=True,check=True);print(a.stderr,end='',flush=True)
 assert [int(s.split()[2])for s in a.stderr.splitlines()]==[157952]*4+[381696]*2
 b=run([t/'keys'],cwd=t,text=True,capture_output=True,check=True);print(b.stdout,end='')
 rows=[list(map(int,s.split()))for s in b.stdout.splitlines()]
 assert len(rows)==len(set(tuple(r[:2])for r in rows))==17 and rows[0][:2]==[-1,-1] and all(r[2:]==[0]*6 for r in rows)
print('PASS: six complete 018 parents cannot share a unit 028 with three orthogonal splits on L.')
