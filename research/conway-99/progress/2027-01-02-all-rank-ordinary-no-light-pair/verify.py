"""Rebuild the inclusive full real domain. All inputs are data-free upstream programs."""
from pathlib import Path
import argparse,json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from front import front,sha
from realcheck import main
H=Path(__file__).resolve().parent
def cli():
 assert __debug__, "replay checks must not be disabled"
 p=argparse.ArgumentParser()
 for name,slug in [('cap','ordinary-near-cap-split'),('private','ordinary-near-private-site'),('one','ordinary-near-no-single-private')]:
  p.add_argument('--'+name,type=Path,default=H.parent/('2027-01-02-'+slug))
 p.add_argument('--workdir',type=Path,required=True)
 p.add_argument('--phase',choices=['full','front','prepare','part','aggregate'],default='full')
 p.add_argument('--part',type=int); a=p.parse_args()
 w=a.workdir.resolve();w.mkdir(parents=True,exist_ok=True)
 cap,pr,one=(j.resolve()for j in (a.cap,a.private,a.one))
 for key,required in json.loads((H/'upstream.json').read_text()).items():
  d={'cap':cap,'pr':pr,'one':one}[key]; assert all(sha(d/n)==h for n,h in required.items())
 if a.phase=='part': assert a.part in range(32)
 if a.phase in ['full','front']:front(w,cap,pr,one)
 if a.phase!='front':main(w,cap,{'aggregate':'summary','full':'all'}.get(a.phase,a.phase),a.part,H/'real.json')
if __name__=='__main__':cli()
