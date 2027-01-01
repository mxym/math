"""Zhang, Yongxian. Six additional lines are impossible at a twelve-edge end."""
import sys,argparse,subprocess,tempfile,json
from hashlib import sha256
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here));from columns import price
def main():
 if not __debug__:raise RuntimeError('do not disable assertions')
 p=argparse.ArgumentParser();p.add_argument('--up',type=Path,default=here.parent/'2027-01-02-ordinary-twelve-endpoint');q=p.parse_args()
 expected=json.loads((here/'pinned.json').read_text());up=q.up.resolve()
 for name,d in expected.items():assert sha256((up/name).read_bytes()).hexdigest()==d
 fp=(here/'input.txt').read_bytes();ck=sha256(fp).hexdigest()
 assert ck in (up/'verify.py').read_text() and len(fp.splitlines())==58
 with tempfile.TemporaryDirectory()as tmp:
  t=Path(tmp);(t/'base.in').write_bytes(fp)
  for k,f in [('gram',up/'gram.cpp'),('six',here/'six.cpp')]:subprocess.run(['c++','-std=c++17','-O3','-I'+str(up),str(f),'-o',str(t/k)],check=True)
  with(t/'base.mats').open('wb')as o:r=subprocess.run([str(t/'gram'),'12','1'],input=fp,stdout=o,stderr=subprocess.PIPE,check=True)
  gm=(t/'base.mats').read_bytes();assert len(gm.splitlines())==165
  with(t/'six.lines').open('wb')as o:r=subprocess.run([str(t/'six'),str(t/'base.in')],input=gm,stdout=o,stderr=subprocess.PIPE,check=True);assert r.stderr.splitlines()[0]==b'size6 cases 940'
  print('58 base incidence tables / 165 Gram matrices / 940 six-addition configurations',flush=True)
  r=subprocess.run([sys.executable,'-IBu',str(here/'orbits.py'),str(t/'base'),str(t/'six.lines')],capture_output=True,text=True,check=True)
  assert r.stderr.strip()=='raw 940 match 7400 eligible 113 exact classes 60'
  print(r.stderr.strip(),flush=True)
  B=list(map(json.loads,r.stdout.splitlines()));n=0;edges=0;gap=10**9;tot=0
  prices=[v for p in sorted(here.glob('prices_*.jsonl'))for v in map(json.loads,p.read_text().splitlines())];assert len(prices)==len(B)==60
  for j,((pi,s,g,mul),(k,y))in enumerate(zip(B,prices)):
   assert k==j;c,h=price(s,g,pi,y);n+=c;edges+=len(y);gap=min(gap,h);tot+=mul
  assert tot==113
  print('PASS sixty exact systems: admissible columns',n,'nonzero integer multipliers',edges,'minimum strict margin',gap,'; both endpoint loads at most seventeen.',flush=True)
if __name__=='__main__':main()

