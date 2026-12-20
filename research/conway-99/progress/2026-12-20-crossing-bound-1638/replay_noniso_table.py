"""Run beside the verified 1318a0b four-low-chart release's Python, C++ and
pure inputs; this prints the present h<=9 nonisolated list without re-search."""
from parse_cov import raw_table
from subprocess import run
from tempfile import TemporaryDirectory
from pathlib import Path
import json
if __name__=='__main__':
 with TemporaryDirectory()as d:
  exe=str(Path(d)/'rootcheck')
  run(['c++','-O2','-std=c++17','replay_cov.cpp','-o',exe],check=True)
  old=run([exe],input=''.join(' '.join(map(str,a))+'\n'for a in raw_table()),text=True,capture_output=True,check=True)
  rows=[tuple(map(int,v.split()))for v in old.stdout.splitlines()];assert len(rows)==11153
  data=[json.loads(v)for v in Path('root_farkas_15.jsonl').read_text().splitlines()]
  imp=run([exe,'infeasible'],input=''.join(' '.join(map(str,[c,1,*[-z for z in mu],*[0]*105]))+'\n'for c,den,mu,gap,sz in data),text=True,capture_output=True,check=True)
  D=dict(tuple(map(int,v.split()))for v in imp.stdout.splitlines());assert len(D)==222 and min(D.values())>0
  ok=sorted((h,c)for c,h,e,m,iso,t in rows if t and not iso and c not in D and 0<h<=9)
  assert ok==[(7,595434318376),(8,182715033242),(9,595434316456)]
  print(ok)
