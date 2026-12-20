"""Rebuild fixed #124 / selected simultaneous high layer and seven double labels, then verify *every* 38-point diagram. No external packages."""
from pathlib import Path
import subprocess,sys,hashlib
from double14 import classify
def cmd(*a,out=None):
 return subprocess.run(a,check=True,text=True,stdout=out or subprocess.PIPE).stdout or ''
t=Path('double14-accepted.tsv')
if not t.exists():
 c=classify();Path('double14-reps.txt').write_text(''.join(' '.join(map(str,(*p,k)))+'\n'for p,k in sorted(c.items())))
 cmd('c++','-O3','-std=c++17','double14_emit.cpp','-o','double14_emit');cmd('./double14_emit')
assert hashlib.sha256(t.read_bytes()).hexdigest()=='8d9e1e75abc10e133b68b94ebfca6471913f7fa19f0d18e4d081d3ca67736eca'
if not Path('double14-tail31s.tsv').exists():cmd(sys.executable,'double14_tailor.py')
w=Path('double14-tail31s.tsv').read_text().splitlines();assert sum(int(l.split()[3])for l in w)==146016 and len(w)==9144
for n in ('double14_join_exact','double14_extensions','double14_gram_search'):cmd('c++','-std=c++17','-O3',n+'.cpp','-o',n)
charts=list(map(int,sys.argv[1:])) or list(range(20,32))
for j in charts:
 print(cmd('./double14_join_exact','124',str(j),str(j+1)).strip())
 p=Path(f'double14-full38-124-{j}.tsv')
 X=[l.split()for l in p.read_text().splitlines()];assert X and all(int(v[0])==j for v in X)
 ss=Path('full38.tsv');ss.write_text(''.join(str(k)+' '+' '.join(v[1:])+'\n'for k,v in enumerate(X)))
 cmd('./double14_extensions',str(ss),'slots.txt')
 out=cmd('./double14_gram_search',str(ss),'slots.txt','7','100000')
 print(out,end='');r=[l.split()for l in out.splitlines()]
 assert len(r)==len(X) and all(int(v[10])==0 and v[9]=='status' for v in r)
 assert list(map(int,[v[0]for v in r]))==list(range(len(X)))
 print('joint',j,'rank hist',{v[1]:sum(a[1]==v[1]for a in r)for v in r},'nodes',sum(int(v[6])for v in r))
