from pathlib import Path
import sys,ast,zlib,json,base64,math,hashlib
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
PARAMS=sys.argv[1:];prefix=Path(PARAMS[0] if PARAMS else '/tmp');prior=Path(PARAMS[1]) if len(PARAMS)>1 else prefix/'conway-y4-W500-502-root.py';prices=Path(PARAMS[2]) if len(PARAMS)>2 else prefix/'y4-coarse-batch.json';mode=PARAMS[3:] if len(PARAMS)>3 else []
raw=prior.read_bytes().rstrip(b'\n')+b'\n';assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='79bed1588231f911290d6db125524c152d4d15c7';ctx={'__name__':'predecessor','__file__':str(prior)};sys.argv=['verify',str(prefix)];exec(compile(raw,str(prior),'exec'),ctx)
for key in ['nt','M','O','m','t','Y','fixed','setup','model','src','pv']:globals()[key]=ctx[key]
ns=nt.copy();exec(src[:src.index('SGB,SGF,SGR,SGG=')],ns)
def pv0(W,E,T,j):
 A2=m*(m+21)+14*T;u=nt['ENERGIES'][j];h=u.hh(t,W)
 return next(y+(yy-y)*F(A2-x,xx-x)for(x,y),(xx,yy)in zip(h,h[1:])if A2<=xx)-u(t,W,E,T)
@lru_cache(None)
def gchart(W,e,t0):return model(W,e,t0)
def gcoef(W,E,T,enc):
 Z,ea,eb,ek,ua,ub,uk=gchart(W,E,T)
 vals=json.loads(zlib.decompress(base64.b64decode(enc)));K=Counter();rhs=0;rs=ea+ua;bs=eb+ub;ks=ek+uk;others=[]
 for i,k in vals:
  if i>=len(ea)and k<0:continue
  for j,v in rs[i].items():K[j]+=k*v
  if ks[i]==('aux','cross'):others.append((-1,k));rhs+=k*(bs[i]-bcr(T))
  elif ks[i][0]=='energy':j=ks[i][1];others.append((j,k));rhs+=k*(bs[i]-pv0(W,E,T,j))
  else:rhs+=k*bs[i]
 return K,rhs,others
def bcr(T):
 eK=m*(m-1)//2-T;dl,dh=divmod(2*eK,m);return(16*m+28)*eK-7*(m*dl**2+dh*(2*dl+1))
@lru_cache(None)
def upper(W):
 Z=gchart(W,300,900)[0];f=W-99;atoms=[5,29,62,37,97,1,3,6,8,9,11,17,20]
 def sc(aa,nn):
  v=sum(M[k]for a,b,y,k in O if(a,b)==(aa,nn));assert not any(v[3:]);return v[0]+v[1]*W+v[2]*t
 stock=[min(sc(aa,bb)for aa,bb,y,k in O if k==j)for j in atoms]
 nb=[(W+Y+t-1)/2,(3*W+Y+5*t-6*m+275)/4,313-6*m-Y,m-(95+Y+t)/2,Y,t]
 out={}
 for key,j in Z.items():
  nm,k=key[:2]
  if nm=='p':u=99 if key[2]==0 else 99*stock[key[2]-1]
  elif nm=='host':u=m*sc(*ns['HOSTCH'][k][0])
  elif nm=='virt':u=f*sc(*ns['VCH'][k][0])
  elif nm=='jbb':u=4000000*nb[k]
  elif nm=='inc1':u=14*{'wm':f,'wv':4*f,'wu':99*stock[0]}[k]
  else:u={'m':f,'v':4*f,'pm':6*f,'c':F(f,2),'q':1128,'kx':42*1128,'z':28*2000,'ru':3*700,'rp':3*700,'rn':36*700,'bz':2*99*stock[0],'class':m*f,'rflag':700*m,'pair':F(m*f,2),'VSQ':23*f*f}[nm]
  out[j]=u
 return out
