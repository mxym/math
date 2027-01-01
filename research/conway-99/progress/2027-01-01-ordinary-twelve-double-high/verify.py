from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,sys,subprocess
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
def run(td,labels,args):
 from boards import orbits,enc
 from pysat.solvers import Solver
 td=Path(td).resolve();td.mkdir(parents=True,exist_ok=True)
 exe=td/'rupcheck';subprocess.run(['g++','-std=c++17','-O2',str(D/'rupcheck.cpp'),'-o',str(exe)],check=True)
 O=orbits();assert len(O)==17 and len(set(O))==17
 totals=[0,0];lines=[]
 for i,d in enumerate(O):
  if i not in labels:continue
  L,S=enc(d);mx=max(abs(x)for cl in L for x in cl)
  rem=td/f'case-{i}.cnf';cnf='p cnf %d %d\n'%(mx,len(L))+''.join(' '.join(map(str,cl))+' 0\n' for cl in L)
  rem.write_text(cnf);hh=sha256(cnf.encode()).hexdigest()
  with Solver(name='g4',bootstrap_with=L,with_proof=True)as sol:
   assert sol.solve() is False;trace=sol.get_proof()
  if not trace or trace[-1].strip()!='0':trace=list(trace or [])+['0']
  pf='\n'.join(trace)+'\n'
  proc=subprocess.run([str(exe),str(rem)],input=pf,text=True,capture_output=True,check=True)
  name,yes,n,m,adds,total=proc.stdout.split();assert (name,yes)==('RUP','verified') and int(n)==mx and int(m)==len(L)
  line=' '.join(map(str,(i,d[0],d[1],d[2],mx,len(L),hh,int(adds))));print(line,flush=True);lines.append(line)
  if args.check:
   # Formula hashes are reproducible. A different solver version may emit a distinct valid trace.
   frozen=(D/'ledger.tsv').read_text().splitlines()[i].split();assert line.split()[:-1]==frozen[:-1]
  if args.keep:(td/f'case-{i}.rup').write_text(pf)
  else:rem.unlink()
  totals[0]+=len(L);totals[1]+=int(adds)
 if args.ledger:Path(args.ledger).write_text('\n'.join(lines)+'\n')
 print('PASS',len(lines),'boards',*totals,flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--workdir');a.add_argument('--pysat-path');a.add_argument('--range',type=int,nargs=2,default=(0,17));a.add_argument('--keep',action='store_true');a.add_argument('--ledger');a.add_argument('--no-check',dest='check',action='store_false');args=a.parse_args()
 if args.pysat_path:sys.path.insert(0,str(Path(args.pysat_path).resolve()))
 assert 0<=args.range[0]<args.range[1]<=17
 if args.workdir:run(args.workdir,range(*args.range),args)
 else:
  with TemporaryDirectory()as td:run(td,range(*args.range),args)
