from pathlib import Path
from math import comb
import json,subprocess,sys,tempfile,shutil
if not __debug__:raise RuntimeError('assertions required')
p=Path(__file__).resolve().parent
def tau(n,k):
 q,r=divmod(n,k);return k*comb(q,2)+r*q
with tempfile.TemporaryDirectory()as tmp:
 d=Path(tmp)
 for fn in ('geometry.py','survey.py','tiers.py','fibres.py'):shutil.copyfile(p/fn,d/fn)
 for fn in ('tiers.py','fibres.py'):subprocess.run([sys.executable,'-IBu',d/fn],check=True)
 res=json.loads((d/'reanchor.json').read_text())
 assert sorted(n for n,s,rs in res)==[6]*11+[7]*4
 pure=[];branch=[]
 for F in range(56):
  q=(18*tau(F,5)-F*(36-F)+26)//27
  k6=min((rr[str(F)][0]for n,s,rr in res if n==6 and str(F)in rr),default=100000)
  k7=min((rr[str(F)][0]for n,s,rr in res if n==7 and str(F)in rr),default=100000)
  t=max(0,tau(F,10),min(q,k6,k7))
  b=max(1,t,(399873-13104*F+1800)//1801)
  pure.append(t);branch.append(b)
  print(F,'Fanos: clique<=5 / =6 / >=7:',q,k6,k7,'physical lower',t,'second entry',b)
 assert min(branch)>=31
 print('PASS physical lower stock:',pure)
 print('PASS second entry, all F=0..55 and all seed fibres: T >=', min(branch))
