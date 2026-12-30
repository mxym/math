"""Exhaust all odd words in disjoint blocks; the two solvers exchange only physical core signatures."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import re,sys,subprocess,os
td=Path(sys.argv[0]).resolve().parent;inp=sys.stdin.read().split()
h=1+4*int(inp[0])+99**2;head=' '.join(inp[:h])+'\n'
words=list(map(int,inp[h+1:]));assert len(set(words))==len(words)==int(inp[h])==4568
args=[sys.argv[1],'10000000',*sys.argv[3:]];assert len(args)==4
nparts=40;J=int(os.environ.get('CONWAY_JOBS','1'));assert 1<=J<=8
def run(k):
 scope=words[k::nparts];s=head+str(len(scope))+'\n'+'\n'.join(map(str,scope))+'\n'
 out=subprocess.run([str(td/'wings'),*args],text=True,input=s,capture_output=True,check=True)
 m=re.search(r'19 independent: (\d+) exact impossible / (\d+) extends / (\d+) budget',out.stderr);assert m
 nc,nl,nb=map(int,m.groups());assert nc+nl+nb==len(scope)
 budgets=[];rr=[]
 for line in out.stdout.splitlines():
  t=line.split()
  if t[0]=='BUDGET':assert len(t)==2 and int(t[1]) in scope;budgets.append(int(t[1]));continue
  v=tuple(map(int,t));assert len(v)==16 and v[0] in scope and all(0<=x<1024 for x in v[1:]);rr.append(v)
 assert len(budgets)==len(set(budgets))==nb
 assert len(set(v[0]for v in rr)-set(budgets))==nl
 stat=re.search(r'wing rejections (\d+) (\d+) (\d+) (\d+)  / capped (\d+) / wingnodes (\d+)',out.stderr)
 assert stat
 msg=f'PART {k} / {nparts}: {len(scope)} words / {nc} zero / {nl} survive / {nb} budget; corner statistics '+','.join(stat.groups())
 print(msg,file=sys.stderr,flush=True)
 if os.environ.get('CONWAY_PROGRESS'):
  with open(os.environ['CONWAY_PROGRESS'],'a') as f:print(msg,file=f)
 if nl or nb:
  for r in rr:print(*r,file=sys.stderr)
  print('BUDGET WORDS',*budgets,file=sys.stderr)
 return len(scope),nl,nb
with ThreadPoolExecutor(max_workers=J) as ex:rows=list(ex.map(run,range(nparts)))
n,op,bu=map(sum,zip(*rows));assert n==4568;print(n-op-bu,'exact impossible /',op,'extends /',bu,'budget;',file=sys.stderr,flush=True)
