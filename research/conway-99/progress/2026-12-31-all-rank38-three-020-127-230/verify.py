"""Pure rational rank-38 original-coordinate contradiction, 020/127/230 absent."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import ceil
import json,runpy
P=Path(__file__).resolve().parent;src=runpy.run_path(str(P/'source.py'));S=src['matrices'](True);r,k,N,J,nn,a,v,Fa,o=src['support'](S,'acgkv',True)
assert 'B0'not in k and not any(t.startswith(('active/','positive/'))for t in r)
assert {t[4:]for t in k if t.startswith('abs/')}==set('dlu w'.replace(' ',''))
ar=S[6];G=ar['G226'];s0=ar['C123']-99*o;H=ar['C028']/2;h=6*s0-693*r['atom770'];c4=v['c',4]
k['c0zeroCap']=r['atom2857'];k['c0oneTriangle']=693*172*r['atom3808']-G;r['c0bound']=2772*o-G
cot=0;flags=set()
def test(name,expected=None):
 global cot
 rows=r.copy();high=name.startswith('high');low=name.startswith('low');fin=name.endswith('final')
 if high or low:
  assert 'base-J'in flags;rows['minJActual']=J-22*o;rows['smallF']=2*o-Fa
  if high:rows['sFloor']=s0-16*o
  else:rows['sCap']=15*o-s0
 if fin:
  if high:
   assert {'high-J','high-N','high-hiG226'}<=flags
   s,L,K,opts=16,3125,308,[(300,2)]
   rows['minJActual']=J-28*o;rows['smallF']=o-Fa
  else:
   assert {'low-N','low-hiG226'}<=flags
   s,L,K,opts=18,2680,1300,[(620,2),(820,1)];assert 2725>=L and 1244<=K
  rows['trueNfloor']=N-L*o;rows['real226cap']=K*o-G
  u=28;q=F(5*(2*u+1)-27,18)*J-F(5*u*(u+1),18)*o
  rows['q226C/28']=3*(H-q)+3*h+G/2-c4
  d=44-s;alpha=F(7,44);q0=max(0,ceil(F(5*s*s-27*s,18)))
  # Recheck pair count using the convex station multiplicity bound.
  assert q0=={16:48,18:63}[s]
  sig=F(25*s*(s-1)-18*q0,484)
  raw=324*N+2*sum(j*j*y for j,y in a.items());M=(F(d,324)*raw-nn)/(d-1)
  for t,path in opts:
   z=F(44*t,s);x=F(path,2)*(1-alpha)*t/sig
   sh=d*x*(1-2*alpha)+z;C=z*t+d*x*x*sig
   assert d*x+z<=L and x>=0
   # tau<=G but m<=2G; use both bounds individually, with the correct signs.
   for n,g,tr,m in product(range(3),repeat=4):
    actual=2*n*tr-F(44,s)*tr*tr+2*d*x*(alpha*m-tr)+d*x*x*sig
    U=L*g+K*(n-L)
    relaxed=2*(U-sh*g)+C
    slack=F(44,s)*(tr-t)**2+2*(n-d*x-z)*(g-tr)+2*d*x*alpha*(2*g-m)+2*(U-n*g)
    assert relaxed-actual==slack
   rows[f'pairSoftB/{t}/{path}']=M+(2*(L-sh)*G+2*K*(N-L*o)+C*o)/(d-1)
 z=json.loads((P/(name+'.json')).read_text());assert z['allow']=='acgkv'
 val=F(z['floor']);acc=val*o;seen=set()
 for ty,key,ww in z['terms']:
  assert (ty,key)not in seen;seen.add((ty,key));w=F(ww);assert w and(ty=='e'or ty=='i'and w>0)
  if ty=='e':row=k[key]
  elif key.startswith(('tan/','fineNt')):
   i=int(key[4:]if key.startswith('tan/')else key[6:]);row=nn-(2*i+1)*N+i*(i+1)*o
  else:row=rows[key]
  acc+=w*row
 if expected is None:
  assert fin and z['goal']=='contr'and val>0
  ty,key=z['pivot'];assert ty=='i'and(ty,key)not in seen;target=-rows[key]
 else:
  obj=z['goal'];assert name.endswith('-'+obj)and ceil(val)==expected;target={'J':J,'N':N,'hiG226':-G}[obj]
 assert len(acc)==221 and acc==target;cot+=len(seen);flags.add(name)
 print('PASS',name,len(seen),'terms;',expected if expected is not None else 'strict contradiction',flush=True)
for name,exp in [('base-J',22),('high-J',28),('high-N',3125),('high-hiG226',-308),('low-N',2725),('low-hiG226',-1244),('high-final',None),('low-final',None)]:test(name,exp)
assert cot==1107
print('PASS both native-123 regimes; true 020, 127 or 230 mandatory for every rank-38 palette;',cot,'exact terms.')
