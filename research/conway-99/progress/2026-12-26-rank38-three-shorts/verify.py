from pathlib import Path
from fractions import Fraction as F
from math import ceil
from functools import lru_cache
import json,hashlib,runpy,sys
sfile=Path(sys.argv[3])
for p,h in [(sfile,'d553e3fd5144c7afa1c54431e790ccc667c0f1f4b38199d5e3717fdde8e508cd'),(sfile.with_name('atlas.py'),'3c3eef55e17903da3e4d7e54af4a986ad1bbdf863e8727f5dfe9e0bbda3eac60')]:assert hashlib.sha256(p.read_bytes()).hexdigest()==h
s=runpy.run_path(str(sfile));data,base=[Path(f).read_bytes()for f in sys.argv[1:3]]
_,_,ar,D,N,a,b,x,vs,L,o0=s['m'].replay(data,base,None)
Rx,Kx,_,ox=s['m'].cone(data,base,'')
sig=['same+','same-',*range(7)]
z=F(140,99)
vecs=[(1,1,F(1,25),-F(1,25),0,F(1,50),F(1,50),0,-F(1,25)),(1,-1,0,0,F(1,24),F(1,48),-F(1,48),-F(1,24),0),(1,1,F(3,175),F(3,175),-F(1,42),-F(1,300),-F(1,300),-F(1,42),F(3,175)),(1,1,0,0,F(1,48),-F(1,48),-F(1,48),F(1,48),0),(1,-1,0,0,-F(1,48),F(1,48),-F(1,48),F(1,48),0),(1,1,-F(1,25),0,0,F(1,50),F(1,50),0,0),(1,)*9,(1,-1,0,z/50,0,-F(1,50),F(1,50),0,-z/50),(1,-1,0,-z/50,0,-F(1,50),F(1,50),0,z/50)]
@lru_cache(None)
def G(d,s,q,t):
 if d==0:return F(1)
 if d==1:return F(t,17)
 return (F(2*d+40,d+41)*t*G(d-1,s,q,t)/17 - F(d-1,d+41)*s*q*G(d-2,s,q,t)/289)
def tables(ar,D,N,a,b,x,v,lim=6):
 out={}
 for j,w in enumerate(vecs):
  phi=dict(zip(sig,w))
  for d in range(lim+1):
   if (-1)**d!=w[1]:continue
   tabs=[]
   for name,s,t,freq,diag,U,coef,same in [('016',16,16,D,16,b,2,{2:v['b',2],5:v['b',5]}),('018',18,18,N,18,a,1,{k:v['c',k]for k in (3,4,10)}),('cross',16,18,0*D,0,x,3,{k:v['cx',k]for k in(1,6,8)})]:
    ell=1 if name=='cross'else 2
    arr=G(d,s,t,diag)*freq+sum(ell*G(d,s,t,k)*phi[coef*k%7]*zz for k,zz in U.items())
    for k,zz in same.items():
     p=(coef*k)%7;assert p in (3,4)
     arr+=ell*G(d,s,t,k)*(phi['same+' if p==4 else 'same-']-phi[p])*zz
    tabs.append(arr)
   out[j,d]=tabs
 return out
def test(dom):
 assert set(dom)=={20,22,24};R,K,o=Rx.copy(),Kx.copy(),ox
 def l(v):return type(o)([*v,*[0]*(len(o)-len(o0))])
 for k,v in [('mx24',L[24]+1386*o0-ar['G121']-b[4]),('d432',432*o0-D),('cap10',3*N-a[10]),('red3',-b[6])]:R[k]=l(v)
 for h in dom:
  if h==26:continue
  if h==337:K['absb']=l(ar['G337']);continue
  if h==14:
   K['absf']=l(ar['G014']);K['obs14zero']=l(x[10])
  else:
   K['abs'+str(h)]=l(L[h])
   j=(36-h)//2
   if j in a:K['a'+str(j)]=l(a[j])
   i=(32-h)//2
   if i in b:K['b'+str(i)]=l(b[i])
   i=(34-h)//2
   if i in x:K['x'+str(i)]=l(x[i])
  for (tr,i),v in vs.items():
   if isinstance(tr,tuple)and h in tr or tr=='obl'and h in i:K[str((tr,i))]=l(v)
  if h==16:
   for j,v in [*b.items(),*x.items()]:pass
   for t,w in [('b',b),('x',x)]:
    for j,v in w.items():K[t+'req16'+str(j)]=l(v)
  if h==18:
   for t,w in [('a',a),('x',x)]:
    for j,v in w.items():K[t+'req18'+str(j)]=l(v)
   for (tr,i),v in vs.items():
    if isinstance(tr,tuple)or tr=='obl':K['req18'+str((tr,i))]=l(v)

 g=ar['G121'];F=L[26];H=L[28];T=L[26]-4*g
 for sl in (26,28,30):
  ax=(36-sl)//2;M=sum(tr.count(sl)*v for (tr,k),v in vs.items() if isinstance(tr,tuple))
  R['cap2moment'+str(sl)]=l(a[ax]-2*M)
  if sl in L:R['cap2stock'+str(sl)]=l(2*L[sl]-a[ax])
  if sl in L:R['cap2base'+str(sl)]=l(L[sl]+M-a[ax])
 # No non-red boxes, even if raw026 is nonunit. One box can use a native 028 line at most once along that line.
 qb=vs[(16,28,28),0]+vs[(16,28,28),1]+vs[(16,28,28),2]
 qb0=vs[(16,28,28),1]+2*vs[(16,28,28),2]
 R['28nativePairs']=l(ar['C028']/2-qb0)
 R['28nonNativePairs']=l(H-ar['C028']/2-(2*qb-qb0))
 if len(o)>221:
  # Each actual fixed axis has at most two actual splits.
  for key,w in R.items():
   if key.startswith('h/'):
    j,n=map(int,key[3:-1].split(', '))
    if n>=3:K['cap2bin'+key]=w
 contrast,_,_,_=s['cone'](data,base,'T')
 for k,v in contrast.items():
  if k.startswith('clr/') or k in ('SS','UU','Etr','N0428','nativeDoublePayment'):R[k]=l(v)
 # Given both actual split caps, also split the native/non-native norm-28 single counts.
 K0=vs['c',4];N0=ar['C028']/2;N1=L[28]-N0
 R['n28binary1']=l(N0+qb0-K0);R['n28binary2']=l(N1+2*qb-qb0-a[4]+K0)
 R['n028low']=l(K0-2*qb0);R['n028othlow']=l(a[4]-K0-2*(2*qb-qb0))
 R['Dpaircap']=l(431*D-2*sum(b.values()))
 R['DNcapD']=l(21560*D-sum(x.values()))
 R['DNcapN']=l(432*N-sum(x.values()))
 aux={'N':N,'D':D,'B':ar['G337'],'T':T,'a3':a[3],'a4':a[4],'E5':a[5],'g':g,'L28':H,'C28':ar['C028']/2,'E10':a[10],'DplusT':D+T,'Sall':16*D+18*N+2*T+ar['G337']}
 return R,K,o,dict((k,l(w))for k,w in aux.items())
