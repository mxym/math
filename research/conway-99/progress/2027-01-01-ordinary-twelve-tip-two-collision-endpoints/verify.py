from pathlib import Path
import argparse,collections,hashlib,os,subprocess,sys,tempfile
from types import SimpleNamespace
import runpy
D=Path(__file__).resolve().parent;tm=runpy.run_path(str(D/'types.py'))
# Exact scale and all eight near-extremal load spectra. Entries list number of hosts actually written (including kept labeling).
def run(t):
 t=Path(t).resolve();t.mkdir(parents=True,exist_ok=True)
 for f in ('pop','pack'):
  subprocess.run(['g++','-O3','-std=c++17',str(D/(f+'.cpp')),'-o',str(t/f)],check=True)
 allhosts=allnodes=0;checks=[]
 for m,s,P,O in ((22,35,120,18),(22,35,121,18),(23,37,123,22),(23,37,124,22),(23,37,125,22)):
  for hh in tm['okhist'](m,s,P):
   key=f'cases-{m}-{s}-{P}-'+''.join(str(v)+'_' for v in hh)
   pref=t/key;Ts=list(tm['histT'](m,s,hh,O))
   st=''.join(' '.join(map(str,(i,e,g,a,b,c,h[0],h[1],h[3],h[4])))+'\n'for i,(e,g,a,b,c,h)in enumerate(Ts));pref.with_suffix('.typ').write_text(st)
   with pref.with_suffix('.pop').open('w')as fp:
    pn=subprocess.run([str(t/'pop'),*map(str,(m,s,O,hh[0],hh[1],hh[3],hh[4]))],text=True,input=st,stdout=fp,stderr=subprocess.PIPE,check=True)
   with pref.with_suffix('.hosts').open('w')as fw:
    subprocess.run([sys.executable,'-IBu',str(D/'hosts.py'),str(pref)],stdout=fw,check=True)
   z=sum(l.startswith('H ')for l in open(pref.with_suffix('.hosts')))
   with pref.with_suffix('.hosts').open()as fr:
    r=subprocess.run([str(t/'pack'),str(m),str(s),*map(str,hh)],stdin=fr,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True)
   q=r.stderr.strip().split();assert q[0]=='hosts'and int(q[1])==z and q[2:4]==['exact','nodes']and q[5:]==['survivors','0']and not r.stdout
   checks.append((m,P,hh,z));allhosts+=z;allnodes+=int(q[4]);print(m,s,P,hh,'types',len(Ts),pn.stderr.strip().splitlines()[0],r.stderr.strip(),flush=True)
 assert len(checks)==8 and sum(row[-1]for row in checks)==4759 and allhosts==4759 and allnodes==27476
 print('PASS: 22/35 P>=122; 23/37 P>=126.',flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--workdir');a=ap.parse_args()
 if a.workdir:run(a.workdir)
 else:
  with tempfile.TemporaryDirectory()as tmp:run(tmp)
