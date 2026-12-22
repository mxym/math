"""Exact replay of positive T=1 B endpoints: LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT POS-Q1-E0."""
from fractions import Fraction as F
from pathlib import Path
import sys,os,json,gzip,hashlib,math
from functools import lru_cache
assert len(sys.argv)==10
here=Path(__file__).resolve().parent
low,old,*paths=map(Path,sys.argv[1:]);inputs=paths[:6];archive=paths[6]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(low)=='f1f45be4aeb0be75487246de0217ca0bb68d601866fea3d0ec2124f4bca08b05'
assert sha(old)=='59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35'
assert [sha(p)for p in inputs]==['b2e4450fafadbd030fc5f12a4ad6581c8dce5477204debb9063411145fbe81fb','106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5','856da97080625450b5e42004aaa0274925650f7255bf6fa7ef4c3d4a7189cd56','8d80db8b0a54b52baff2af51336daddfa031c2bc245816ff9df95e622469124f','070570ebf90fe5f286314d7da379a1eaea9bb06a7f89f37474a85a165ce10965','b0db359e300497286c9702abb63552b0a916713ed4a754d4f0710a590e3d457a']
assert sha(archive)=='e33fda9215db609d38308f98eb5bb8db77b21c69528dd01e8c3fd4566d929c07'
r=next(r for r in json.load(gzip.open(archive))if r['target']=='maxB')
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
assert len(active)==56 and total==-opts['minB'];eq.pop('_o',None)
for nm,rs in g['sources'].items():
 for i,rr in enumerate(rs):
  for j,(t,z,w)in enumerate(rr['e']):
   if z and t[0]=='color':eq[f'{nm}:{i}:e:{j}']=ex(g['sparse'](z))
fn=low.read_text().split('def projections(')[1].split('profiles=')[0]
e={'os':os,'rat':lambda x:F(str(x))};exec('def projections('+fn,e);proj=e['projections'](eq,O)
wf={k:ex(g[k])for k in ['T','Q','Q0','J0','J1','Ffail','G','M','D','P','R','I','Sg','K236','X339','Y','W']}
wf['B']=opts['minB'];wf['one']=O
for k in ['G335','G333','G123','G222','C028','G014','C339','C137','G016','G020','G125','G127','G226']:
 if k in g['v']:wf[k]=ex(g['lift'](g['v'][k]))
wf['C137']=ex(g['C137']);wf['C028half']=F(1,2)*wf['C028']
ww=[]
for n0 in ['G016','G020','G022','G125','G127','G226','C339','G014','C137']:
 if n0 not in wf:
  z=g['get'](1 if n0[0]=='C' else 0,int(n0[1]),int(n0[2:])); wf[n0]=ex(g['lift'](sum((c*g['v'][k]for c,k in zip(z,g['S']['basis'])),0*g['v']['_o'])))
 foradd=n0+'half'if n0[1]=='0'else n0
 if foradd!=n0:wf[foradd]=F(1,2)*wf[n0]
 ww.append(foradd)
B,P,C,A,V,Y,h16,h20,U125,U127,U226=[wf[k]for k in ('B','G123','G222','G333','G335','C137','G016half','G020half','G125','G127','G226')]
u=(A-4*O-4*B-3*P)*F(1,7);v=(V-5*B)*F(1,7)
s16=(h16-48*O-16*B-8*P-21*C-5*V)*F(1,49);s20=(h20-28*O+12*B-21*P-4*V)*F(1,49)
s125=(U125+361*O+296*B-102*P-119*C-17*A-6*V-6*h16-h20)*F(1,343)
s127=(U127-49*O-17*B-7*P-63*C-42*u-14*v-49*s20-49*s125)*F(1,98)
s226=(U226-6442568*O-5637282*B-11330159*P-18931885*Y-6259638*C-12604137*u-18876648*v-20478864*s16-16542988*s20-9275896*s125-15167754*s127)*F(1,22819104)
general6=F(1,6)*(P-wf['T']-2*Y-3*O-3*B);q4=F(1,4)*(P-B+O-2*O+3*wf['T'])
for n0,h in [('U7',u),('V7',v),('L16',s16),('L20',s20),('L125',s125),('L127',s127),('L226',s226),('general6',general6),('phase4',q4)]:wf[n0]=h;ww.append(n0)

