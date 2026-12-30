"""From-source stage 405 for the true two-positive ten-odd-square case."""
from pathlib import Path
from itertools import islice
import sys,shutil,json,hashlib,tempfile,subprocess,os
HERE=Path(__file__).resolve().parent
assert len(sys.argv)==2,'check.py path-to-33-site-source'
src=Path(sys.argv[1]).resolve();files=json.loads((HERE/'manifest.json').read_text())['sources']
for k,h in files.items():assert hashlib.sha256((src/k).read_bytes()).hexdigest()==h,k
sys.path.insert(0,str(src));import replay as base
P=next(islice(base.parents(2),405,406))
with tempfile.TemporaryDirectory()as t:
 d=Path(t);ss=d/'src';ss.mkdir()
 for k in files:shutil.copyfile(src/k,ss/k)
 for k in ['wing.inc','ifix.inc','ipleaf.inc','iall.inc','fromword.cc']:shutil.copyfile(HERE/k,ss/k)
 for f,o in [('third','third'),('roster','roster'),('ocorr4','ocorr4'),('fromword','wings')]:
  subprocess.run(['g++','-O3','-std=c++17',str(ss/(f+'.cc')),'-o',str(d/o)],check=True)
 p=d/'solver';p.write_text('#!'+sys.executable+'\n'+(HERE/'driver.py').read_text());p.chmod(0o755)
 assert base.run(d,405,P,True)==(4568,0,0)
