from root46 import *
from tempfile import TemporaryDirectory
from hashlib import sha256
import subprocess
def verify(k,effect):
 a,L=model(k,effect)
 with Solver(name='g4',bootstrap_with=L,with_proof=True)as s:
  if s.solve():return ('SAT',len(L),a.top)
  pr=s.get_proof()or []
 if not any(x.strip()=='0'for x in pr):pr.append('0')
 with TemporaryDirectory()as t:
  t=Path(t);q=t/'board';p=t/'proof';raw=('p cnf %d %d\n'%(a.top,len(L))+''.join(' '.join(map(str,c))+' 0\n'for c in L)).encode();q.write_bytes(raw);p.write_text('\n'.join(pr)+'\n')
  with p.open('rb')as f:r=subprocess.run(['./rupcheck',q],stdin=f,capture_output=True,check=True)
  s=r.stdout.decode().strip();assert s.startswith('RUP verified')
 return ('RUP',len(L),a.top,sha256(raw).hexdigest(),s)

if __name__=='__main__':
 ledger={}
 for line in Path('ledger.tsv').read_text().splitlines():
  i,core,p,wt,nc,nv,h=line.split();i=int(i);assert i not in ledger
  assert tuple(R[i])==(int(core),[int(p)],int(wt))
  ledger[i]=(int(nc),int(nv),h)
 assert set(ledger)==set(range(116))
 lo,hi=map(int,sys.argv[1:3]);assert 0<=lo<hi<=116
 for k in range(lo,hi):
  w=verify(k,False);assert w[0]=='RUP' and w[1:4]==ledger[k],(k,w)
  print(k,*w,flush=True)
 print('PASS all',hi-lo,'claimed charts in',lo,hi)
