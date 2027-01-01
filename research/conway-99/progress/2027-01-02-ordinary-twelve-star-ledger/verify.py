"""Zhang, Yongxian. Exact selected-star accounting on a twelve-occupant edge."""
import argparse,subprocess,tempfile,sys
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
here=Path(__file__).resolve().parent
def main():
 if not __debug__:raise RuntimeError('enable assertions')
 p=argparse.ArgumentParser()
 for k,s in [('base','2027-01-02-ordinary-twelve-endpoint'),('up','2027-01-02-ordinary-twelve-endpoint-seventeen')]:p.add_argument('--'+k,type=Path,default=here.parent/s)
 a=p.parse_args();base,up=a.base.resolve(),a.up.resolve()
 assert sha256((up/'input.txt').read_bytes()).hexdigest()=='38960804bf1056f6360c6c4ae12b5371019afd606034fc7c2190bc66b1d9c7ab'
 import json
 for k,v in json.loads((here/'pinned.json').read_text()).items():assert sha256((base/k).read_bytes()).hexdigest()==v
 with tempfile.TemporaryDirectory()as td:
  x=Path(td);o=up/'input.txt'
  for n,f in [('gram',base/'gram.cpp'),('table',here/'table.cpp')]:subprocess.run(['c++','-O3','-std=c++17','-I'+str(base),str(f),'-o',str(x/n)],check=True)
  z=subprocess.run([str(x/'gram'),'12','1'],input=o.read_bytes(),capture_output=True,check=True).stdout;assert len(z.splitlines())==165
  v=subprocess.run([str(x/'table'),str(o)],input=z,capture_output=True,check=True);rows=[list(map(int,l.split()))for l in v.stdout.splitlines()]
  assert len(rows)==165 and [r[0]for r in rows]==list(range(165)) and v.stderr==(here/'cells.txt').read_bytes()
  C=defaultdict(list)
  for l in v.stderr.splitlines():
   m,k,s,h,lo,hi=map(int,l.split())
   if h<=7:C[m].append((s,lo,hi))
  B=[(min(t[0]for t in C[m]),max(t[0]for t in C[m]),min(t[1]for t in C[m]),max(t[2]for t in C[m]))for m in range(12,18)]
  assert B==[(36,36,36,40),(36,41,36,45),(36,46,36,51),(37,51,36,55),(39,52,40,59),(42,50,47,61)]
  print('PASS 58 frames, 165 lifts,',len(v.stderr.splitlines()),'star cells; (s_min,s_max,P_min,P_max):',B)
if __name__=='__main__':main()
