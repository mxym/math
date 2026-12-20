"""Check the entire representative cover. This requires the full short root-certificate file or will stop."""
from pathlib import Path
from collections import defaultdict,Counter
from tempfile import TemporaryDirectory
import subprocess
def unpack():
 O=[tuple(map(int,l.split()[1:])) for l in Path('orbits.txt').read_text().splitlines()if l.startswith('rep ')]
 assert len(O)==76829 and len(set(O))==len(O)
 P=[tuple(map(int,l.split())) for l in Path('prices.txt').read_text().splitlines()]
 assert len(P)==len(O)
 R={}
 for l in Path('link-certificates.tsv').read_text().splitlines():
  if not l or l.startswith('#'):continue
  i,n,u,v,site=map(int,l.split());assert O[i]==(n,u,v) and 0<=site<36 and i not in R;R[i]=site
 todo=defaultdict(list)
 for i,(j,n,u,v,ncols,it) in enumerate(P):
  assert j==i and (n,u,v)==O[i] and ncols>0 and 0<=it<=2048
  if it==0:assert i in R;todo[R[i]].append((i,*O[i]))
 assert sum(map(len,todo.values()))==len(R)
 return O,P,todo
def replay():
 O,P,todo=unpack();checked=0;nodes=0
 with TemporaryDirectory(dir='.')as stamp:
  for root,group in sorted(todo.items()):
   inpath=Path(stamp)/('root-%02d.txt'%root)
   inpath.write_text(''.join('rep %d %d %d\n'%v[1:]for v in group))
   cmd=['./links','instance.txt','principal.dat',str(inpath),'0',str(len(group)),'1000000000000','1',str(root)]
   with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True)as p:
    j=-1
    for j,l in enumerate(p.stdout):
     k,n,u,v,flag,got,vis=map(int,l.split());assert k==j and (n,u,v)==group[j][1:]and flag==0 and got==root and vis>0;checked+=1;nodes+=vis
    assert j+1==len(group) and p.wait()==0
   print('root',root,'completed',len(group),flush=True)
 assert checked+sum(bool(r[-1])for r in P)==len(O)
 print('all',len(O),'integer price',len(O)-checked,'empty link',checked,'total branch nodes',nodes)
if __name__=='__main__':replay()
