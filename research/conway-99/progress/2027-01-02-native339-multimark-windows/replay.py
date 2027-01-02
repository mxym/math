from pathlib import Path
import subprocess,sys,tempfile,hashlib
here=Path(__file__).resolve().parent
def do(cmd):return subprocess.run(cmd,cwd=here,check=True,text=True,capture_output=True)
def main():
 q=do([sys.executable,'-IB',str(here/'verify.py'),str(Path(sys.argv[1]).resolve())])
 print(q.stdout,end='',flush=True)
 prev=[711,709,706,703,701,698,696,693,691];want=[712,710,707,704,701,699,697,694,691]
 with tempfile.TemporaryDirectory()as name:
  wd=Path(name);f=wd/'sweep.cpp';f.write_bytes((here/'sweep.cpp').read_bytes())
  # coefficients are regenerated from exact immutable sources; generated include need not be distributed.
  do([sys.executable,'-IB',str(here/'generate.py'),str(wd/'coeff.inc')]);out=wd/'sweep'
  do(['g++','-std=c++17','-O3',str(f),'-o',str(out)])
  gc=wd/'graph';do(['g++','-std=c++17','-O3',str(here/'graph.cpp'),'-o',str(gc)])
  t=do([str(gc)]);assert t.stdout.splitlines()==['4 0 6','5 0 9','6 0 13','7 0 18'];print(t.stdout,end='',flush=True)
  for fno,(a,b)in enumerate(zip(prev,want)):
   z=do([str(out),str(fno),str(a),str(b+1)]);ss=z.stdout.splitlines();ex=z.stderr.splitlines()
   assert len(ss)==1 and ss[0].startswith('cell %d %d '%(fno,b)),ss
   assert len(ex)==b-a
   for n,t in enumerate(ex,a):assert t.startswith('check %d %d '%(fno,n))and t.endswith(' retained:0')
   print(z.stderr+z.stdout,end='',flush=True)
 print('PASS',want)
if __name__=='__main__':main()

