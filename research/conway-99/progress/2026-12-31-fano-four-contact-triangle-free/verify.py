"""Rebuild from the complete upstream triples, or verify a hash-pinned restart."""
import argparse,hashlib,os,pathlib,shutil,subprocess,sys,tempfile
if not __debug__:raise RuntimeError("assertions must be enabled")
D=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--upstream',type=pathlib.Path,default=D.parent/'2026-12-31-fano-four-clique-cap-four');p.add_argument('--raw',type=pathlib.Path,help='upstream fn6positri.raw, little-endian uint32');p.add_argument('--workdir',type=pathlib.Path)
a=p.parse_args();temp=tempfile.TemporaryDirectory()if not a.workdir else None
K=pathlib.Path(temp.name if temp else a.workdir).resolve();K.mkdir(exist_ok=True,parents=True)
def H(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if not a.raw:
 subprocess.run([sys.executable,'-IB',str(a.upstream.resolve()/'verify.py'),'--workdir',str(K)],check=True);raw=K/'fn6positri.raw'
else:raw=a.raw.resolve()
assert H(raw)=='f3eb5d521850955c39a2e57fcc28e84e793cb182c07519f9aae6bc3432c6627a'
for name in ['fn6pcanon','fn6psolve']:
 subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-march=native',str(D/(name+'.cpp')),'-o',str(K/name)],check=True)
pr=subprocess.run([str(K/'fn6pcanon'),str(raw)],cwd=K,check=True,capture_output=True)
assert pr.stderr.splitlines()[-1]==b'TOTAL 15565 -> 1390'
assert H(K/'fn6positri.canon')=='84c9a00a8df5faac8b614337b1962e8639c373bec89a41e8ca961113c4a1e737'
assert H(K/'fn6positri.map')=='b068ae7b565aa378b91f6186e69086dfab9852459e08c07501804c62b0175acb'
pr=subprocess.run([str(K/'fn6psolve'),'24'],cwd=K,check=True,capture_output=True)
assert not pr.stdout and pr.stderr.splitlines()[-1]==b'1390 graphs 648581 columns 68462 nodes open 0'
assert H(K/'fn6positri.words')=='26983b29986b55d530fa875288726f2d6972360aff7a92b3d67812276a3189f1'
print('PASS: 15565 physical three-field charts -> 1390 signed graph orbits; 648581 exterior words, 68462 exact integer nodes, zero open boards.')
