from pathlib import Path
from itertools import combinations
import json,sys,tempfile,hashlib,subprocess
p=Path(__file__).resolve().parent;up=Path(sys.argv[1]).resolve()
def sha(b):return hashlib.sha256(b).hexdigest()
src=(up/'verify.py').read_bytes()
assert sha(src)=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
assert sha((up/'cat18.cjs').read_bytes())=='213dd2d8136f1fd798a62d153c03578538158b484119e7e4fc8968ef68a78549'
E={};exec(compile(src.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(up/'verify.py'),'exec'),E)
P=511;N=P<<9
def row(B,h,chart):
 f,g=chart;S=list(B)+list(f)
 for j,m in enumerate(f,18):
  for i in range(18):
   if m>>i&1:S[i]|=1<<j
 for i,r in enumerate(g,18):
  S[i]|=r<<22
  for j in range(4):
   if r>>j&1:S[22+j]|=1<<i
 return S
def emit(f,out):
 assert set(f)in ({'P'},{'P','E'});prices=f['P'];ls=f.get('E',[]);out.write(f'{len(prices)} {len(ls)}\n')
 for m,c in prices:assert type(m)==type(c)==int;out.write(f'{m} {c}\n')
 for v,g in ls:assert type(v)==int;out.write(f'{v}\n');emit(g,out)
def digest(ch):return sha(' '.join(map(str,list(ch[0])+list(ch[1]))).encode())
def run(td):
 t=Path(td);subprocess.run(['node',str(up/'cat18.cjs')],cwd=t,check=True);subprocess.run(['g++','-std=c++17','-O2',str(p/'stationary.cpp'),'-o',str(t/'check')],check=True)
 B=[E['core'](a)for a in json.loads((t/'core18.json').read_text())];H=[E['halves'](b)for b in B]
 fam=[]
 for k,(A,V)in enumerate(zip(B,H)):
  for L in combinations(range(len(V)),4):
   if not all(E['compat'](A,V[i],V[j])for i,j in combinations(L,2)):continue
   if any(any(not(A[u]>>v&1)for u in E['loc'](m&P)for v in E['loc'](m&N))for i,j,r in combinations(L,3)for m in [V[i][0]&V[j][0]&V[r][0]]):continue
   fam.append((k,list(L)))
 cover=json.loads((p/'cover.json').read_text());assert len(fam)==115 and [(k,L)for k,L,_ in cover]==fam;targets=set()
 for k,L,(i,j,r,perm) in cover:
  assert i in L and sorted(perm)==list(range(18));assert len({(x<9)^(u<9)for x,u in enumerate(perm)})==1
  h=H[k][i][0];g=H[j][r][0];assert H[k][i][1] and H[j][r][1]
  assert all((h>>x&1)==(g>>u&1)for x,u in enumerate(perm))
  assert all((B[k][x]>>y&1)==(B[j][perm[x]]>>perm[y]&1)for x,y in combinations(range(18),2))
  targets.add((j,r))
 assert len(targets)==14 and (13,0)in targets
 pr={}
 import zlib,base64
 parts=sorted(p.glob('proof-*.b85'));assert [f.name for f in parts]==['proof-%03d.b85'%j for j in range(len(parts))]
 raw=zlib.decompress(base64.b85decode(''.join(f.read_text().strip()for f in parts)))
 for line in raw.splitlines():
  k,i,d,f=json.loads(line);assert (k,i,d)not in pr;pr[k,i,d]=f
 used=set();cases=t/'cases';counts=[]
 with cases.open('w')as out:
  print(len(pr),file=out)
  for k,i in sorted(targets-{(13,0)}):
   A=B[k];h=H[k][i][0];charts=E['charts'](A,h);fs=[0]+[(1<<u)|(1<<v)for u in range(9)for v in range(9,18)]+E['setups'](A)[3];fc=' '.join(map(str,[h,len(fs)]+fs))
   for g in charts:
    key=k,i,digest(g);assert key not in used;used.add(key)
    print(fc,file=out);print(*row(A,h,g),file=out);emit(pr[key],out)
   counts.append(len(charts));print('root group',k,i,len(charts),flush=True)
 assert used==pr.keys() and sum(counts)==2996
 with cases.open()as f:subprocess.run([str(t/'check')],stdin=f,check=True)
 print('PASS 115 four-families; 14 marked types; 2996 completely excluded 26-site charts and one published marked type.')
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as td:run(td)