@lru_cache(80)
def cert(W,enc):
 e0=300;t0=900;A,rb,oo=gcoef(W,e0,t0,enc);B,r1,og=gcoef(W,e0+1,t0,enc);C,r2,oh=gcoef(W,e0,t0+1,enc)
 assert A==C and oo==og==oh
 # All retained coefficients in a column are affine in E, with T occurring only in rhs;
 # only the explicit energy support and integer variance term are non-affine in the RHS.
 Z=gchart(W,e0,t0)[0];U=upper(W);pz=[[Z['p',a,j] for j in range(14)] for a in range(m+1)];pcols=set(sum(pz,[]));delta={j:B[j]-A[j]for j in set(B)|set(A)if B[j]!=A[j]};base=sum(min(0,v)*U[j]for j,v in A.items()if j not in delta and j not in pcols)
 @lru_cache(None)
 def lp(E):
  wts=[A[j]+(E-e0)*delta.get(j,0)+sum(min(0,A[k]+(E-e0)*delta.get(k,0))*U[k]/99 for k in row[1:])for row in pz for j in [row[0]]]
  pts={};mean=22*m;N=99
  for a in range(mean//N+1):
   for b in range(mean//N+1,m+1):
    x=mean*(a+b)-N*a*b;y=F((N*b-mean)*wts[a]+(mean-N*a)*wts[b],b-a)
    if x not in pts or y<pts[x]:pts[x]=y
  hh=[]
  for x,y in sorted(pts.items()):
   while len(hh)>=2:
    a,u=hh[-2];b,v=hh[-1]
    if (v-u)*(x-b)<(y-v)*(b-a):break
    hh.pop()
   hh.append((x,y))
  be=base+sum(min(0,A[j]+(E-e0)*v)*U[j]for j,v in delta.items()if j not in pcols)-rb-(E-e0)*(r1-rb)
  return be,hh
 def gap(E,T):
  y,hh=lp(E);A2=m*(m+21)+14*T
  return y+next(v+(w-v)*F(A2-x,z-x)for(x,v),(z,w)in zip(hh,hh[1:])if A2<=z)-(T-t0)*(r2-rb)-sum(k*(bcr(T)if j<0 else pv0(W,E,T,j))for j,k in oo)
 return gap

read1=json.loads((prefix/'conway-y4-first-physical-root/verify.json').read_text());low=read1['prices'][:read1['highStart']]
price2=json.loads(prices.read_text())
def pos5(W,E,T):
 # scaled RHS of −9hd(1,23,11)+9hd(1,23,−3)+42hd(2,22,8)+9flagReserve+2hp109
 return 14*T-3*E-138*W+70520
def check_shelf(w,e,tr,lowb):
 assert 0<=e<=w-99 and 0<=2*w-690-e<=700 and 0<=1236+2*e-2*tr<=2000
 return w>=550 or not any(mn(tr)-wt*tr>sum(k*pv(w,e,tr,ix) for ix,k in bb) for mn,wt,bb in lowb)
def run(ww):
 oo=nt['ORIG'];body=oo['body'];i=body.index('def summary(');s=body[i:body.index('   @lru_cache(None)',i)].replace('for W in range(99,630):','for W in SCAN:').replace('bad=[];ok=0','bad=[];ok=0;nraw=nold=nsurv=0;lo0=[];cf=None;mg=None')
 s+="""
   top=min(M-1,floor((54*r-rho+164*M+14254-36*W-24*Y-37*t)/84))
   for T in range(lo,T1+1):
    nraw+=1;q0=(M*(M-1)-2*T)%M;extra=max(0,F(M-2*top,M)*q0*(M-q0))
    if any(u(t,W,E,T)>0 for u in ce) or any(u(t,W,E,T)+extra>0 for u in fs):continue
    nold+=1
    if not lo0 and W<550:lo0=[SETUP(W,v)for v in LOW]
    if W>=550 and POS5(W,E,T)<0:continue
    if not CS(W,E,T,lo0):continue
    nsurv+=1
    if cf is None:cf=[CERT(W,v)for v in PRICE[str(W)]]
    gaps=[cg(E,T)for cg in cf];g=max(gaps)
    if mg is None or g<mg:mg=g
    if g<=0:bad.append((E,T))
  print('W',W,ok,nraw,nold,nsurv,len(bad),'MIN',mg,flush=True)
  assert not bad,(W,bad)
  assert (ok,nraw,nold,nsurv)==EXPECT[W]
  CLEAR()
"""
 oo.update(SCAN=ww,SETUP=setup,LOW=low,POS5=pos5,CS=check_shelf,CERT=cert,PRICE=price2,F=F,EXPECT=counts,CLEAR=lambda:(cert.cache_clear(),gchart.cache_clear(),upper.cache_clear(),fixed.cache_clear(),pv.cache_clear()))
 exec(s,oo);oo['summary'](F(1,2))
counts={504:(24,409,409,24),506:(26,494,494,50),508:(29,589,589,89),600:(99,6714,1047,394)}
run([int(k)for k in mode]if mode else sorted(counts))
