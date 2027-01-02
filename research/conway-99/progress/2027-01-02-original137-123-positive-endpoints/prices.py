"""Seven signed-price replays and projected planes. No LP package."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import runpy,json,gzip,zipfile,sys,re
here=Path(__file__).resolve().parent
hist=Path(sys.argv[2]) if len(sys.argv)>2 else here.parent/'2027-01-02-original137-signed-double-grid'
hp=hist/'verify.py'
assert sha256(hp.read_bytes()).hexdigest()=='65ae705f211a78fd4106d54c7e6669c582ea6f244631b94815bbc9924d6ccf1f'
assert sha256((hist/'histogram.py').read_bytes()).hexdigest()=='54ba3709ad218fc2b60eaca5f5e0734dd4399b895182cd39b5f3b0af20952832'
sarch=Path(sys.argv[1]).resolve();old=list(sys.argv);sys.argv=[str(hp),str(sarch)];d=runpy.run_path(str(hp));sys.argv=old
ar,T,E,H,Q,P,I,K,U,D,o,B,atom,vec,m2,m3=[d[k] for k in ('ar','T','E','H','Q','P','I','K','U','D','o','B','atom','vec','m2','m3')]
J=T+E-P;M=3*I+J+2*(Q-P);W=9*T-5*E;R0=693*atom(486);V=8316*atom(2837);h=3*(K+M)-R0+4*E
psi=295218*atom(912)-96*T+10*E;rr=R0-26*T+6*E+2*P+4*psi
N=ar['G018']/2;Fano=ar['G014']/2
base=d['base']
with zipfile.ZipFile(sarch)as z:
 data=gzip.decompress(z.read('unres.json.gz'));assert sha256(data).hexdigest()=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7';un=json.loads(data)
@lru_cache(None)
def row(t,k):
 if (t,k)==('i','rawedgebase'):return ar['C042']/2-5107*o-560*T+132*E-14*P-27*psi-1155*H-140*U+3*rr
 if t=='i'and k in base and k.startswith(('atom','nonneg(', 'compat(', 'mark((', "('comp'", "('triWminusC'", "('mark2'")):return vec(base[k])
 assert k.startswith("['color'");l=[]
 for z in un:
  for tag,m,_ in z[t]:
   if str(tag)==k:l.append(sum((F(a)*atom(int(j)) for j,a in m.items()),0*o))
 assert l and all(v==l[0]for v in l);return l[0]
def build():
 ls=[]
 for fn in sorted(here.glob('p-*.json')):
  ob=json.loads(fn.read_text());tar=ob['params'];m=re.fullmatch(r'F(\d+)T1b(\d+)U(\d+)c-1',tar)
  if m:f,b,u=map(int,m.groups());n=i=0;lab='N'
  else:
   m=re.fullmatch(r'F(\d+)N(\d+)b(\d+)U(\d+)I(\d+)(m?I|m?K)',tar)
   assert m;f,n,b,u,i=map(int,m.groups()[:5]);lab=m.group(6)
  cf={'N':N,'I':I,'mI':-I,'K':K,'mK':-K}[lab];opt=F(ob['opt'])
  fixed=dict(fixF=Fano-f*o,fixT=T-o,fixE=E,Pfix=P-(1-b)*o,Ufix=U-u*o,Nfix=N-n*o,Ifix=I-i*o,eqpsi=psi-8316*atom(3090),noH=H)
  for jj,mu in [(2,m2),(3,m3)]:
   # Discovery rows omitted the two 77H terms. These are equalities exactly on H=0.
   fixed['generalMoment'+str(jj)]=mu+77*(comb(13,jj)+comb(10,jj))*H
  for c in ('016','026','121','230'):fixed['missingU'+c]=ar['U'+c]
  inc=dict(ih=h-W-12*T+7*E,singleDelta=D-(51+2*b)*o,singleh=h-W-(12+b)*o)
  weights={};val=cf-opt*o
  for t,k,z in ob['weights']:
   w=F(z);assert (t,k)not in weights and w and(t=='e'or t=='i'and w>0)
   weights[t,k]=w;dd=fixed if t=='e'else inc
   z=dd[k]if k in dd else row(t,k)
   val-=w*z
  assert not any(val),(fn,[(j,x)for j,x in enumerate(val)if x][:3])
  ee=lambda k:weights.get(('e',k),0);ii=lambda k:weights.get(('i',k),0)
  a=(ee('fixF'),ee('Nfix'),ee('Ufix'),ee('Ifix'),-ee('Pfix')+2*ii('singleDelta')+ii('singleh'))
  const=opt-sum(z*y for z,y in zip(a,(f,n,u,i,b)))
  ls.append((lab,(const,*a)))
  print(fn.name,lab,opt,len(weights),'strictly exact signed weights',flush=True)
 assert len(ls)==7
 return ls
if __name__=='__main__':print(build())

