"""Python 3.9+. Arguments: LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import sys,hashlib,json,gzip,math
assert len(sys.argv)==9
home=Path(__file__).resolve().parent
low,old,*inputs=map(Path,sys.argv[1:])
assert hashlib.sha256(low.read_bytes()).hexdigest()=='f1f45be4aeb0be75487246de0217ca0bb68d601866fea3d0ec2124f4bca08b05'
src=low.read_text().split('\nexpected={')[0];sys.argv=[str(low),str(old),*map(str,inputs)]+['unused']*5
g={'__file__':str(low)};exec(compile(src,str(low),'exec'),g)
baseB=99381
def add(r,z,q):return tuple(x+q*y for x,y in zip(r,z))
def neg(r):return tuple(-x for x in r)
# Stable input forms are the same physical integers as in the original two branches.
allowed={'G222','Crel2','Crel1','PI','PL','PP','PV','PU','phase4','i','Spar','G014half','L16','modJ','G333','G335','modS','modG333','modG335','G123','C137int','L20','L125','L127','L226','parp','modc','modK','J0','P','D','NminS','X','Delta125half','G125raw',*('m'+str(k)for k in range(11))}
nets=json.load(gzip.open(home/'certs.json.gz')); names=nets['names'];coeffs=list(map(F,nets['coeffs']))
for q,flag in [(1,0),(1,1),(2,0),(2,1),(2,2)]:
 O,iq,wf,p=g['make_package'](q,flag,baseB,baseB)
 one=tuple(p(O));zz=tuple(x-x for x in one);num=lambda v:type(one[0])(str(v));co=[num(t)for t in coeffs]
 wf['phase4']=F(1,4)*(wf['G123']-wf['B']+(1-2*q)*O)
 fms={k:tuple(p(wf[k]))for k in (allowed|{'B','G335'})}
 @lru_cache(None)
 def row(k):return tuple(p(iq[k]))
 if q==1:
  c=json.load(open(home/f'mod5-upper335-{flag}.json'));u=F(c['upper']);assert c['ctx']=={'B':baseB}and not ({'B.floor','B.ceil'}&set(c['iq']))
  z=add(neg(fms['G335']),one,num(u))
  for k,x in c['iq'].items():
   assert F(x)>0;z=add(z,row(k),num(-F(x)))
  d=add(fms['B'],one,-baseB);i=next(i for i,t in enumerate(d)if t);slope=F(str(z[i]/d[i]));assert all(a==num(slope)*t for a,t in zip(z,d))
 for b in range(99393,99400):
  stocks=[n for n in range(math.floor(u-slope*(b-baseB))+1) if n%7==5*b%7 and(n>=26 or n%5==0)]if q==1 else [-1]
  iq['B.floor']=wf['B']-b*O;iq['B.ceil']=b*O-wf['B'];row.cache_clear()
  for stock in stocks:
   tree=nets['trees'][f'{q}-{b}-{flag}-{stock}'];nodes=0
   def walk(node,ctx):
    global nodes
    nodes+=1;k,lo,hi,ch=node;k=names[k];assert k in allowed and k not in ctx
    bd={j:add(fms[j],one,-l)for j,l in ctx.items()}
    def check(cert,target):
     a,ir,cr=cert;t=co[a];r=add(zz,one,t)
     for j,n in ir:assert co[n]>0;r=add(r,row(names[j]),co[n])
     for j,n in cr:r=add(r,bd[names[j]],co[n])
     assert r==target;return coeffs[a]
    a=math.ceil(check(lo,fms[k]));e=math.floor(-check(hi,neg(fms[k])))
    assert len(ch)==max(0,e-a+1)
    for l,c in zip(range(a,e+1),ch):walk(c,{**ctx,k:l})
   walk(tree,{'B':b,**({'G335':stock}if q==1 else {})})
   print('Q,G,B,stock,nodes',q,flag,b,stock,nodes,flush=True)
print('Every B=99393,...,99399 excluded on T=0. Together with positive-branch proof, B>=99400.')
