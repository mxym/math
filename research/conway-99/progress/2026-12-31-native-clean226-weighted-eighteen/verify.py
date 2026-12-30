"""Exact variable-refund certificates on the S0<=15 branch."""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import json,runpy
P=Path(__file__).resolve().parent;src=runpy.run_path(str(P/'source.py'));S=src['matrices'](True);r,k,N,J,nn,a,v,Fa,o=src['support'](S,'cgkv',True)
assert 'B0'not in k and {t[4:]for t in k if t.startswith('abs/')}==set('daluw')
ar=S[6];G=ar['G226'];s0=ar['C123']-99*o;h=6*s0-693*r['atom770'];H=ar['C028']/2;U=v[(22,22,28),1];c4=v['c',4]
k['c0zeroCap']=r['atom2857'];k['c0oneTriangle']=693*172*r['atom3808']-G;r['c0bound']=2772*o-G
lo,hi,cap,s,d=2725,3347,1244,18,26
r.update(trueNfloor=N-lo*o,trueNceil=hi*o-N,real226cap=cap*o-G,sCap=15*o-s0)
norm=324*N+2*sum(j*j*ax for j,ax in a.items());moment=(F(d,324)*norm-nn)/(d-1)
def greedy(j):
 # all prefixes: singleton through quintuple strict diagonal dominance, selected13,18,22 rank bounds and deletion
 for i in range(j+1):
  rho=max(0,i if i<=5 else 0,min(i-1,12),min(i-3,15),min(i-4,18))
  assert F(18-rho)<=F(18,j)*(j-i)
 return F(36,j)
tot=0
for name,j,mode,target,ans,fcap in [('all22',22,0,'J',24,2),('all24',24,1,'J',25,1),('all25',25,1,'G226',312,1),('exact23',23,2,'J',26,2),('exact26',26,2,'contr',None,1)]:
 cm=F(2) if mode==0 else greedy(j) if mode==1 else F(2,j-21)
 rows=r.copy();rows['smallF']=fcap*o-Fa;rows['minJActual']=J-j*o
 for u in range(10,41,2):
  q=F(5*(2*u+1)-27,18)*J-F(5*u*(u+1),18)*o;free=H-q
  rows[f'q226C/{u}']=3*free+3*h+G/2-c4;rows[f'q226U/{u}']=3*free+12*h+G/2-U
  for i in range(1,7):rows[f'q226Pow/{u}/{i}']=2*U-2*i*c4+i*(i+1)*free+i*G
 basekey=f'natHarm/({d}, 8, 2)';kk=int(cm*cap)
 if 44*kk<=lo*s:rows[basekey]=moment+(2*kk*N-F(44,s)*kk*kk*o)/(d-1)
 for t in range(0,lo*s//44+1,40):
  z=F(44,s)*t
  rows[f'vSoftA/{basekey}/{t}']=moment+(2*cm*(hi-z)*G+z*t*o)/(d-1)
  rows[f'vSoftB/{basekey}/{t}']=moment+(2*cm*(lo-z)*G+2*cm*cap*N+(z*t-2*cm*cap*lo)*o)/(d-1)
 z=json.loads((P/(name+'.json')).read_text());assert z['allow']=='cgkv' and z['goal']==target
 val=F(z['floor']);acc=val*o;seen=set()
 for ty,key,mult in z['terms']:
  assert (ty,key)not in seen;seen.add((ty,key));w=F(mult);assert w and(ty=='e'or ty=='i'and w>0)
  if ty=='e':row=k[key]
  elif key.startswith(('tan/','fineNt')):
   t=int(key[4:]if key.startswith('tan/')else key[6:]);row=nn-(2*t+1)*N+t*(t+1)*o
  else:row=rows[key]
  acc+=w*row
 if target=='contr':
  ty,key=z['pivot'];assert ty=='i'and(ty,key)not in seen and val>0;goal=-rows[key]
 else:goal={'J':J,'G226':G}[target];assert ceil(val)==ans
 assert len(acc)==221 and acc==goal;tot+=len(seen)
 print('PASS',name,'cost',cm,len(seen),ans if ans is not None else 'strict contradiction',flush=True)
assert tot==705
print('PASS 705 original-coordinate multipliers: J>=25, G>=312, native dimension>=19')