for nm,rs in g['sources'].items():
 for i,rr in enumerate(rs):
  for j,(tag,row,w) in enumerate(rr['i']):
   if row and (tag[0]=='color' or (tag[0]=='cone' and F(w)>0)):iq[f'{nm}:{i}:i:{j}']=ex(g['sparse'](row))
for k,R in active.items():iq['nonneg:'+k]=R
bad={'N337_floor','conditional.floor','conditional.ceil'}
@lru_cache(None)
def pr(k):
 assert k not in bad
 return tuple(proj(iq[k]))
V={k:tuple(proj(r)) for k,r in wf.items()}
one=V['one'];R=lambda x:type(one[0])(str(x))
def adv(x,y,c):return tuple(a+c*b for a,b in zip(x,y))
def check(entry,forms,target):
 c,ilist,elist=entry;u=tuple(R(c)*x for x in one)
 assert len(dict(ilist))==len(ilist) and len(dict(elist))==len(elist)
 for k,z in ilist:
  assert F(z)>0
  u=adv(u,pr(k),R(z))
 for k,z in elist:
  assert k in forms
  u=adv(u,adv(V[k],one,-forms[k]),R(z))
 assert u==target
 return F(c)
def plausible(k,v,B):
 return k!='G335' or (v%7==5*B%7 and (v>=30 or v%5==0))
def walk(X,ctx,B):
 if X[0]=='infeas':
  assert len(X)==2 and check(X[1],ctx,tuple(0*t for t in one))>0
  return 1
 type_,k,m,t,ch=X;assert type_=='tree' and k not in ctx and k in allowed
 lo=math.ceil(check(m,ctx,V[k]));hi=math.floor(-check(t,ctx,tuple(-v for v in V[k])))
 vs=[j for j in range(lo,hi+1) if plausible(k,j,B)]
 assert [i for i,c in ch]==vs
 return 1+sum(walk(c,{**ctx,k:i},B) for i,c in ch)
allowed={'L226','L125','L127','L16','L20','general6','phase4','G335','G333','G123','G014half','G022half','G222','C028half','J0','C339','K236','R','P','Sg','D','X339','Y','W','Ffail','M','G','Q0','J1'}

M=json.loads((here/'manifest.json').read_text());ps=sorted(map(int,M))
assert ps==list(range(100155,100173))
A1=json.loads((here/'forms.json').read_text())
names={'T'}|{v[1] for v in M.values() if v[0]=='band'}
assert set(A1)==names and names<=allowed|{'U7','V7','T'}
weights=tuple(active)
ranges={}
for k,v in A1.items():
 t=list(map(F,v));assert len(t)==len(weights)+1
 row=tuple(R(t[0])*z for z in one)
 for key,coef in zip(weights,t[1:]):row=adv(row,pr('nonneg:'+key),R(coef))
 assert row==V[k],k
 ranges[k]=(t[0],min(t[1:]),max(t[1:]))
for B in ps:
 delta=-base-B;assert delta>=0
 def allowedvals(k):
  o,lo,hi=ranges[k];a=math.ceil(o+lo*delta);b=math.floor(o+hi*delta)
  return [n for n in range(a,b+1) if plausible(k,n,B)]
 assert allowedvals('T')==[1]
 mode,k,c=M[str(B)]
 if mode=='band':
  assert not allowedvals(k);print('Exact positive-T upper endpoint',B,'budget band',k,flush=True)
 else:
  assert mode=='tree';p=here/f'p-{B}.json.gz';assert sha(p)==k
  n=walk(json.loads(gzip.open(p).read()),{'B':B,'T':1},B);assert n==c
  print('Exact positive-T upper endpoint',B,n,'nodes',flush=True)
print('Every positive-T endpoint from 100155 through 100172 excluded: B<=100154 when T>0.')