def certify_kernels(base):
 ns={};exec(compile(base,'audited_base.py','exec'),ns)
 X=ns['X'];dot=ns['D'];neg=lambda x:tuple(-a%7 for a in x)
 rel=lambda x,y:'same+' if x==y else 'same-'if neg(x)==y else dot(x,y)
 def prod(u,v):return (u[0]*v[0]+2*u[1]*v[1],u[0]*v[1]+u[1]*v[0])
 for j,f in enumerate(vecs):
  w=[(F(t),F()) for t in f]
  if j>=7:
   for i in (3,8):w[i]=(F(),F(f[i])/z)
  phi=dict(zip(sig,w));con={}
  for c,y in ns['reps']().items():
   co={(u,v):k for (n,u,v),k in ns['scan'](c).items()if n==4}
   for w0 in {X,neg(X),y,neg(y)}:
    k=(dot(X,w0),dot(w0,y));co[k]-=1
    k=(rel(X,w0),rel(w0,y));co[k]=co.get(k,0)+1
   assert min(co.values())>=0 and sum(co.values())==16856
   sa=sb=F()
   for (i,k),n in co.items():
    h,t=prod(phi[i],phi[k]);sa+=n*h;sb+=n*t
   con[c]=sa,sb
  lam=con['same+'];assert lam[1]==0 and lam[0]>0
  assert all(con[c]==prod(lam,phi[c]) for c in sig)
 assert 0<z*z<2
 print('PASS all nine kernels, every signed norm-four relation, rational/irrational idempotents')
certify_kernels(base)
R,K,o,Q=test((20,22,24));tabs=tables(ar,D,N,a,b,x,vs);root=Path(__file__).resolve().parent
for goal,claimed in [('D',79),('minusD',-373),('N',736),('minusN',-1371),('T',23456)]:
 c=json.loads((root/('3sh-'+goal+'.json')).read_text());assert c['goal']==goal
 h=F(c['value']);acc=h*o;seen=set()
 for ty,k,p in c['rows']:
  w=F(p);assert (ty,k)not in seen and ((ty=='i'and w>0)or(ty=='e'and w));seen.add((ty,k))
  if k.startswith('cross/'):
   _,j,d,rt=k.split('/',3);ff,gg,xx=tabs[int(j),int(d)]
   splits=set()
   for idx,ch in enumerate(rt):
    if ch!='/':continue
    try: u,v=F(rt[:idx]),F(rt[idx+1:])
    except (ValueError,ZeroDivisionError):continue
    if str(u)==rt[:idx] and str(v)==rt[idx+1:] and max(abs(u),abs(v))==1:splits.add((u,v))
   assert len(splits)==1;(u,v),=splits
   vv=u*u*ff+v*v*gg+2*u*v*xx
   R[k]=type(o)([*vv,*([0]*(len(o)-len(vv)))])
  acc+=w*(R if ty=='i'else K)[k]
 target=(-1 if goal.startswith('minus')else 1)*Q[goal.removeprefix('minus')]
 assert len(acc)==len(o)==429
 assert acc==target and ceil(h)==claimed
 print('PASS',goal,'signed integer lower',claimed,'coordinates',len(o),'rows',len(seen),'rational bound',h)
