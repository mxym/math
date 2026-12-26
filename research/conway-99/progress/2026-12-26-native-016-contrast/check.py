from pathlib import Path
import json,sys
from fractions import Fraction as F
from math import comb
from importlib.util import module_from_spec,spec_from_file_location
s=spec_from_file_location("atlas",Path(__file__).with_name("atlas.py"));m=module_from_spec(s);s.loader.exec_module(m)
def cone(data,base,domain):
 R,K,ar,D,N,a,b,x,vs,L,o=m.replay(data,base,None)
 R1,K1,_,_=m.cone(data,base,'T');R.update(R1);K.update(K1)
 S=ar['C123']-99*o;E=693*R['atom770'];C=ar['C028']/2;U=C-6*S+E
 B=ar['G337'];J=ar['C222'];z=vs['b',2]
 R.update({'SS':S,'UU':U,'Duser432':432*o-D,'Etr':S-E,'N0428':C-z,
   'nativeDoublePayment':U+S-z})
 K['all-angle6']=b[6];K['no-T-angle3']=b[3]
 if 'N' in domain:
  K['N0']=N;K.update({'no-a'+str(i):w for i,w in a.items()});K.update({'no-x'+str(i):w for i,w in x.items()})
  K.update({'no-box'+str(k):w for k,w in vs.items()if isinstance(k[0],tuple)})
 if 'S' in domain:K['S0']=S
 if 'B' in domain:K['B0']=B
 if 'J' in domain:K['J0']=J
 tr=256*D+sum(2*k*k*w for k,w in b.items())
 tlist=(12,18,26,36,45,55,64,80,100,120,132,140,148,156,164,172,180,188,196,204,212,220,228,236,244,252,260,276,300,330,360,400,450,500)
 for i,v in enumerate((z/21,(2*z-F(175,12)*(S+E))/19)):
  for t in tlist:
   R[f'clr/{i}/{t}']=tr-32*t*D+44*t*t*o-(14-t)**2*v
 return R,K,{'z':z,'B':B,'D':D,'N':N,'L':L[24],'zmax':2000*o-z},o
def target(rows,form):return sum((F(k)*rows[key] for key,k in form.items()),next(iter(rows.values()))*0)
def audit():
 gains=[]
 for n in range(1,44):
  h,r=divmod(16*n,99)
  o=max(0,(99*h*h+(2*h+1)*r-(14*n+2*n*n)+3)//4,(32*n-comb(n,2)-442+5)//6)
  assert o or n<=19
  assert 12*(n-1)*(n-19)<=175*o
 assert (26-1)*(26-19)==175
def run():
 audit()
 for arg in sys.argv[3:]:
  c=json.loads(Path(arg).read_text());R,K,v,o=cone(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),c['domain'])
  vec=F(c['value'])*o
  for t,k,w in c['rows']:
   w=F(w);assert (t=='i' and w>=0)or t=='e';vec+=w*(R if t=='i'else K)[k]
  assert list(vec)==list(target(v,c['form'])) and len(vec)==221
  print('PASS',c['domain'],c['form'],c['value'],'rows',len(c['rows']))
if __name__=='__main__':run()
