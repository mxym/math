"""Cross-check every marked-core template and every labelled 27-station realization."""
from pathlib import Path
import runpy,subprocess,tempfile,os,itertools,collections
D=Path(__file__).resolve().parent
s=runpy.run_path(str(D/'shape.py'));m=s['D'];P=range(8);edge=s['edge']
# Independently test all 8! positive maps; a column permutation, if it exists, is forced.
cols={tuple(edge(x,y)for x in P):y for y in range(8,16)};group=set()
for a in itertools.permutations(P):
 le=[]
 for j in range(8,16):
  v=[0]*8
  for x in P:v[a[x]]=edge(x,j)
  if tuple(v)not in cols:break
  le.append(cols[tuple(v)])
 if len(le)==8:group.add(a+tuple(le))
assert group==set(map(tuple,m))
L=s['output']();raw=''.join(' '.join(map(str,l))+'\n'for l in L);assert len(L)==209
with tempfile.TemporaryDirectory()as t:
 arr=[]
 for src,args in [('scan',['-1','0','1','all']),('alternate',[])]:
  dst=str(Path(t)/src);subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(D/(src+'.cpp')),'-o',dst],check=True)
  z=subprocess.run([dst,*args],input=raw,text=True,capture_output=True,check=True);lines=z.stdout.splitlines();assert len(lines)==len(set(lines))==210;arr.append(set(lines))
 assert arr[0]==arr[1]
print('PASS: 8 signed automorphisms checked against all 40320 row permutations; all 210 complete labelled boards identical in two independent algorithms.')
