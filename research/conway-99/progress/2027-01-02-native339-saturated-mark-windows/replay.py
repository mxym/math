"""Pinned exact 221 certificates and complete integer census. Standard library and C++17."""
from pathlib import Path
import argparse,sys,hashlib,subprocess,tempfile
here=Path(__file__).resolve().parent
src=argparse.ArgumentParser();src.add_argument('source',type=Path);src.add_argument('--multimark',type=Path);src.add_argument('--zeromark',type=Path);src.add_argument('--fork',type=Path);src.add_argument('--progress',type=Path,default=here.parent);args=src.parse_args()
home=args.progress.resolve();zero=(args.zeromark or home/'2027-01-02-native339-zero-mark-windows').resolve();up=(args.multimark or home/'2027-01-02-native339-multimark-windows').resolve()
fork=(args.fork or home/'2027-01-02-native339-five-matched-fork').resolve()
def need(p,h):
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h,p;return b.decode()
def rep(s,a,b):assert s.count(a)==1,a;return s.replace(a,b)
def run(x):subprocess.run(x,check=True)
run([sys.executable,'-IB',str(here/'roles.py'),str(fork)])
prices=sorted(up.glob('p*.json'))+sorted(zero.glob('p*.json'));assert len(prices)==8
with tempfile.TemporaryDirectory() as tmp:
 ws=Path(tmp)
 a=need(up/'verify.py','8e9c9f03e4d46e25d512b6cc18319c90750d7d01a725ab4fd01e6fcc8637a2a9')
 a=rep(a,'here=Path(__file__).resolve().parent',f'here=Path({str(home)!r})')
 a=rep(a,"sorted(here.glob('p*.json'))",str([str(p)for p in prices]))
 a=rep(a,'ob=json.loads(fn.read_text())','fn=Path(fn);ob=json.loads(fn.read_text())')
 a=rep(a,'assert sizes==[36,37,44,34,24,38]','assert sizes[:6]==[36,37,44,34,24,38] and sorted(sizes[6:])==[35,43]')
 (ws/'v.py').write_text(a);run([sys.executable,'-IB',str(ws/'v.py'),str(args.source.resolve()),str(home/'2027-01-01-native236-odd-stock'/'rows.py')])
 a=need(up/'generate.py','bcec475a940ff14eba2fdd31b78e67e18d6a9514b1649ea9cf0d2a530af1af16')
 a=rep(a,'home=here.parent',f'home=Path({str(home)!r})');a=rep(a,"sorted(here.glob('p*.json'))","map(Path,"+str([str(p)for p in prices])+")")
 (ws/'g.py').write_text(a);run([sys.executable,'-IB',str(ws/'g.py'),str(ws/'coeff.inc')])
 a=need(up/'sweep.cpp','794d2007f5629c31a22a9cc37367d4f4e37085c4bb6bdaa257dac6425941424d')
 a=rep(a,'any=true;flags++;',(here/'cut.inc').read_text()+'\n       any=true;flags++;')
 (ws/'s.cpp').write_text(a);run(['g++','-std=c++17','-O3',str(ws/'s.cpp'),'-o',str(ws/'s')])
 old=[712,710,707,704,702,699,697,694,692];ans=[]
 for f,first in enumerate(old):
  cs=subprocess.run([str(ws/'s'),str(f),str(first),str(first+10)],text=True,capture_output=True,check=True)
  ss=cs.stdout.strip().splitlines();assert len(ss)==1;vals=list(map(int,ss[0].split()[1:]));assert vals[0]==f
  z=cs.stderr.strip().splitlines()
  for n,line in enumerate(z,first):assert line.startswith(f'check {f} {n} ')and line.endswith(' retained:0')
  assert first+len(z)==vals[1];ans.append(vals[1]);print(cs.stderr+cs.stdout,end='',flush=True)
 assert ans==[713,711,708,705,702,700,697,695,693]
 print('RESULT',ans,flush=True)
