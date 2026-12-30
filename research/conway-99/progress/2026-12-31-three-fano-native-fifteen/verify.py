from pathlib import Path
import os,hashlib,re,runpy,sys,tempfile,subprocess
P=Path(__file__).resolve().parent
if len(sys.argv)==3:old,cat=map(Path,sys.argv[1:])
else:
 assert len(sys.argv)==1
 old=P.parent/'2026-12-31-three-fano-native-seventeen/verify.py'
 cat=P.parent/'2026-12-31-three-fano-native-sixteen/catalog.cpp'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(old)=='2e0a9712be242f3e68ff95e37b008bce9dbd96adc80e0a86a76dea19df6fa059'
assert sha(cat)=='d3705fbae66c404d15b3c1aaeafd36a48d477a1aedb5865bb743e7155283d881'
E=runpy.run_path(str(old));V=sorted(2*s for s in E['vals'](16,1));assert len(V)==415 and all(v.denominator==1 for v in V)
mass=f'{len(V)} '+' '.join(str(v)for v in V)+'\n'
get=runpy.run_path(str(P/'stars.py'))['data']
with tempfile.TemporaryDirectory()as tmp:
 d=Path(tmp);cxx=os.getenv('CXX','c++')
 for n,s in [('catalog',cat),('connected',P/'connected.cpp'),('split',P/'split.cpp')]:
  subprocess.run([cxx,'-O3','-march=native','-std=c++17',str(s),'-o',str(d/n)],check=True)
 a=subprocess.run([d/'catalog'],text=True,capture_output=True,check=True)
 assert a.stderr.strip()=='decompositions 27046 normalized forms 64170 classes 25'
 ids=a.stdout.splitlines();assert len(ids)==len(set(ids))==25
 print(a.stderr.strip(),flush=True)
 for t in (-1,1):
  out=subprocess.run([d/'split'],input=get(E,t),text=True,capture_output=True,check=True).stdout.splitlines()
  assert len(out)==20
  nx=0;mx=0
  for i,row in enumerate(out):
   z=re.fullmatch(r'(\d+) a (-?\d+) Z (\d+) pool (\d+) ab (\d+) uni (\d+) nodes (\d+) max (\d+) m 0 witness',row)
   assert z;v=list(map(int,z.groups()));assert v[0]==i and v[2] and v[7]<=4
   mx=max(mx,v[7]);nx+=v[6]
  print('split',t,'20/20 strict; nodes',nx,'max',mx,flush=True)
 proc=subprocess.Popen([d/'connected'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 proc.stdin.write(mass+a.stdout);proc.stdin.close()
 rows=[]
 for i,line in enumerate(proc.stdout):
  z=re.fullmatch(r'd (\d+) (\d+) (\d+) probes (\d+) tests (\d+) pair (\d+) nodes (\d+) max (\d+) cl 0',line.strip())
  assert z;v=list(map(int,z.groups()));assert v[0]==1+i and str(v[1])==ids[i] and v[-1]<=4
  rows.append(v);print(line,end='',flush=True)
 assert proc.wait()==0 and len(rows)==25 and sum(v[2]for v in rows)==330050
 print('connected totals',*[sum(v[j]for v in rows)for j in range(2,7)],'maximum',max(v[7]for v in rows))
print('PASS all 25 connected and both 20 split classes at J=16')
