"""Zhang, Yongxian. The four E=0 no-125 rows, with or without an ordinary Fano."""
import hashlib,json,sys,base64,gzip
from pathlib import Path
from math import ceil,floor
from fractions import Fraction as F
def check_scalar(R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q):
 S=8*ar['G018']/2-28294*o-(7*ar['G014']+7*ar['G020']+ar['G024'])/4-ar['G333']-ar['G335']/2+D+ar['G026']/4+ar['G337']/2
 rhs=-25365*o+9*D-196*N-49*E-56*L-3*U+g+49*C-49*I-49*Q-12*(ar['G222']-2*L)-3*ar['G228']+ar['G020']/2+ar['G333']
 assert {'Hzero','Q0ledger','abs18','absT'}<=eq
 assert len(S)==221 and S-rhs==-588*K['Hzero']+49*K['Q0ledger']+9*K['abs18']+K['absT']
 print('PASS exact neutral 022 phase inventory, all 221 coordinates, four signed zero rows')
def pull(file,h):
 s=file.read_bytes()
 for x in (s,s+b'\n'):
  if hashlib.sha256(x).hexdigest()==h:return x
 raise ValueError(str(file))
def table(phase,prev,pricefile):
 ns={'__name__':'p0'};exec(compile(pull(phase,'2053de83cbe6417a21587d3c98060fd6c678312b94bcc9166778fe8582e97798'),'p0','exec'),ns)
 co=json.loads(pull(prev,'bae931b389626b2072ab5270db333a66ca4d1cb457b03da7132ec10ea0483c01'))
 cut={}
 di={'physicalW','truepay','121all'};de={'ALLU','Nfield','Dfield','LF','Edata','rawC','noI','noH','noQ','CGt1','saturated'}
 for tag,x in co.items():
  rec=json.loads(gzip.decompress(base64.b64decode(x)));pr={'k':F(rec['v'])}
  for t,keep in [('i',di),('e',de)]:
   for k,c in rec[t]:
    if k in keep:pr[k]=F(c)
  cut[tag]=pr
 # Use exactly the published three 221-axis prices; require their numerical coefficients.
 pz=[]
 for t,rec in json.loads(pricefile.read_text()).items():
  d,l=map(int,t.split(','));e=dict((k,F(v))for k,v in rec['e']);i=dict((k,F(v))for k,v in rec['i'])
  pz.append((d,l,-F(rec['v']),e,i))
 assert len(pz)==3
 def cap(n,d,l,u):
  return min(floor(b-e['N']*(n-2)-e['D']*(d-d0)-e['L']*(l-l0)+2*e['E']-i.get('truepay',0)*(u-n))for d0,l0,b,e,i in pz)
 def fm(d):return max(0,*[ceil(F(a*d-b,c))for a,b,c in [(1184,377048,1045),(160,51016,137),(632,212716,411),(1864,646772,1027),(116,45801,19)]])
 def cd(a,b):return -((-a)//b)
 def payer(d,l):
  dk=max(0,cd(120000000*d+105000000*l-46900592004,83289468))
  a=[[(23210148,81789852,46456262496),(14389476,90610524,46359339624)],[(22708884,82291116,46490019276),(16143900,88856100,46417898232)]]
  lt=min(max(0,*[cd(120000000*(d-2)+(x+y)*l-B,y)for x,y,B in t])for t in a)
  return dk,lt
 def ok(n,d,l):
  dk,lt=payer(d,l);vec=[]
  # Since the published lower D is >=366 for n>=2, there is at most one lit native.
  for j in range(1+(n>0)):
   if (n>j and dk>l) or (j and lt>l):continue
   charge=lambda p:p+(3 if p>=3 else 0)
   vec.append(n+(n-j)*charge(dk)+j*charge(lt))
  if not vec:return False
  u=min(vec)
  if l*fm(d)>cap(n,d,l,u):return False
  if ns['val'](ns['spec']['g'],ns['base'](n,d,0,l,0,u,2772))>2772:return False
  if ns['boundV'](n,d,l,0,u,2772,0)<0:return False
  if (n,d,l)in [(2,369,0),(3,379,0)]:
   c=ns['scan_l'](n,d,l,0,0)
   assert len(c)==(1 if n==2 else 10)
   assert not any(ns['boolcheck'](cut,n,d,l,0,*m)for m in c)
   return False
  return True
 expected=[[(350,432),(351,432),(353,432),(355,432),(359,432),(363,432),(369,431),(377,422),(388,417)],[(360,390),(362,390),(364,390),(366,390),(370,390),(377,389),(385,389),None,None],[(370,390),(372,390),(375,390),(378,390),(382,390),None,None,None,None],[(380,390),(382,390),(386,390),None,None,None,None,None,None]]
 for n,ls in enumerate(expected):
  for l,want in enumerate(ls):
   live=[d for d in range([347,356,366,376][n],433) if ok(n,d,l)]
   assert live==(list(range(want[0],want[1]+1)) if want else []),(n,l,live)
  print('PASS',n,ls)
 assert fm(390)==84 and payer(390,3)[0]==3 and cap(3,390,3,15)==251
 print('PASS complete E=0 table; N=3,L=3 final D=390: 252 distinct axes, at most 251')
if __name__=='__main__':
 root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
 stock=Path(sys.argv[2]) if len(sys.argv)>2 else root/'2026-12-27-rank38-physical-022-stock'
 enc=Path(sys.argv[3]) if len(sys.argv)>3 else root/'2026-12-26-rank38-N4-D387-L4-phase'/'certificates.b64.json'
 xx={'__name__':'s0'};exec(compile((stock/'verify.py').read_bytes(),'s0','exec'),xx)
 data=xx['inputs'](root)
 xx['stock'](*data,json.loads((stock/'prices.json').read_text()));check_scalar(*data)
 table(root/'2026-12-26-rank38-global-phase-four-layers'/'verify.py',enc,stock/'prices.json')
