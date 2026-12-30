"""Reconstruct all 221 coordinates of every signed identity; no optimizer."""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import runpy,json
P=Path(__file__).resolve().parent
S=runpy.run_path(str(P/'source.py'));src=S['matrices'](True)
r,k,N,J,nn,a,v,Fa,o=S['support'](src,'cgkv',True)
assert 'B0' not in k and not any(x.startswith(('positive/','active/'))for x in r)
assert {t[4:]for t in k if t.startswith('abs/')}==set('daluw')
ar=src[6];G=ar['G226'];s0=ar['C123']-99*o;E=693*r['atom770'];H=ar['C028']/2;h=6*s0-E;U=v[(22,22,28),1];c4=v['c',4]
k['c0zeroCap']=r['atom2857'];k['c0oneTriangle']=693*172*r['atom3808']-G;r['c0bound']=2772*o-G
tot=0
def test(name,ans=None):
 global tot
 rows=r.copy()
 high=name.startswith('high');low=name.startswith('low');contra=name in('high-16','high-17')
 if high or low:
  rows['minJActual']=J-22*o;rows['smallF']=2*o-Fa
 if high:rows['sFloor']=s0-16*o
 if low:rows['sCap']=15*o-s0
 if contra:
  s=int(name[-2:]);d=44-s;p=308;loss=2*p//5 if s==16 else 2*p
  assert 44*loss<=3125*s
  rows['smallF']=o-Fa;rows['minJActual']=J-28*o;rows['trueNfloor']=N-3125*o;rows['real226cap']=p*o-G
  norm=324*N+2*sum(j*j*ax for j,ax in a.items())
  # Normalized Gegenbauer degree-two, constant finite test (index 8)
  rows[f'natHarm/({d}, 8, 2)']=(F(d,324)*norm-nn+2*loss*N-F(44,s)*loss*loss*o)/(d-1)
  for u in range(10,41,2):
   q=F(5*(2*u+1)-27,18)*J-F(5*u*(u+1),18)*o
   rows[f'q226C/{u}']=3*(H-q)+3*h+G/2-c4
   for j in range(1,7):rows[f'q226Pow/{u}/{j}']=2*U-2*j*c4+j*(j+1)*(H-q)+j*G
 z=json.loads((P/(name+'.json')).read_text());goal=z['goal'];assert z['allow']=='cgkv'
 val=F(z['floor']);acc=val*o;seen=set()
 for t,tag,ww in z['terms']:
  assert (t,tag)not in seen;seen.add((t,tag));wt=F(ww);assert wt and(t=='e'or t=='i'and wt>0)
  if t=='e':row=k[tag]
  elif tag.startswith(('fineNt','tan/')):
   n=int(tag[6:]if tag.startswith('fineNt')else tag[4:]);row=nn-(2*n+1)*N+n*(n+1)*o
  else:row=rows[tag]
  acc+=wt*row
 if contra:
  t,tag=z['pivot'];assert t=='i'and (t,tag)not in seen and goal=='contr'and val>0;target=-rows[tag]
 else:
  target={'J':J,'N':N,'hiN':-N,'hiG226':-G}[goal]
  assert name.split('-')[-1]==goal and ceil(val)==ans
 assert len(acc)==221 and acc==target
 tot+=len(seen);print('PASS',name,len(seen),'strict contradiction' if contra else ans,flush=True)
for n,a0 in [('base-J',22),('high-J',28),('high-N',3125),('high-hiG226',-308),('high-16',None),('high-17',None),('low-hiG226',-1244),('low-N',2725),('low-hiN',-3347)]:test(n,a0)
assert tot==1231
print('PASS original-221 terms',tot,'; S0<=15, no empty native octad, rank>=18')
