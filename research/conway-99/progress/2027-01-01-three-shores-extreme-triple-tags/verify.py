"""Verify from the pinned C++/Python source atlas, using a fresh temporary directory."""
import sys,tempfile,pathlib,subprocess,hashlib,os
from pathlib import Path
H=Path(__file__).resolve().parent
U=(Path(sys.argv[1]) if len(sys.argv)>1 else H.parent/'2027-01-01-three-shores-two-blind-caps').resolve()
def run(a,fi=None,fo=None):
 with open(fi or os.devnull,'rb') as inf,open(fo or os.devnull,'wb') as of:
  return subprocess.run(a,stdin=inf,stdout=of,stderr=subprocess.PIPE,check=True).stderr.decode().strip()
def sig(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def nrows(f):return len(Path(f).read_bytes().splitlines())
G={1:[199813,34409,34335],0:[19742,19742,19742]}
TBL={1:(5642,1529,1856),0:(3270,507,792)}
FR={1:(1845,'47e8ce01190a15ae343da545901e3ba62bf143ce8647ff4a9bd8359ccd040168'),0:(23844,'27564a962af4948392f73eb23821b13cf482bc405062f9d2b017308406c1b92e')}
MARK={1:[1845,1648,1195,12887,1003,124,0],0:[23844,22001,8919,10788,958,333,0]}
with tempfile.TemporaryDirectory() as td:
 os.chdir(td)
 run([sys.executable,'-IB',str(U/'orbits.py')])
 for name,src,args in [('general',U/'general.cpp',[]),('emit',H/'triple-emit.cpp',[]),('mk1',H/'marked.cpp',['-DRCNT=2']),('mk0',H/'marked.cpp',['-DRCNT=3']),('deep',H/'extend.cpp',[])]:
  run(['g++','-O3','-std=c++17',*args,str(src),'-o',name])
 for e in (1,0):
  fname=f'g{e}.rows';c=run(['./general','0','330',str(e)],fo=fname)
  assert c.split()==['e='+str(e),'RANGE','0','330:','415800','19742',*map(str,G[e])]
  s=run([sys.executable,'-IB',str(H/'tables.py'),str(e),str(U)],fo='board')
  assert s.split()[-4:]==[str(e),*map(str,TBL[e])] and nrows('board')==TBL[e][-1]
  q=run(['./emit'],'board','marks')
  assert nrows('marks')==FR[e][0] and sig('marks')==FR[e][1],(e,'row audit',nrows('marks'),sig('marks'),q)
  print('source/marked',e,TBL[e],q,flush=True)
  s=run(['./mk'+str(e)],'marks','graph').split()
  assert s[0]=='END' and list(map(int,s[1:]))==MARK[e] and nrows('graph')==MARK[e][4]
  s=run(['./deep','1500'],'graph','open').split()
  assert s[0]=='END' and list(map(int,s[1:4]))==[MARK[e][4],0,1187 if e else 958] and s[-2:]==['0','0']
  assert Path('open').stat().st_size==0
  print('e,blind,extender:',e,MARK[e],s[1:4],'zero terminal and budget',flush=True)
 print('PASS: at most one triple singleton if e=1, at most two if e=0.')

