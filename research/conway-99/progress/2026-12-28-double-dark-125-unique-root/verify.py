from pathlib import Path
import runpy,subprocess,tempfile,os,json,hashlib,argparse
D=Path(__file__).resolve().parent
def main():
 C=runpy.run_path(str(D/'census.py'));T=runpy.run_path(str(D/'tail.py'));p=argparse.ArgumentParser();p.add_argument('--native',type=Path,default=C['N']);p.add_argument('--prior',type=Path,default=C['P']);a=p.parse_args()
 G,charts=C['run'](a.native,a.prior);prices=json.loads((D/'prices.json').read_text());seen=set();ncol=0;gap=None;hist=[]
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);C['write'](G,charts,t);exe=t/'glue';subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(D/'glue.cpp'),'-o',str(exe)],check=True)
  for f in sorted(t.glob('*.in')):
   with f.open()as inp:res=subprocess.run([str(exe)],stdin=inp,stdout=subprocess.PIPE,check=True,text=True).stdout
   lines=res.splitlines(keepends=True);last=lines.pop().split();assert last[0]=='TOTAL';z=list(map(int,last[1:]));assert len(z)==5 and z[3]-z[4]==len(lines);hist.append(z);print(f.stem,'tested/alias leaves/nodes/complete/covered:',z,flush=True)
   for l in lines:
    assert l.startswith('G ');key=hashlib.sha256(l.encode()).hexdigest();assert key not in seen;seen.add(key);n,g=T['check'](l,prices[key],G);ncol+=n;gap=min(g,gap or g)
 assert hist==[[2592,2592,2592,0,0],[1152,4096,4096,32,0],[5856,8800,10096,1248,1248],[4608,4608,4608,0,0]] and len(prices)==len(seen)==32 and seen==set(prices)and gap>=1
 print('PASS all-rank double-occupied product-one: two actual 125 fields pay at most one original edge; 14208 paired charts;',ncol,'integer-priced possible exterior columns; minimum gap',gap)
if __name__=='__main__':main()
