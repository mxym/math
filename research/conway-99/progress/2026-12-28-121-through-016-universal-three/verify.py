"""Regenerate every labeled graph, test only explicit necessary constraints, and fail if an open branch remains. Shards never claim the untested domain."""
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib,runpy,tempfile,subprocess,json,base64,gzip,os,argparse,itertools,time
H=Path(__file__).resolve().parent
def price(k,cost,R,C,pr):
 assert k in pr
 c,gap,ys=pr[k];assert len(C)==c and gap>0 and type(gap)is int and all(type(i)is int and type(v)is int and 0<=i<len(R)for i,v in ys)and len({i for i,v in ys})==len(ys)
 assert -sum(R[i]*v for i,v in ys)==gap and all(sum(z[i]*v for i,v in ys)>=0 for z in C),('invalid price',k)
 cost.update(cols=len(C),prices=1);cost['least']=min(cost.get('least',10**30),gap)
def terminal_price(ys,r,columns):
 nc,gap,q=ys;assert type(nc)is type(gap)is int and nc==len(columns)and gap>0
 d=dict(q);assert len(d)==len(q)and all(type(i)is type(k)is int and 0<=i<len(r)for i,k in q)
 assert -sum(r[i]*v for i,v in q)==gap
 for m,u,v in columns:
  assert 0<=u<60 and 0<=v<60 and 0<=m<1<<39
  A=[j for j in range(39)if m>>j&1]
  z=d.get(len(r)-120+u,0)+d.get(len(r)-60+v,0)+sum(d.get(j,0)for j in A)
  z+=sum(d.get(39+(77-i)*i//2+j-i-1,0)for i,j in itertools.combinations(A,2));assert z>=0
def core39(g,run,b,H27,obs,hgs,prices):
 roles=b+[7,7,8,8,2]+[4]*3+[5]*3+[3]*6+[6]*6
 p,q,cap=map(roles.index,[0,1,2]);m0=[m for m,t,c in obs if t==9];nd=0;cnt=Counter()
 while True:
  rows=list(itertools.islice(hgs,512))
  if not rows:break
  inps=[str(len(rows)),f'{p} {q} {cap}',' '.join(str(i)for i,t in enumerate(roles)if t in (3,4)),' '.join(str(i)for i,t in enumerate(roles)if t in (5,6)),str(len(m0)),' '.join(map(str,m0)),' '.join(map(str,roles))]
  inps.extend(str(i)+' '+' '.join(map(str,m)) for i,m in enumerate(rows));s=subprocess.run([run],input='\n'.join(inps)+'\n',capture_output=True,text=True,check=True,env=dict(os.environ,DUMP='1'))
  raw=s.stdout.splitlines();cmap={}
  for l in raw:
   if l.startswith('C '):
    v,mm,u,w=map(int,l.split()[1:]);cmap.setdefault(v,[]).append((mm,u,w))
  rr=[tuple(map(int,l.split()))for l in raw if not l.startswith('C ')];assert len(rr)==len(rows)and [i for i,a,v in rr]==list(range(len(rows)))
  for i,a,nc in rr:
   if a==0:
    h=rows[i];sig=hashlib.sha256(' '.join(map(str,h)).encode()).hexdigest()
    assert sig in prices,('OPEN 39-site physical book',b,h);cs=cmap.pop(i);assert len(cs)==nc
    rhs=[14-x.bit_count()for x in h]+[2-(h[j]>>k&1)-(h[j]&h[k]).bit_count()for j,k in itertools.combinations(range(39),2)]+[1]*120
    terminal_price(prices[sig],rhs,cs)
   else:assert a in (-2,-3,-4,-5,-6,-8)and nc>=0
   cnt[a]+=1
  assert not cmap
  nd+=len(rows)
 return nd,cnt
def verify(p,parents,pr,g,physical):
 cc=Counter();used=set();opened=Counter();counts=Counter();tags={};a1,a4=parents
 for p0,q in a4['orbs']:
  d=a4['boards'](p0,q,(5,))
  for b0 in d:
   key=''.join(map(str,b0));assert key not in tags;tags[key]=(p0,q)
 assert len(tags)==51
 for key in sorted(tags):
  b=list(map(int,key));k='16:'+key
  if k in pr:
   raw=pr[k];bs,gp,nc,ys=raw;assert bs==b
   rhs,cols=a4['model'](b);price(k,cc,rhs,cols,{k:(nc,gp,ys)});used.add(k);continue
  assert b.count(7)==b.count(8)==1 and b.count(4)==b.count(5)==3
  boards=sorted({g['canon'](h)for h in g['extended'](b)});counts['H20']+=len(boards)
  for i20,h20 in enumerate(boards):
   base=key+'-%04d'%i20;k='20:'+base
   if k in pr:
    _,rhs,cols=g['model20'](b,list(h20));price(k,cc,rhs,cols,pr);used.add(k);continue
   counts['20to21']+=1
   for i21,h21 in enumerate(g['cap21'](b,list(h20))):
    base1=base+'-'+str(i21);k='21:'+base1;counts['H21']+=1
    if k in pr:
     _,rhs,cols=g['model20'](b,h21);price(k,cc,rhs,cols,pr);used.add(k);continue
    counts['21to27']+=1;rr=sorted(set(g['collect'](b,h21)));counts['H27']+=len(rr)
    for i27,h27 in enumerate(rr):
     k='27:'+base1+'-'+str(i27);z=g['model27'](b,list(h27))
     if z is None:assert k not in pr;continue
     _,rhs,obs=z
     if k in pr:price(k,cc,rhs,[c for m,t,c in obs],pr);used.add(k);continue
     counts['27to39']+=1;yield k,used,cc,counts,(b,list(h27),obs)
 yield None,used,cc,counts,None
def main():
 a=argparse.ArgumentParser();a.add_argument('--one',type=Path,default=H.parent/'2026-12-28-121-through-one-excluded');a.add_argument('--four',type=Path,default=H.parent/'2026-12-28-121-through-016-angle-cap');a.add_argument('--jobs',type=int,default=2);a.add_argument('--part',default='0/1');a.add_argument('--early-only',action='store_true');# early-only verifies all lower cards but no complete physical conclusion
 a=a.parse_args();ii,nn=map(int,a.part.split('/'));assert 0<=ii<nn and 1<=a.jobs<=32
 h1=runpy.run_path(str(a.one/'verify.py'));h4=runpy.run_path(str(a.four/'verify.py'));g=runpy.run_path(str(H/'geometry.py'));g['initialize'](h1)
 data=gzip.decompress(base64.b64decode(''.join(pp.read_text().strip()for pp in sorted(H.glob('prices-*.b64'))),validate=True));assert hashlib.sha256(data).hexdigest()==(H/'price-sha.txt').read_text().strip();pr=json.loads(data)
 tail=gzip.decompress(base64.b64decode(''.join(pp.read_text().strip()for pp in sorted(H.glob('tail-*.b64'))),validate=True));assert hashlib.sha256(tail).hexdigest()==(H/'tail-sha.txt').read_text().strip();pr0=json.loads(tail)
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);exe=t/'physical';subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17','-I',str(H),str(H/'physical.cpp'),'-o',str(exe)],check=True)
  total=Counter();n39=0;steps=0;obs=0;fs=[]
  def work(item):
   k,b,h27,cols=item;B=b+[7,7,8,8,2,4,4,4,5,5,5]
   # The labeled partial native input is sorted at previous stages. A completely specified physical 39-board has unique ordered wing masks and unique last matching: no last-stage quotient needed.
   gen=g['allgr'](B,h27,cols);return k,*core39(g,exe,b,h27,cols,gen,pr0)
  with ThreadPoolExecutor(a.jobs)as pool:
   for k,used,cc,counts,ob in verify(a,(h1,h4),pr,g,exe):
    if k is None:break
    if steps%nn==ii and not a.early_only:fs.append(pool.submit(work,(k,*ob)));obs+=1
    steps+=1
   assert set(pr)==used and steps==318 and counts=={'H20':251,'20to21':69,'H21':324,'21to27':178,'H27':555,'27to39':318},(counts,len(used),len(pr))
   print('CHECKED early',counts,'exact prices',len(used),cc,flush=True)
   for i,f in enumerate(fs):
    k,nr,cc0=f.result();total.update(cc0);n39+=nr
    if i%16==0:print('39 books',i+1,'/',len(fs),'panels',n39,dict(total),flush=True)
  if a.early_only:print('PASS EARLY ONLY; no angular exclusion');return
  assert sum(total.values())==n39
  if nn==1:assert obs==318 and n39==666586 and total[0]==len(pr0)==31
  print('PASS',('FULL'if nn==1 else f'PARTIAL {ii}/{nn}'),obs,'native bases',n39,'39-panels',dict(total),flush=True)
if __name__=='__main__':main()
