"""Standard-library from-zero driver. Requires a C++17 compiler."""
import argparse,collections,hashlib,os,pathlib,struct,subprocess,sys,tempfile
from itertools import combinations
if not __debug__:raise RuntimeError('assertions must be enabled')
D=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--workdir', help='new empty or existing temporary working directory; rebuilt intermediates are overwritten');args=p.parse_args()
temp=tempfile.TemporaryDirectory() if not args.workdir else None
K=pathlib.Path(temp.name if temp else args.workdir).resolve();K.mkdir(exist_ok=True,parents=True)
def run(*cmd,out=None):
 with (K/out).open('wb') if out else open(os.devnull,'wb') as f:
  subprocess.run(list(map(str,cmd)),cwd=K,stdout=f,check=True)
def sha(n):return hashlib.sha256((K/n).read_bytes()).hexdigest()
run(sys.executable,'-IB',D/'core.py',out='fn6ff.boards');assert sha('fn6ff.boards')=='ba54993f0ad40553ca9b4e400060dc7a24afe14a9e668ead0d54ef7ce44d7e1d'
run(sys.executable,'-IB',D/'fn6ptraces.py',out='trace.log')
assert sha('fn6ptraces.bin.txt')=='74e47b2dbca1cdb90a3501b2c1a5737ce46d9a20d69530b78548520172e300be' and sha('fn6proles.txt')=='234074a9bc9a5201c81d0a2613cb72a9d0674d26d0ffe2a790141c2555ca2bed'
for f in ['fn6pall','fn6pjoin']:
 run(os.getenv('CXX','g++'),'-std=c++17','-O3','-march=native',D/(f+'.cpp'),'-o',K/f)
run(K/'fn6pall',out='roles.count');assert sha('roles.count')=='394dba1df26e705f2874e4ac1c271ddce74cda2ac77cd55d57b01b3046056102'
run(K/'fn6pjoin',out='host-ledger.txt');assert (K/'host-ledger.txt').read_bytes()==(D/'host-ledger.txt').read_bytes()
r=[];shape=collections.Counter();cc=collections.defaultdict(set)
with open(K/'fn6positri.raw','rb')as f:
 while q:=f.read(40):
  a=struct.unpack('=10I',q);M=a[3];g=struct.unpack('='+str(M)+'I',f.read(4*M));shape[M]+=1;r.append((a,g))
assert len(r)==15565 and shape=={31:6314,32:9251}
# Regroup globally by actual candidate (not only its marked subpair).
edges=0
for l in (K/'fn6jk.edges').open():
 host,i,j=map(int,l.split());assert r[i][0][0]==r[j][0][0]==host and i!=j
 i,j=max(i,j),min(i,j);assert j not in cc[i];cc[i].add(j);edges+=1
s=collections.Counter();hist=collections.Counter()
with open(K/'fn6ff.boards')as f:hosts=[int(row.split()[0])for row in f]
assert hosts==[0]*154+[1]*34
for i in list(cc):
 for j in cc[i]:
  for k in cc[i].intersection(cc.get(j,())):
   h=r[i][0][0];assert h==r[j][0][0]==r[k][0][0];s[h]+=1
   counts=[]
   for v in [i,j,k]:
    a,g=r[v];H=a[8]|a[9]
    for U in [a[4]|a[5],a[6]|a[7]]:
     counts.append(sum(1 for x in range(a[3])if H>>x&1 and not U>>x&1 and g[x]&U==0))
   hist[tuple(sorted(counts))]+=1
assert s=={184:32} and hist=={(0,0,0,0,2,2):32}
assert all(hosts[h]==1 for h in s)
assert edges==228320
print('PASS: 188 anchors, 1882 marks, 1972 charts, 15565 full triples, 228320 compatible pairs; 32 triangles all on heavy anchor 184, each forces four cheap anchors, none feasible.',flush=True)
