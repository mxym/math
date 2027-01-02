"""Eight boundary bins swept without a solver. All finite endpoints and original-affine prices are cross-checked."""
import json,runpy,sys
from math import lcm
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
here=Path(__file__).resolve().parent;args=sys.argv[:]
loc=lambda i,x:Path(args[i]) if len(args)>i else here.parent/x
archive=Path(args[1]).resolve();pri=loc(2,'2027-01-02-native042-two-integral-shells')
old=loc(3,'2027-01-02-native042-746-integral');one=loc(4,'2027-01-02-native042-one-sided')
hist=loc(5,'2027-01-02-original137-signed-double-grid');mate=loc(6,'2027-01-02-native339-all-mate-four-loss')
lastdir=loc(7,'2027-01-02-rank38-shell-boundary-749')
assert sha256((pri/'verify.py').read_bytes()).hexdigest()=='029a9fba736195de2c591b4de4dafaacf4f870391eb5f9af1e3634211cbc5704'
assert sha256((lastdir/'last.json').read_bytes()).hexdigest()=='3ffafbbaa9812e2275ad7383d9ddeec6f864c646b2d6d59a4a394bbcef185481'
sys.argv=[str(pri/'verify.py'),str(archive),str(old),str(one),str(hist),str(mate)];up=runpy.run_path(sys.argv[0]);sys.argv=args
w=json.loads((lastdir/'last.json').read_text());a=list(map(F,w['a']));b=F(w['b'])
v=[*up['vs'].values(),up['targets']['H222'],up['targets']['L20']]
up['identity'](b*up['o']-sum((x*y for x,y in zip(a,v)),0*up['o']),w['W'])
forms=json.loads((here/'forms.json').read_text())
pins='one F N U Delta I Q K Z L20'.split()
def lin(u):
 d=lcm(*(x.denominator for x in u));return d,tuple(int(d*x)for x in u)
rows={k:lin([F(z.get(i,0))for i in pins])for k,z in forms.items()}
rows['pairs446']=lin([(F(forms['C446'].get(i,0))-int(i=='Q'))/2 for i in pins])
last=lin([b]+[-x for x in a])
expected={(0,749):(1,1,1,1,1,1),(1,749):(480,6,0,0,0,0),(0,750):(62,5,1,0,0,0),(1,750):(1819,84,20,3,1,0),(0,751):(571,16,0,0,0,0),(1,751):(7775,219,53,15,7,1),(0,752):(3180,112,18,5,3,3),(1,752):(25608,838,175,18,8,5)}
for (f,n),exp in expected.items():
 c,raw,keep,p=up['census'](f,n);ct=[0]*6;live=[]
 for x in p:
  bands=up['passbands'](x,True)
  for z,l in product(*(range(a,b+1)for a,b in (bands['H222'],bands['L20']))):
   y=(1,*x,z,l);ct[0]+=1
   def num(row):return sum(t*b for t,b in zip(y,row[1]))
   if any(num(rows[k])%rows[k][0]for k in ('G333','G339')):continue
   ct[1]+=1
   if num(rows['G333'])<0 or num(last)<0:continue
   ct[2]+=1
   if num(rows['C446'])%rows['C446'][0]:continue
   ct[3]+=1
   if num(rows['pairs446'])%rows['pairs446'][0]:continue
   ct[4]+=1
   neg=[k for k,row in rows.items()if num(row)<0]
   if (f,n)==(1,750):print('last F1/750 cell',y[1:],'negative physical counts',[(u,str(F(num(rows[u]),rows[u][0])))for u in neg])
   if neg:continue
   ct[5]+=1;live.append(y[1:])
 assert tuple(ct)==exp,(f,n,ct,exp)
 if (f,n)==(0,749):assert live==[(0,749,302,90,30,0,430,2,5320)]
 if (f,n)==(1,751):assert live==[(1,751,304,94,30,1,425,5,5326)]
 print('PASS',f,n,c,raw,keep,len(p),ct,flush=True)

