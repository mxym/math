"""python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT POS-Q1-E0."""
from fractions import Fraction as F
from pathlib import Path
import sys,os,json,gzip,hashlib,math
assert len(sys.argv)==10
here=Path(__file__).resolve().parent
low,old,*paths=map(Path,sys.argv[1:]);inputs=paths[:6];archive=paths[6]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(low)=='f1f45be4aeb0be75487246de0217ca0bb68d601866fea3d0ec2124f4bca08b05'
assert sha(old)=='59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35'
assert [sha(p)for p in inputs]==['b2e4450fafadbd030fc5f12a4ad6581c8dce5477204debb9063411145fbe81fb','106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5','856da97080625450b5e42004aaa0274925650f7255bf6fa7ef4c3d4a7189cd56','8d80db8b0a54b52baff2af51336daddfa031c2bc245816ff9df95e622469124f','070570ebf90fe5f286314d7da379a1eaea9bb06a7f89f37474a85a165ce10965','b0db359e300497286c9702abb63552b0a916713ed4a754d4f0710a590e3d457a']
assert sha(archive)=='e33fda9215db609d38308f98eb5bb8db77b21c69528dd01e8c3fd4566d929c07'
r=next(r for r in json.load(gzip.open(archive))if r['target']=='minB')
assert (r['H'],r['T'],r['E'],r['Q'],r['GX'],r['floor'],r['ceil'],r['j0'],r['stock'])==(0,-1,0,1,-1,0,0,-1,-1)
src=old.read_text().split('\nhashes=')[0];anchor="    opts={'empty':";assert src.count(anchor)==1
src=src.replace(anchor,'''    scale=(12,8,4,4,6,0,2,0,0,0,0)
    bill=sum((a*m for a,m in zip(scale,ms)),0*O)
    ii['rho.double-full.iso']=N-SS-3*Z-bill
    ii['rho.double-full.good']=2*RG-9*SS+3*N-3*Z-2*bill
'''+anchor)
sys.argv=[str(old),*map(str,inputs)];g={'__file__':str(old)};exec(compile(src,str(old),'exec'),g)
eq,iq,opts,O,ex=g['build_case'](-1,0,1);eq=dict(eq);base=F(r['rhs']);active={};total=0*O
for m,label,v in r['mult']:
 v=F(v)
 if ':' in label and label.split(':',1)[0]in g['sources']:
  tag,i,b,j=label.split(':');assert b==m;t,z,x=g['sources'][tag][int(i)][m][int(j)]
  assert z and(t[0]=='color'or(t[0]=='cone'and m=='i'and F(x)>0));vrow=ex(g['sparse'](z))
 elif m=='i':
  assert label not in ('N337_floor','conditional.floor','conditional.ceil');vrow=iq[label]
 elif label=='_o':assert v==base;vrow=O
 else:vrow=eq[label]
 if m=='i':assert v>0 and label not in active;active[label]=v*vrow
 total+=v*vrow
assert len(active)==61 and total==opts['minB'];eq.pop('_o',None)
for nm,rs in g['sources'].items():
 for i,rr in enumerate(rs):
  for j,(t,z,w)in enumerate(rr['e']):
   if z and t[0]=='color':eq[f'{nm}:{i}:e:{j}']=ex(g['sparse'](z))
fn=low.read_text().split('def projections(')[1].split('profiles=')[0]
e={'os':os,'rat':lambda x:F(str(x))};exec('def projections('+fn,e);proj=e['projections'](eq,O)
caps=json.loads((here/'caps.json').read_text());assert set(caps)=={'G335','G333','G123','T','L20'}
for k,z in caps.items():
 if k=='L20':
  z0=g['get'](0,0,20);u=ex(g['lift'](sum((x*g['v'][i] for x,i in zip(z0,g['S']['basis'])),0*g['v']['_o'])))
  field=F(1,49)*(F(1,2)*u-28*O+12*opts['minB']-21*ex(g['lift'](g['v']['G123']))-4*ex(g['lift'](g['v']['G335'])))
 else:field=ex(g['T'])if k=='T'else ex(g['lift'](g['v'][k]))
 c=F(z['origin']);co=z['q'];assert set(co)<=set(active)
 basis=[F(co.get(i,0))for i in active];assert min(basis)==F(z['lo'])and max(basis)==F(z['hi'])
 residual=field-c*O-sum((F(x)*active[i]for i,x in co.items()),0*O)
 assert not any(proj(residual));print(k,'origin',c,'slopes',z['lo'],z['hi'],flush=True)
