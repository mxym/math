from pathlib import Path
from math import comb
import subprocess,runpy,sys,tempfile,ast,argparse,re
from collections import Counter
D=Path(__file__).resolve().parent
def entrance():
 C,N,nt=runpy.run_path(str(D/'entrance.py'))['cone'](11,4)
 for m,s,expected in [(17,28,(1000,28982,-5,-3,142)),(18,30,(10000,300814,-5,-2,141)),(19,31,(1000,31250,-7,-4,136))]:
  K,terms=ast.literal_eval((D/f'proof114-{m}.txt').read_text());Y=Counter(dict(terms));assert len(terms)==len(Y)
  assert Y['edges']==-Y['O'] and Y['edges']<=0 and Y['uu']<=0
  assert not {a:v for a,v in Y.items()if isinstance(a,str)and v and a not in ('cnt','e','a','b','edges','O','uu')}
  rr=[K*(i>=nt)-sum(Y[q]*w for q,w in col.items())for i,col in enumerate(C)];vt,ve=min(rr[:nt]),min(rr[nt:]);lb=11*Y['cnt']+8*Y['e']+4*m*Y['a']+2*m*Y['b']+Y['edges']*(51-2*m)+3*Y['uu']
  assert(nt,len(C)-nt)==(1213,1262) and(K,lb,vt,ve,len(terms))==expected and all(K*i<lb+11*vt+ve*i for i in range(s+1))
  print('entrance',m,'s>=',s+1,'scale/minima/constant',K,vt,ve,lb,flush=True)
def run(t):
 t=Path(t).resolve();t.mkdir(exist_ok=True,parents=True);entrance()
 for name in ('population','arc','rows'):
  subprocess.run(['g++','-std=c++17','-O3','-fsanitize=undefined,bounds','-fno-sanitize-recover=all',str(D/(name+'.cpp')),'-o',str(t/name)],check=True)
 d=runpy.run_path(str(D/'types.py'));S=[0]*6
 for P in range(127):
  for h in d['hs'](19,32,P):
   assert P>=94 and sum(h)==32 and sum(i*v for i,v in enumerate(h,1))==95 and sum(comb(i,2)*v for i,v in enumerate(h,1))==P
   stem=t/('%d-%d-%d'%(P,h[0],h[-1]));tt=stem.with_suffix('.typ');pp=stem.with_suffix('.pop');cp=stem.with_suffix('.col')
   T=list(d['types'](19,32,h));st=''.join(' '.join(map(str,(i,e,g,a,b,c,z[0],z[1],z[3],0)))+'\n'for i,(e,g,a,b,c,z)in enumerate(T));tt.write_text(st);assert len(T)<900
   with pp.open('w')as o:r=subprocess.run([str(t/'population'),*map(str,(19,32,19,h[0],h[1],h[3],0))],input=st,text=True,stdout=o,stderr=subprocess.PIPE,check=True)
   stat=r.stderr.strip().split();assert stat[0]=='pops'and len(stat)==3;tot,cut=map(int,stat[1:])
   with pp.open()as f,cp.open('w')as o:r=subprocess.run([str(t/'arc'),str(tt)],stdin=f,stdout=o,stderr=subprocess.PIPE,text=True,check=True)
   ii,gg=map(int,re.fullmatch(r'(\d+) -> (\d+)\n',r.stderr).groups());assert ii==cut
   with cp.open()as f:r=subprocess.run([str(t/'rows'),str(tt)],stdin=f,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True)
   ii,remain,nodes,hosts,unknown=map(int,re.fullmatch(r'(\d+) -> (\d+) nodes (\d+) H (\d+) U (\d+)\n',r.stderr).groups());assert ii==gg and remain==hosts==unknown==0 and not r.stdout
   S=[a+b for a,b in zip(S,(1,tot,cut,gg,nodes,hosts))];print(P,h,tot,cut,gg,nodes,0,flush=True)
 assert S==[107, 1293548, 838955, 13046, 91642, 0],S
 print('PASS: 11/4 cap18, full totals',*S,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--workdir');a=ap.parse_args()
 if a.workdir:run(a.workdir)
 else:
  with tempfile.TemporaryDirectory()as td:run(td)
