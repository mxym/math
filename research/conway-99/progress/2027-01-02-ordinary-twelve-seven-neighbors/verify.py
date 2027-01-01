"""Zhang, Yongxian. No eight-occupant ray incident to a twelve-occupant ray."""
import sys,argparse,subprocess,tempfile,json
from hashlib import sha256
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here));from columns import price
def main():
 if not __debug__:raise RuntimeError('do not disable assertions')
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,default=here.parent/'2027-01-02-ordinary-twelve-endpoint');a.add_argument('--up',type=Path,default=here.parent/'2027-01-02-ordinary-twelve-endpoint-seventeen');a=a.parse_args();up=a.up.resolve();base=a.base.resolve();expected=json.loads((here/'pinned.json').read_text())
 for name,d in expected.items():assert sha256(((base if name in ('gram.cpp','keyledger.inc')else up)/name).read_bytes()).hexdigest()==d
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);fp=(up/'input.txt').read_bytes();(t/'base.in').write_bytes(fp)
  for k,f in [('gram',base/'gram.cpp'),('tag',here/'tag.cpp')]:subprocess.run(['c++','-std=c++17','-O3','-I'+str(base),str(f),'-o',str(t/k)],check=True)
  with(t/'base.mats').open('wb')as o:subprocess.run([str(t/'gram'),'12','1'],input=fp,stdout=o,stderr=subprocess.PIPE,check=True)
  gm=(t/'base.mats').read_bytes();assert len(gm.splitlines())==165
  with(t/'tag.lines').open('wb')as o:r=subprocess.run([str(t/'tag'),str(t/'base.in')],input=gm,stdout=o,stderr=subprocess.PIPE,check=True);assert r.stderr.splitlines()[0]==b'tagged8 cases 93'
  r=subprocess.run([sys.executable,'-IBu',str(up/'orbits.py'),str(t/'base'),str(t/'tag.lines')],capture_output=True,text=True,check=True)
  assert r.stderr.strip()=='raw 93 match 435 eligible 83 exact classes 35';print(r.stderr.strip(),flush=True)
  B=list(map(json.loads,r.stdout.splitlines()));P=list(map(json.loads,(here/'prices.jsonl').read_text().splitlines()));assert len(B)==len(P)==35;n=0;nt=0;lo=10**9
  for i,((p,s,g,m),(k,y))in enumerate(zip(B,P)):
   assert i==k;count,gap=price(s,g,p,y);n+=count;nt+=len(y);lo=min(lo,gap)
  print('PASS: 12-edge cannot meet load eight or more; 84-key columns',n,'coefficient count',nt,'minimum strict gap',lo)
if __name__=='__main__':main()
