"""From the eight published finite charts to every still-open signed family."""
from collections import Counter
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import sys
P=Path(__file__).resolve().parent
Q=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(Q))
import twelve
sys.path.insert(0,str(P))
from nrcanon import canon,decode
from genexact import gen,inv
from symmetry import orbits
IDS=[2,4,5,7,9,10,11,12,13,15,17,18,19,20,22]
def main():
 lines=[r.split()for r in(P/'diagrams.txt').read_text().splitlines()];R=[(c,int(t))for c,t in lines]
 raw=Counter();cx=Counter();total=0
 with TemporaryDirectory()as d:
  work=Path(d);ex=work/'charts';run(['c++','-O3','-std=c++17',str(Q/'twelve.cpp'),'-o',str(ex)],check=True)
  for b,w,T in twelve.orbs(5):
   for m,lab,rows,root in twelve.boards(T,12):
    data=run([ex],input=f'12 5 {m}\n'+lab+'\n'+'\n'.join(rows)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
    nodes,rejected,N,other=map(int,data.pop().split());assert N==len(data) and rejected==other==0;cx.update(data)
    print('chart',b,root,N,flush=True)
  for code,ct in cx.items():raw[canon(code.replace('?','A').replace('G','E'))]+=ct
  assert len(R)==len(raw)==25 and sum(raw.values())==7978 and dict(raw)=={canon(c):ct for c,ct in R}
  X=twelve.masks();go=[i for i,(c,t) in enumerate(R) if twelve.tests([[x*abs(x)for x in r]for r in decode(c)],X)=='open']
  assert go==IDS and sum(R[i][1]for i in go)==6134
  print('front PASS 7978/25/15/6134',flush=True)
  selected=[int(x)for x in sys.argv[2:]] if len(sys.argv)>2 else go;assert set(selected)<=set(go)
  engine=work/'engine';run(['c++','-O3','-std=c++17',str(P/'verify.cpp'),'-o',str(engine)],check=True)
  for i in selected:
   c,t=R[i];g=decode(c);a=work/f'{i}.iv';a.write_text(gen(c))
   sym,n=orbits(g);a.with_suffix('.sym').write_text('\n'.join(str(len(x))+' '+' '.join(map(str,x))for x in sym)+'\n')
   A=[[12*F(p==q)-F(12,11)+F(20,7)*(abs(g[p][q])==2) for q in range(12)]for p in range(12)]
   a.with_suffix('.plus').write_text(' '.join(str(round(x*(1<<36)))for r in inv(A)for x in r))
   pr=run([engine,a],capture_output=True,text=True);print('diagram',i,'weight',t,'symmetries',n,pr.stdout.strip(),pr.stderr.strip(),flush=True)
   assert pr.returncode==0 and pr.stdout.startswith('RESULT 0 ');total+=int(pr.stdout.split()[2])
 print('PASS',selected,total,'nodes',flush=True)
if __name__=='__main__':main()
