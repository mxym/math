from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
import os,sys
if not __debug__:raise RuntimeError('enable assertions')
P=Path(__file__).resolve().parent
Q=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2027-01-01-fano-coedge-square-pair'
S=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else P.parent/'2027-01-01-fano-coedge-four'
def sha(p):
 h=sha256()
 with p.open('rb')as f:
  while w:=f.read(1<<20):h.update(w)
 return h.hexdigest()
for n,s in [('generate.py','50fe61a91146d39506a6999338027fb0eeacd773a0d06a7b9352deb59269556c'),('support.cpp','2382a7cfadd73ed36d64354da04411717253778b068ca3decdddd1d184cd912d'),('orbit.cpp','c971b48ef09a425dc2f9ce03c110041f924b6c2a7114455be83a437f7821f221'),('stars.cpp','ff975e19a7e25b6930e3f84aef73ad68c6d2517d9582488dfb6e9b2e7fb68a67')]:assert sha(Q/n)==s
assert sha(S/'boards.py')=='6138bb17de5838ab2411789161a7211736f1a0cf891060764985446354e4b16d'
with TemporaryDirectory()as ws:
 w=Path(ws);run([sys.executable,'-IBu',str(Q/'generate.py'),'1',str(S)],cwd=w,check=True)
 assert sha(w/'host1.dat')=='106cc210ab55315f5ae9041afc2a09bbcbf134566c89819987032b02725414fc'
 for b in ('support','orbit','stars'):run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(Q/(b+'.cpp')),'-o',str(w/b)],check=True)
 def stage(b,args,out):
  with(w/out).open('w')as o,(w/(b+'.log')).open('w')as e:run([str(w/b),*map(str,args)],cwd=w,stdout=o,stderr=e,check=True)
  line=(w/(b+'.log')).read_text().splitlines()[-1];hashval=sha(w/out);print(b,line,hashval,flush=True);return line,hashval
 assert stage('support',(1,100000,2862),'complete1.rows')==('finished 1 2862 2862 0 0','64233bcf7be7a7284befc9818f770bc20fe549b6bef60a99ba77cfc06f767671')
 assert stage('orbit',(1,),'orbits1.rows')==('DONE 848106 101773 2862 0','a76bcd7fb1d36d8c6b25e3c7fef60d85b21823fe407dc54fa0120ce1f5b4c5e9')
 line=stage('stars',(1,0,101773),'decks')
 assert line==('DONE 101773 29359 19140 53274 0 0 2853741 5692 5692 wings 0 complete 0','e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855') and not(w/'decks').stat().st_size
 print('PASS: all true Fano pencils on a physical edge have size at most two.')