def band(k,b):
 t=caps[k];return range(math.ceil(F(t['origin'])+(b-base)*F(t['lo'])),math.floor(F(t['origin'])+(b-base)*F(t['hi']))+1)
for b in range(99385,99393):
 inv=[(c3,c5,p0)for c3 in band('G333',b)for c5 in band('G335',b)for p0 in band('G123',b)if (c5-5*b)%7==0 and (c3-4-4*b-3*p0)%7==0 and (c5>=26 or c5%5==0)]
 assert not inv
print('All positive-T rank-38 terminal-six cases have B>=99393; no T=0 assertion.')
assert math.ceil(base+1/F(caps['T']['hi']))==99528
print('Q=1,E=0 and T=2 additionally force B>=99528.')

import itertools
# T=1 is forced below 99528. Tlo.branch is the only nonzero slope and is positive.
assert F(caps['T']['origin'])==1 and set(caps['T']['q'])=={'Tlo.branch'} and F(caps['T']['q']['Tlo.branch'])>0
act=[i for i in active if i!='Tlo.branch']
fieldnames=('G335','G333','G123')
coeff=lambda k,i:F(caps[k]['q'].get(i,0));a=[tuple(coeff(k,i)for k in fieldnames)for i in act]
assert all(sum(bool(t)for t in row)<=1 for row in a)
def upper(dt,target,sg):
 v=[sg*coeff('L20',i)for i in act];low=max(v[i]for i,r in enumerate(a)if not any(r))
 groups=[[(row[j],v[i])for i,row in enumerate(a)if row[j]]for j in range(3)]
 lam={low}
 for gg in groups:
  for (h,u),(k,w) in itertools.combinations(gg,2):
   if h!=k:lam.add((h*w-k*u)/(h-k))
 bounds=[]
 for l in lam:
  if l<low:continue
  mu=[]
  for t,gg in zip(target,groups):
   lo=max(((val-l)/h for h,val in gg if h>0),default=None)
   hi=min(((val-l)/h for h,val in gg if h<0),default=None)
   if lo is not None and hi is not None and lo>hi:break
   m=lo if t>0 else hi if t<0 else (lo if lo is not None else hi)
   if m is None or any(l+m*h<val for h,val in gg):break
   mu.append(m)
  if len(mu)!=3:continue
  assert all(l+sum(x*y for x,y in zip(mu,row))>=val for row,val in zip(a,v))
  bounds.append(sg*F(caps['L20']['origin'])+l*dt+sum(x*y for x,y in zip(target,mu)))
 assert bounds
 return min(bounds)
sur=[]
for b in range(99393,99400):
 dt=b-base
 for c5,c3,p0 in itertools.product(*(band(k,b) for k in fieldnames)):
  if (c5-5*b)%7 or (c5<26 and c5%5) or (c3-4-4*b-3*p0)%7 or (p0-b-2)%4:continue
  t=(c5,c3,p0-100)
  # Disjoint slack groups imply sum of these three minimum expenditures <= dt.
  used=sum(x/(max(row[j]for row in a)if x>0 else min(row[j]for row in a))for j,x in enumerate(t)if x)
  if used>dt:continue
  sur.append((b,t));l=-upper(dt,t,-1);u=upper(dt,t,1);assert math.ceil(l)>math.floor(u)
  print('last L20 interval',str(l),str(u),float(l),float(u))
assert sur==[(99394,(5,0,0))]
print('All positive-T terminal-rank38 cases now have B>=99400.')
