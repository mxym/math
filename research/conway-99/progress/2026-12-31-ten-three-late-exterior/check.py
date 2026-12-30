"""Independent all-domain replay for additional three-positive parents, validated by exact SHA of the 34-site parent checker and its source."""
from pathlib import Path
import shutil,hashlib,sys,os,importlib.util, tempfile,json
from itertools import islice
M=json.loads((Path(__file__).with_name('manifest.json')).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 args=sys.argv[1:]
 if args and Path(args[0]).is_dir():d0=Path(args.pop(0)).resolve()
 else:
  found=[p.parent for p in Path(__file__).resolve().parent.parent.glob('*/replay.py')if sha(p)==M['sources']['replay.py']]
  if len(found)!=1:raise SystemExit('Pass the directory containing the original matched-negative-doubles checker sources.')
  d0=found[0]
 for f,h in M['sources'].items():assert sha(d0/f)==h,(f,'wrong source snapshot')
 sys.path.insert(0,str(d0)); import replay as base
 targets=list(map(int,args))or list(map(int,M['targets']))
 if not set(targets)<=set(map(int,M['targets'])):raise SystemExit('Uncertified target')
 P={j:r for j,r in enumerate(islice(base.parents(3),max(targets)+1))if j in targets}
 with tempfile.TemporaryDirectory() as t:
  td=Path(t); src=td/'src';src.mkdir()
  for f in M['sources']:shutil.copy2(d0/f,src/f)
  for f,h in M['local'].items():
   p=Path(__file__).resolve().parent/f;assert sha(p)==h;shutil.copy2(p,src/f)
  base.HERE=src; base.build(td);total=0
  for j in targets:
   c,live,budget=base.run(td,j,P[j],True);assert (c,live,budget)==(M['targets'][str(j)],0,0);total+=c
  print('ALL',targets,total,'zero open or budget',flush=True)
if __name__=='__main__':main()
