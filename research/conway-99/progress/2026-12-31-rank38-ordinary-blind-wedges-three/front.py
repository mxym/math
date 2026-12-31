from pathlib import Path
from hashlib import sha256
import subprocess as sp,sys,argparse
sys.path.insert(0,str(Path(__file__).resolve().parent))
from phases import hub,valid
me=Path(__file__).resolve().parent
def h(p):return sha256(Path(p).read_bytes()).hexdigest()
def domainhash(p,n):
 a=sorted(Path(p).read_bytes().splitlines());assert len(a)==len(set(a))==n;return sha256(b"\n".join(a)+b"\n").hexdigest()
def run(*args,**kw):return sp.run(list(map(str,args)),check=True,**kw)
def make(n,target=None):run('g++','-std=c++17','-O3',me/(n+'.cpp'),'-o',target or n)
def build():
 make('blind');make('front');run(sys.executable,'-IB',me/'decks.py')
 with open('raw','w')as f:run('./blind',input='7 28 96 1 1 1 2 2\n',text=True,stdout=f)
 assert sum(1 for _ in open('raw'))==17394
 run(sys.executable,'-IB',me/'can.py','h','raw','blindh7.can')
 assert h('blindh7.can')=='348e8aa7bb8b362a83cb1690d1c5f109e81b215593b00903926244e51a0c919f'
 with open('blindh7.can')as f,open('front.log','w')as s:run('./front','h',0,1414,'shell',0,stdin=f,stdout=s)
 assert [int(l.split()[0])for l in open('front.log')]==list(range(1414))
 assert domainhash('shell',141133)=='a760056a0539062745fc71700e3922183ce06ffb37d414b668c21591d988a1e5'
def emit(shell='shell',base='blindh7.can',output='hub-seat-t0.in'):
 P=[list(map(int,l.split()))for l in open(base)]
 phases={i:[(k,a)for k,a in enumerate(hub(p))if valid(a)] for i,p in enumerate(P)}
 with open(output,'w')as w:
  for l in open(shell):
   r=list(map(int,l.split()));j,t,*v=r;assert t==0
   for k,a in phases[j]: print(j,t,k,*a,*v,file=w)
 assert domainhash(output,129945)=='9b82f16c14ddc37b637453345ff13bca45c6c41fd584644ef8db3b6f570ee812'
if __name__=='__main__':build();emit();print('PASS 17,394 -> 1,414 -> 141,133 -> 129,945 literal phases',flush=True)
