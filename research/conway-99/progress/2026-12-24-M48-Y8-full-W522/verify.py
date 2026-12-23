from pathlib import Path
import sys,ast,zlib,json,base64,math,hashlib
from fractions import Fraction as F
from collections import Counter
from itertools import product

def bootstrap():
 p=Path('/tmp'); top=p/'conway-root-m48-high-v2-dec24/verify.py'
 assert hashlib.sha256(top.read_bytes()).hexdigest()=='5fe28efb66c3bb60c55b6c9ad6f0a5fa1a27816acd14a2991347d66fbb6539d3'
 sys.argv=['x','--base',str(p/'conway-Y8-complete-root/verify.py'),'--t0',str(p/'conway-Y16-t0-root/verify.py'),'--t2',str(p/'conway-Y16-t2-root/verify.py'),'--square',str(p/'conway-M49-Y0-final-square-root/verify.py'),'--legacy',str(p/'conway-M50-Y36-32-root/verify.py'),'--ordinary',str(p/'conway-r42-ledger-root/ordinary.log'),'--singleton',str(p/'conway-M48-singleton335-17-root/verify.py'),'--rich',str(p/'conway-r42-high-root/rank42-one-fano-rich.tar.gz'),'--census',str(p/'conway-r42-allM-phase-root/census.py'),'--sg-cache',str(top.with_name('angular.cache')),'--W','520']
 l=top.read_text().splitlines();env={'__file__':str(top),'__name__':'audit'};exec('\n'.join(l[:48]),env);nt=env['NT'];nt['SG_STK']=env['SG']
 code=next(i.value for i in ast.walk(ast.parse(l[48]))if isinstance(i,ast.Constant)and isinstance(i.value,str)and len(i.value)>200)
 return nt,code
P8=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)]
def unpack(ss):
 b=zlib.decompress(base64.b64decode(ss));rows=[b[k:k+16]for k in range(0,len(b),16)];assert len(rows)==7338
 tag=hashlib.sha256(('\n'.join(','.join(map(str,x))for x in rows)+'\n').encode()).hexdigest();assert tag=='c4308af15ec7e48b51de1da03cb612dfaac2dca30388142ac7f84ee9c0173762';return rows

def setenv():
 nt,src=bootstrap()
 tok=' c=lambda k:cr[ZZ[k]]'
 assert src.count(tok)==1
 src=src.replace(tok,' for k,v in SGDYN.items():cr[ZZ[k]]+=DEN*v\n'+tok)
 nt['SGDYN']={};exec(src,nt);return nt
