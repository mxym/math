"""Exact all-palette rank-38 prices. No solver and no mixed-entrance assumptions."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import json,runpy
P=Path(__file__).resolve().parent;S=runpy.run_path(str(P/'source.py'))
setup=S['matrices'](True);rr,kk,o,L,D,N,ar,T,Fa,g,a,b,x,v=setup
assert not any(n in kk for n in ('B0','Fabs','Babs','W0','Ecap','D absent')) and not any(n.startswith('absent') for n in kk)
spec=[('acdguv','D',131),('acguvw','G230',5293),('acgluv','L20',454),('acgkuv','L24',3543),('acgkluvw','R20_24_230',107)]+[('acdguvw','Wplus'+str(j),c)for j,c in [(16,1275),(32,1518),(64,1649),(128,1782)]]
go={'D':D,'G230':ar['G230'],'L20':L[20],'L24':L[24],'R20_24_230':L[20]+L[24]+ar['G230']}
seen={};cnt=0
for allow,tgt,answer in spec:
 # a,c,d,g,k,l,u,v,w = 125,226,016,121,024,020,127,228,230.
 # 018,026 and 337 are entirely unrestricted. Every *allowed* family may be zero.
 if allow not in seen:seen[allow]=S['support'](setup,allow,True)
 r,k,_,J,nn,*unused=seen[allow]
 assert not any(key.startswith(('active/','positive/'))for key in r)
 z=json.loads((P/('w5X'+allow+'-00-'+tgt+'.json')).read_text());assert z['goal']==tgt and z['allow']==allow
 fl=F(z['floor']);acc=fl*o;dups=set()
 for ty,key,val in z['terms']:
  assert (ty,key)not in dups;dups.add((ty,key));w=F(val);assert w and (ty=='e'or ty=='i'and w>0)
  assert not key.startswith(('active/','positive/','free','smallF','scheme/','natHarm/'))
  if key.startswith('tan/'):
   j=int(key[4:]);row=nn-(2*j+1)*N+j*(j+1)*o;assert ty=='i'
  elif key=='welch0':
   assert ty=='i';row=324*N+2*sum(i*i*z for i,z in a.items())-F(324,44)*nn
  else:
   row=(r if ty=='i'else k)[key]
  acc+=w*row
 goal=ar['G230']+int(tgt[5:])*D if tgt.startswith('Wplus')else go[tgt]
 assert len(acc)==221 and goal==acc and ceil(fl)==answer;cnt+=len(dups)
 print('PASS',allow,tgt,answer,'terms',len(dups),flush=True)
assert F(256*131,256+4*130)>43
assert all(ceil(F(256*n,256+4*(n-1)))>=44 for n in range(131,142))
# No-020/024/230 case has D>=131. No 024 forbids ordinary-016 absolute product 4.
# At most 2 remains; Welch implies full real dimension. A native 22 would be orthogonal to every 016.
assert D==go['D'] and 256*130>43*(256+4*129)
r,k,N0,J,nn,*unused=seen['acdguv'];k=dict(k);k['noNative22']=J
z=json.loads((P/'w5Zacdguv-0-gap.json').read_text());assert z['goal']=='contr' and z['allow']=='acdguv' and z['pivot']==['i','atom2355']
fl=F(z['floor']);assert fl>0;acc=fl*o;used=set()
for t,name,c in z['terms']:
 assert (t,name)not in used;used.add((t,name));wt=F(c);assert wt and (t=='e'or t=='i'and wt>0)
 if name.startswith('tan/'):
  j=int(name[4:]);assert t=='i';row=nn-(2*j+1)*N+j*(j+1)*o
 elif name=='welch0':
  assert t=='i'; row=324*N+2*sum(i*i*y for i,y in a.items())-F(324,44)*nn
 else:row=(k if t=='e'else r)[name]
 acc+=wt*row
assert ('e','noNative22')in used and len(used)==177 and acc==-r['atom2355'] and len(acc)==221
print('PASS no-native final strict contradiction',len(used),'terms, ceiling of margin',ceil(fl),flush=True)
print('PASS',cnt+len(used),'exact original-coordinate terms; every rank-38 graph has a genuine 020, 024 or 230')
