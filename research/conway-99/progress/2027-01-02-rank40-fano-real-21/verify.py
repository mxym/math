from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib,subprocess,sys,platform,runpy
p=Path(__file__).resolve().parent
up=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2027-01-02-rank40-fano-twenty-nine'
def exactneg(M):  # integer fraction-free symmetric elimination
 a=[r[:]for r in M];prev=1
 for j in range(len(a)):
  v=a[j][j];col=[r[j]for r in a[j+1:]]
  if v<0:return True
  if not v:
   if any(col):return True
   continue
  for x in range(j+1,len(a)):
   for y in range(x,len(a)):
    z=a[x][y]*v-col[x-j-1]*col[y-j-1];assert z%prev==0
    a[x][y]=a[y][x]=z//prev
  prev=v
 return False
with TemporaryDirectory()as tmp:
 t=Path(tmp);f=t/'finite';runpy.run_path(str(p/'atlas.py'))['make'](up,f)
 assert hashlib.sha256(f.read_bytes()).hexdigest()=='d6d072aceb2261e656ffb1d5090c5211275426b4c5dab5ba49a6a616404e9a01'
 with f.open()as h:
  for i in range(150):next(h)
  R=[list(map(int,next(h).split()))for i in range(150)]
 assert all(len(r)==150 for r in R)
 cmd=['g++','-std=c++17','-O3']
 if platform.machine()in('x86_64','amd64'):cmd+=['-mpopcnt']
 subprocess.run(cmd+[str(p/'cover.cpp'),'-o',str(t/'cover')],check=True)
 phi=[0,1,2,-4,4,-2,-1];unique=set()
 for lo,hi,d,leaves,nodes,nreal in [(0,11,5,299439,6270600,30),(11,33,4,2444134,58222460,41),(33,45,3,4098785,67871740,25)]:
  got=[];ng=0;gram=None
  proc=subprocess.Popen([str(t/'cover'),'22',str(lo),str(hi),'3','54',str(d)],stdin=f.open('rb'),stdout=subprocess.PIPE,text=True)
  for l in proc.stdout:
   w=l.split();v=list(map(int,w[1:]))
   if w[0]=='case':
    assert len(v)==10 and v[1]==d and v[-1]==0;got.append(v)
   elif w[0]=='Gram':
    assert v==[ng,0]
   else:
    assert w[0]=='real' and len(v)==len(set(x%50 for x in v))==22 and v==sorted(set(v))
    v=tuple(v);assert exactneg([[14 if i==j else phi[R[i][j]]for i in v]for j in v])
    ng+=1;unique.add(v)
  assert proc.wait()==0 and [r[0]for r in got]==list(range(lo,hi)) and got[-1][-3:-1]==[leaves,nodes] and nreal==ng
  print('degree',d,leaves,nodes,ng,'real survivors 0',flush=True)
 print('PASS rank40 F<=21; distinct named Gram tests',len(unique))
