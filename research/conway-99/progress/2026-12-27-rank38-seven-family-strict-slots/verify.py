"""Pure Python. See README for input paths and hashes."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import sys,runpy,hashlib,json,base64,gzip
import os
path=Path(__file__).resolve().parent
s,base,contrast,three,stock=map(Path,sys.argv[1:6]);dist=s.read_bytes();basis=base.read_bytes()
for p,h in [(contrast,'d553e3fd5144c7afa1c54431e790ccc667c0f1f4b38199d5e3717fdde8e508cd'),(three,'4911e95c6338ec7c9c9ae8202929199b776c95f94c55a2c387778a32b3d8fb64'),(stock,'20229b035cdf14d8e3d265988a0b49a7ade88faafcbcc31817c00d705a8c8dca')]:
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h
p0=runpy.run_path(str(three)) # verifies kernels and restores the actual named degree/dot tables
R0,K0,ar,D,N,a,b,x,v,L,o=runpy.run_path(str(stock))['replay'](dist,basis,None)
assert len(o)==221
C,_,_,_=runpy.run_path(str(contrast))['cone'](dist,basis,'T')
D2=D+2*sum(b.values());S=L[20]+L[22]+L[24];T=L[26]-4*ar['G121'];G=ar['G230']
# (no018?, missing short-cost tuple, objective); keys define all restriction scopes; none inferred from the certificates.
P=16*D+18*N+2*T+ar['G337']-55440*o
U=P+14*L[20]+10*L[22]+6*L[24]
goals={'r4':(0,(),P), 'r4n':(0,(),P+10*N),'r4noN':(1,(),P),'r7':(0,(),U),'r7n':(0,(),U+10*N),'r7noN':(1,(),U)}
tab=p0['tabs']
def run(cert):
 n=cert['goal'];none,absent,goal=goals[n];R,K=R0.copy(),K0.copy()
 R['capD']=432*o-D;R['noAngle6']=-b[6];R['mix024']=1386*o+L[24]-ar['G121']-b[4];R['b4']=L[24]-b[4]
 R['Dcap2']=432*D-D2;R['unit26']=T-b[3]
 for j in (0,10,30,60,90,120,145,170,190,210,225,240,255,270,280,290,300,305,310,325,340,355,370,390,410):R['Dt/'+str(j)]=D2-(2*j+1)*D+j*(j+1)*o
 for i in range(1,11):R['Fpay/'+str(i)]=L[20]+2*L[24]-i*ar['G014']/2+comb(i+1,2)*o
 for h in (26,28,30,32,34,36,38):R['Dsep'+str(h)]=L[h]-(2 if h==32 else 1)*b[abs(32-h)//2]
 nb=ar['C028']/2;nd=v['b',2];R['native28']=nb-nd;R['other28']=L[28]-nb-b[2]+nd
 for key in ('SS','UU','Etr','N0428'):R[key]=C[key]
 tr=256*D+sum(2*j*j*z for j,z in b.items())
 for t in range(0,551,5):R['trace/'+str(t)]=tr-32*t*D+44*t*t*o
 for (j,k),(drow,nrow,mrow)in tab.items():R['DReal/%d/%d'%(j,k)]=drow
 for s0 in ([18]if none else[])+list(absent):
  K['abs'+str(s0)]={18:N,20:L[20],24:L[24]}[s0]
  for ts,prefix,ct in ((36,'a',a),(34,'x',x),(32,'b',b)):
   j=(ts-s0)//2
   if j in ct:K[prefix+str(j)]=ct[j]
 if none:
  for j,z in a.items():K['noN/a'+str(j)]=z
  for j,z in x.items():K['noN/x'+str(j)]=z
  for (ty,k),z in v.items():
   if isinstance(ty,tuple)or ty in ('obl','c','cx'):K['noN/'+str((ty,k))]=z
 if 24 in absent:
  R.update({k:z for k,z in C.items()if k.startswith('clr/')or k=='nativeDoublePayment'})
 if 20 in absent and 24 in absent:R['Fano1']=2*o-ar['G014']
 val=F(cert['value']);w=val*o;seen=set()
 for ty,k,pay in cert['rows']:
  p=F(pay);assert (ty,k)not in seen and ((ty=='i'and p>0)or(ty=='e'and p));seen.add((ty,k));w+=p*(R if ty=='i'else K)[k]
 assert list(w)==list(goal)and len(w)==221
 print('PASS',n,len(seen),val,'integer >=',-(-val.numerator//val.denominator))
def physical():
 def beta(v,h):
  if h<0 or v<0 or (not h and v):return 10**8
  if not h:return 0
  q,r=divmod(v,h);return h*q*(q-1)//2+r*q
 for m,cost,mx,receipts in [(10,31,1,14),(11,33,2,10),(12,35,3,6)]:
  assert 2*m+11==cost<37 and 2*m-3<33
  assert (m*m-19*m+99)//5==mx
  assert 2*(m-3*mx)==receipts
 for s0,cap in [(17,3),(20,4),(23,6)]:
  have=0;ext=[]
  for s in range(1,s0+1):
   for r in range(1,s+1):
    for t in range(r+1):
     if beta(4*r-2*t,s-r)+beta(2*t,r)+beta(10*r,s+11)<=r*(r-1)-t:
      have=max(have,r)
      if r==6:ext.append((s,t))
  assert have==cap and (cap<6 or ext==[(23,3)])
 print("PASS matchings, strictly eligible roots, single-bank packing and selective caps")
if __name__=='__main__':
 physical(); data=[json.loads(gzip.decompress(base64.b64decode(s,validate=True))) for s in (path/'prices.b64').read_text().split()]
 assert [c['goal']for c in data]==['r4','r4n','r4noN','r7','r7n','r7noN']
 for cert in data:run(cert)