def price(nt,p0,e0,rows):
 from math import lcm
 from collections import Counter
 p=json.loads(zlib.decompress(base64.b64decode(p0)))
 DD=lcm(*(r[3]for r in p)); ll=Counter();ee=Counter();ein={};sg=Counter();hc=[0]*16;hp=0;rrW=rr0=0
 sd=nt['SD'];G=nt['SGG'];V=nt['SGR']
 for eq,sk,nu,de in p:
  wt=nu*(DD//de);k=ast.literal_eval(sk)
  if not eq:
   if k[0]=='J':k=('jt',*k[1:])
   elif k[0]=='energy':ein[str(k[1])]=[0,0,0]
   ll[k]+=wt;continue
  if k=='prob':hp+=wt;rr0+=wt;continue
  if k[0] in ('W','t'):continue
  if k[0]=='E':ee['enknown',k[1],e0]+=wt;continue
  if k[0]=='ref':j,j1=k[1:]; terms=[(j,wt),(j1,-wt)]
  elif k[0]=='refl':
   l,d=k[1:];terms=[(G[3,35,*P8[l]][d],wt),(G[3,35,*P8[-l]][d],-wt)]
  elif k[0]=='oct':
   l,d=k[1:]; ds=G[3,35,*P8[l]];hc[(l-1)*4+sorted(ds).index(d)]+=wt
   terms=[(ds[d],-(8 if l<4 else 4)*wt)]
  else:ee[k]+=wt;continue
  for j,cf in terms:
   for a,c in V[j].items():
    if a<sd:sg['sg',a]+=cf*c
    elif a==sd:rrW-=cf*c
    elif a==sd+2:rr0-=cf*c
    else: assert a==sd+1
 nt['SGDYN']=sg
 pack=base64.b64encode(zlib.compress(json.dumps([list(ll.items()),list(ee.items()),ein],separators=(',',':')).encode())).decode()
 uu=nt['build'](pack);lop=hp+min(sum(c*x for c,x in zip(hc,r))for r in rows)
 return lambda w,e,t:(uu(F(0),F(w),F(e),F(t))/nt['DEN']+lop-rrW*w-rr0)/DD
p=Path('/tmp');top=p/'conway-root-m48-high-v2-dec24/verify.py'
ARGV0=['x','--base',str(p/'conway-Y8-complete-root/verify.py'),'--t0',str(p/'conway-Y16-t0-root/verify.py'),'--t2',str(p/'conway-Y16-t2-root/verify.py'),'--square',str(p/'conway-M49-Y0-final-square-root/verify.py'),'--legacy',str(p/'conway-M50-Y36-32-root/verify.py'),'--ordinary',str(p/'conway-r42-ledger-root/ordinary.log'),'--singleton',str(p/'conway-M48-singleton335-17-root/verify.py'),'--rich',str(p/'conway-r42-high-root/rank42-one-fano-rich.tar.gz'),'--census',str(p/'conway-r42-allM-phase-root/census.py'),'--sg-cache',str(top.with_name('angular.cache')),'--W','520']
def olddomain(wlist,new=None):
 p=Path('/tmp');top=p/'conway-root-m48-high-v2-dec24/verify.py'
 s=top.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='5fe28efb66c3bb60c55b6c9ad6f0a5fa1a27816acd14a2991347d66fbb6539d3'
 extra=p/'conway-root-m48-w520-dec24/extra.prices';assert hashlib.sha256(extra.read_bytes()).hexdigest()=='629e4cc2b405ae673634f35c5d504874fcdc970d9ff342c048ce8e9448f46af1'
 s=s.replace("assert all(x in [520,590,592,594,596]for x in args.W)","assert list(args.W)==WW")
 s=s.replace("PP=json.loads(args.price.read_text())","PP=json.loads(args.price.read_text())+json.loads(Path("+repr(str(extra))+").read_text())")
 old="  print('FULL',W,ok,rawT,len(bad),bad[:2],bad[-2:],flush=True);assert ok=={520:41,590:121,592:123,594:124,596:125}[W] and not bad"
 assert s.count(old)==1;s=s.replace(old,"  AFTER(W,ok,rawT,bad)")
 s=s.replace("OO['SCAN']=lsW","OO['AFTER']=AFTER;OO['SCAN']=lsW")
 def after(w,n,tot,bad):
  print('OLD',w,n,tot,len(bad),bad[:5],bad[-5:],flush=True)
  if w==522:assert (n,tot,bad)==(43,1340,[(282,898),(284,900),(286,902),(288,903),(288,904)])
  if new is not None:
   rest=[(e,t)for e,t in bad if not any(f(w,e,t)>0 for f in new)]
   if w==522:assert rest==[]
   print('NEW',w,len(rest),base64.b64encode(zlib.compress(json.dumps(rest).encode())).decode(),flush=True)
  else:print('MASK',w,base64.b64encode(zlib.compress(json.dumps(bad).encode())).decode(),flush=True)
 a=ARGV0[:];a[a.index('--W')+1:]=list(map(str,wlist));sys.argv=a
 env={'__file__':str(top),'__name__':'audit','WW':wlist,'AFTER':after};exec(s,env)

# The outer domain is always replayed; no prior survivor mask is trusted.
OCTROWS=Path(__file__).with_name('octrows.b64').read_text().strip()
PKT284=Path(__file__).with_name('E284.prices').read_text().strip()
def main():
 rows=unpack(OCTROWS); nt=setenv(); u=price(nt,PKT284,284,rows)
 expected=[(282,898),(284,900),(286,902),(288,903),(288,904)]
 gs=[u(522,e,t) for e,t in expected]
 assert all(g>0 for g in gs);print('FIVE',[(e,t,str(g))for (e,t),g in zip(expected,gs)],flush=True)
 olddomain([522],[u])
if __name__=='__main__':main()
