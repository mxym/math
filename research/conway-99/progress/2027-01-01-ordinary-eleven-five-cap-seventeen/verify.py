from pathlib import Path
import subprocess,runpy,sys,tempfile,ast,argparse
from collections import Counter
D=Path(__file__).resolve().parent
def entrance():
 co=runpy.run_path(str(D/'entrance.py'))['cone'];cols,cost,nt=co(11,5);w,v,terms=ast.literal_eval((D/'weights.txt').read_text());Y=Counter(dict(terms))
 assert w>=0 and v>=0 and Y['O']==-w and Y['edges']==w+v
 assert not {q:n for q,n in Y.items()if isinstance(q,str)and n and q not in ('cnt','e','a','b','edges','O')}
 vals=[sum(Y[k]*x for k,x in z.items())for z in cols]
 n,y=min(vals[:nt]),min(vals[nt:]);top=11*Y['cnt']+10*Y['e']+72*Y['a']+36*Y['b']+14*w+31*v
 assert (nt,len(cols)-nt,n,y,top)==(645,1155,-14,-2,-392) and 11*n+31*y>top
 print('entrance: 645 tip/1155 edge columns; -216 > -392, hence s=32.',flush=True)
def run(t):
 t=Path(t).resolve();t.mkdir(exist_ok=True,parents=True);entrance()
 for f in ('population','rows'):
  subprocess.run(['g++','-std=c++17','-O2','-fsanitize=undefined,bounds','-fno-sanitize-recover=all',str(D/(f+'.cpp')),'-o',str(t/f)],check=True)
 d=runpy.run_path(str(D/'types.py'));S=[0]*6
 for P in range(84,103):
  for h in d['hs'](18,32,P):
   stem=t/('%d-%d-%d'%(P,h[0],h[-1]));tt=stem.with_suffix('.typ');pp=stem.with_suffix('.pop')
   T=list(d['types'](18,32,h));st=''.join(' '.join(map(str,(i,e,g,a,b,c,z[0],z[1],z[3],0)))+'\n'for i,(e,g,a,b,c,z)in enumerate(T));tt.write_text(st)
   assert len(T)<900
   with pp.open('w')as o:
    r=subprocess.run([str(t/'population'),*map(str,(18,32,18,h[0],h[1],h[3],0))],input=st,text=True,stdout=o,stderr=subprocess.PIPE,check=True)
   stat=r.stderr.strip().split();assert stat[0]=='pops'and len(stat)==3;tot,cut=map(int,stat[1:])
   with pp.open()as f:
    r=subprocess.run([str(t/'rows'),str(tt)],stdin=f,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True)
   n,p,nodes,hosts,unk=map(int,r.stderr.split());assert n==cut and hosts==unk==0 and not r.stdout
   print(P,h,'pop',tot,cut,'arc',p,'nodes',nodes,'hosts',hosts,flush=True)
   S=[a+b for a,b in zip(S,(1,tot,cut,p,nodes,hosts))]
 assert S==[93,28817,28778,4453,259707,0],S
 print('PASS: 93 spectra; 28817 -> 28778 -> 4453 -> 0, cap 17.',flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--workdir');args=ap.parse_args()
 if args.workdir:run(args.workdir)
 else:
  with tempfile.TemporaryDirectory()as td:run(td)
