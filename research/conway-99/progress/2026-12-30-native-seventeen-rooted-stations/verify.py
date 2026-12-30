from pathlib import Path
import os,sys,gzip,json,base64,zlib,runpy,tempfile,subprocess
P=Path(__file__).resolve().parent
def main(W,prior,deep):
 src=runpy.run_path(str(deep/'verify.py'));orb=runpy.run_path(str(deep/'orbit.py'));group=runpy.run_path(str(deep/'flow.py'))['group'];props=runpy.run_path(str(deep/'projection.py'))['props']
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-fsanitize=shift,signed-integer-overflow','-fno-sanitize-recover=all',prior/'station.cpp','-o',W/'station'],check=True)
 fs=sorted(P.glob('board-*.txt'))
 A={int(g):t for f in prior.glob('record-*.txt')for g,t,p in json.loads(zlib.decompress(base64.b64decode(f.read_bytes())))}
 G=sorted(int(f.stem[6:])for f in fs);assert len(G)==len(set(G))==33 and all(A[g]==2 for g in G)
 assert __import__('hashlib').sha256(''.join(str(g)+'\n'for g in G).encode()).hexdigest()=='c970ecd78fcc100fd721dfc882bcf49436fbf283672be6f159c443159829f400';total=[]
 for f in fs:
  g=int(f.stem[6:]);ms=subprocess.run([W/'station','1'],input=f'{g>>128} {(g>>64)%(1<<64)} {g%(1<<64)}\n'.encode(),check=True,capture_output=True).stdout.decode().strip().split()
  st=json.loads(zlib.decompress(base64.b64decode(f.read_bytes())));closed=False;stats=[]
  for rec in st:
   assert not closed;op,perms=rec[:2];G=orb['loadgraph'](g,' '.join(ms),17,props);H,B,L,U,*_=G;A=src['maps'](H,B,L,U,perms);mc=group(len(B),A)
   if op=='all':
    stats.append(orb['check'](G,None,rec[2],mc));closed=True;continue
   assert op in ('cut','cover');ban=set()
   for k,pr in rec[-1]:
    assert k in range(len(B))and mc[k]not in ban;ban.add(mc[k]);sub=group(len(B),[v for v in A if v[k]==k]);stats.append(orb['check'](G,k,pr,sub))
   if op=='cover':
    m=rec[2]
    if m>=0:
     ii=[j for j in range(17)if m>>j&1];assert len(ii)==2 and H[ii[0]][ii[1]]<0 and {mc[i]for i,b in enumerate(B)if b&m==m}<=ban
    else:assert ~m in range(len(B))and L[~m]>0 and mc[~m]in ban
    closed=True
   else:ms=[v for i,v in enumerate(ms)if mc[i]not in ban]
  assert closed and stats;total+=stats;print('PASS',g,len(stats),sum(x[0]for x in stats),min(x[1]for x in stats),flush=True)
 print('PASS graphs/price cases/terms/columns/minimum gap',len(fs),len(total),sum(x[0]for x in total),sum(x[2]for x in total),min(x[1]for x in total))
if __name__=='__main__':
 prior=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-native-seventeen-full-stations'
 deep=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else P.parent/'2026-12-30-native-eighteen-span-fifteen'
 with tempfile.TemporaryDirectory()as w:main(Path(w),prior,deep)
