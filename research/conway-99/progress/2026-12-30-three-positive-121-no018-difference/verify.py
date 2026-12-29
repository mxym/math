import sys,subprocess,tempfile,pathlib,os,hashlib,json,base64,zlib
H=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(H));os.chdir(H)
from exterior import boards,core,CATS
from fancheck import maps,check
from treecheck import check as first
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory() as dir:
 d=pathlib.Path(dir);subprocess.run(['node',str(H/'cat18.cjs')],cwd=d,check=True,stdout=subprocess.DEVNULL)
 assert sha(d/'core18.json')==sha(H/'core18.json')
 subprocess.run(['g++','-O2','-std=c++17',str(H/'core.cpp'),'-o',str(d/'core')],check=True)
 p=subprocess.run([str(d/'core')],input=('\n'.join(' '.join(map(str,r))for r in CATS)+'\n').encode(),capture_output=True,check=True)
 assert p.stdout==(H/'boards.tsv').read_bytes() and 'rows 26 1905 2009 1951 1648 193 193 8' in p.stderr.decode()
 print('26 oriented support boards; 1,905 independent private-pair keys -> 16 complete 30-site disks',flush=True)
g=[core(v)for v in boards];assert len(g)==16 and maps('maps.tsv',[s[0]for s in g],[s[2]for s in g])==[0,1,8,9]
c=json.loads(zlib.decompress(base64.b85decode((H/'certificates.b85').read_bytes().strip())))
for i in [0,1,8]:first(i,c['trees'][str(i)])
check(c['fans']);print('PASS (rank-free, palette-free)',flush=True)
