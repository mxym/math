from fractions import Fraction as F
from pathlib import Path
from math import ceil
import runpy,sys,json
P=Path(__file__).resolve().parent;src=Path(sys.argv[1])if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py';sys.argv=[str(src)]+sys.argv[2:];e=runpy.run_path(str(src))
r,k,o,N,T,J,S,E,U,put=[e[t]for t in ('r','k','o','N','T','J','S','E','U','put')]
for label,goal,count,cut in [('T',T,161,59071),('N',N,174,2429),('hiN',-N,176,-2497)]:
 z=json.loads((P/('raw-'+label+'.json')).read_bytes());assert(z['allow'],z['goal'])==('kw',label);lo=F(z['floor']);y=lo*o;seen=set()
 for t,key,m in z['terms']:
  assert(t,key)not in seen;seen.add((t,key));w=F(m);assert w and(t=='e'or(t=='i'and w>0))
  if key=='fixJ':assert t=='e';v=J-17*o
  elif key=='exactS':assert t=='e';v=S-5*o
  elif key=='exactE':assert t=='e';v=E
  elif key=='nativeEP':assert t=='i';v=S-E
  elif key.startswith('tg/'):assert t=='i';b=int(key.split('/')[1]);v=U-(2*b+1)*N+b*(b+1)*o
  elif key.startswith('scheme/'):
   _,v0,dim,h=key.split('/');assert t=='i'and int(dim)==30;v=put(int(v0),int(h),int(dim))
  elif key=='atleast14':assert t=='i';v=J-14*o
  else:v=(k if t=='e'else r)[key]
  y+=w*v
 assert len(y)==221 and y==goal and len(seen)==count and ceil(lo)==cut
 print('PASS',label,cut,len(seen),'original-coordinate terms;',lo)
 
