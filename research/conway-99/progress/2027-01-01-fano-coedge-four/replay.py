"""Rebuild the two finite searches; either case may be run by itself."""
from pathlib import Path
from hashlib import sha256
import os,subprocess,sys,tempfile
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from boards import build
hashes={2:('5f2058424e198c9b06d5abd986ede980be1acb47dba9f21019c27827ae26afb5','6e2bc266bd336753c058e89b1391416645297c183c84a74e0989935444781b11'),3:('a562ef441b01e431f17d9f6350f252ff2455ccc7f4ce6d3d101a6c2a29649341','8741016ef46e17179e2dc120e0421990be56e6f29a66c830576eee7450e5fee2')}
totals={2:1569792,3:960686}
tailhash={2:'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',3:'ef06b9c60ed2b76b317829e1f921c88e7ffa78cc508c40970231e974fdbf2450'}
shstats={2:(1569792,0,0,2460826,0),3:(960655,31,0,987731,0)}
fhstats={2:(0,0,0,0,0),3:(31,0,0,673,34)}
def sha(p):return sha256(p.read_bytes()).hexdigest()
def run(j,W,regen=True):
 if regen:build(j,W)
 assert tuple(sha(W/(a+'-'+str(j)+'.clean'))for a in ['boards','pairs'])==hashes[j]
 cpp=W/'checker'
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(P/'core.cpp'),'-o',str(cpp)],check=True)
 def stage(mode,lim,n):
  out=W/(mode+'-'+str(j)+'.out');err=W/(mode+'-'+str(j)+'.log')
  with out.open('w')as o,err.open('w')as e:subprocess.run([str(cpp),str(j),str(lim),'0',str(n),mode],cwd=W,stdout=o,stderr=e,check=True)
  z=err.read_text().splitlines()[-1].split();assert z[:3]==['DONE','0',str(n)];ct=tuple(map(int,z[3:]));assert len(ct)==5 and sum(ct[:3])==n
  print(j,mode,ct,flush=True)
  return out,ct
 out,ss=stage('first',2000 if j==2 else 1500,totals[j])
 if j in shstats:assert ss==shstats[j]
 tail=W/f'tail-{j}.dat';rows=[]
 for line in out.read_text().splitlines():
  w=line.split();assert len(w)==7 and w[0]=='keep' and w[5]in ('1','2')
  rows.append(tuple(map(int,w[2:5])))
 assert len(rows)==ss[1]+ss[2] and len(set(rows))==len(rows)
 tail.write_text(''.join('%d %d %d\n'%r for r in rows));print('retained identity',j,len(rows),sha(tail),flush=True)
 if j in tailhash:assert sha(tail)==tailhash[j]
 last,hs=stage('deep',100000,len(rows))
 if j in fhstats:assert hs==fhstats[j]
 assert hs[1:3]==(0,0)and not last.read_bytes()
 print('PASS',j,'all pairings examined, zero surviving or budget-limited completions',flush=True)
if __name__=='__main__':
 args=list(map(int,sys.argv[1:]))or[2,3];assert all(j in [2,3]for j in args)
 with tempfile.TemporaryDirectory()as f:
  for j in args:run(j,Path(f).resolve())
