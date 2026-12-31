"""Explicit from-zero integer check, without an optimizer or externally supplied traces."""
from pathlib import Path as P
import os,sys,collections,hashlib,json,subprocess,tempfile,itertools,importlib.util,numpy as np
here=P(__file__).resolve().parent
def module(n,f):
 s=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def proc(cmd,**kw):return subprocess.run(list(map(str,cmd)),check=True,**kw)
def sha(r):return hashlib.sha256(r).hexdigest()
def buildexe(tmp,src,name,oldsha):
 f=(src/(name+'.cc')).read_bytes();assert sha(f)==oldsha and f.count(b'q==2&&(n<=24')==1
 g=tmp/(name+'.cc');g.write_bytes(f.replace(b'q==2&&(n<=24',b'q==2&&(n==24'));proc(['g++','-std=c++17','-O3',g,'-o',tmp/name])
def check(d,w):
 if w=='mask':assert d is None;return
 cols,lh,b=d;g,y=w;assert g>0 and len(set(i for i,a in y))==len(y)and all(0<=i<len(b)and type(a)is int and a!=0 for i,a in y);yy=dict(y)
 gross=sum(a*b[i]for i,a in y);cap=0
 for c,(lo,hi)in zip(cols,lh):
  price=sum(int(v)*yy.get(i,0)for i,v in c.items());cap+=max(price*lo,price*hi)
 assert gross-cap==g
def both(q,s):assert len(q)==len(s);return ''.join(str(int(x)&int(y))for x,y in zip(q,s))
def thin():
 assert 99+78-22*6==45 and 45+23-42+12==38 and 45+23-28-12==28
 assert 28+23-28-8==15 and 28+23-28+8==31
 assert 45+46+4+4*(-14+6)==63 and 63-14<55
 assert 99+63-110==52 and 52+23-28-16==31
 for b in range(1,7):
  c=6-b;row=[m for m in range(1<<c)if m.bit_count()>=2];mx=-1
  for masks in itertools.combinations_with_replacement(row,b):
   if any((u&v).bit_count()>2 for u,v in itertools.combinations(masks,2)):continue
   if any(sum(bool((r>>i&1) and (r>>j&1))for r in masks)>2 for i,j in itertools.combinations(range(c),2)):continue
   mx=max(mx,sum(x.bit_count()-2 for x in masks))
  assert mx=={1:3,2:2,3:1}.get(b,-1)
def run(tmp,source,atlas,old):
 thin()
 sys.path.insert(0,str(here));import transfer,model
 gen=module('physical_gen',source/'verify.py');transfer.atlas=module('word_atlas',atlas/'atlas.py');pro=list(transfer.prof(2))
 assert pro==[(8,0,0,0),(12,1,2,0),(12,0,2,0),(16,1,4,0),(16,0,4,0)]
 buildexe(tmp,old,'extstage','65de63368c63bbde9f8e38936f9222c1dc93384e402f9ae232dbed22a24d0a84')
 buildexe(tmp,old,'third','f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7')
 from prices import get
 bank=get();cc=collections.Counter();seen=set();openrows=[];gaps=[];canon={};batch=[];tot=0
 def con(name,l):
  if not l:return []
  res=proc([tmp/name],input='\n'.join(l)+'\n',capture_output=True,text=True).stdout.splitlines();assert len(res)==len(l);return res
 def more():
  res=con('extstage',[x[-2]for x in batch]);rem=[]
  for (idx,F,n,G,_,l3),s in zip(batch,res):
   if s in ('FIELD','PAIR'):cc[s]+=1;continue
   assert len(s)==len(n)*(len(n)+1)//2 and set(s)<=set('0123')
   if str(idx)in bank and bank[str(idx)][0]=='p':
    p=bank[str(idx)][1];check(model.build(2,F,n,G,s,pro),p);seen.add(idx);cc['p']+=1
    if p!='mask':gaps.append(p[0])
   else:rem.append((idx,F,n,G,s,l3))
  res=con('third',[x[-1]for x in rem])
  for (idx,F,n,G,s,l3),r in zip(rem,res):
   p=r.split()
   if p[0] in('NONE','EMPTY'):cc[p[0]]+=1;continue
   assert len(p)==3 and p[0]=='LIVE';m=both(s,p[2]);kind,val=bank[str(idx)];cc[kind]+=1;seen.add(idx)
   if kind=='p3':
    check(model.build(2,F,n,G,m,pro),val)
    if val!='mask':gaps.append(val[0])
   else:
    assert kind in ('open','separate')and len(val)==len(pro);allowed=[]
    for ip,y in enumerate(val):
     if y is None:allowed.append(ip);continue
     check(model.build(2,F,n,G,m,pro,ip),y)
     if y!='mask':gaps.append(y[0])
    assert bool(allowed)==(kind=='open')
    if allowed:openrows.append((idx,allowed))
  batch.clear()
 for idx,(C,f,y,z)in enumerate(gen.gen(2)):
  if z:continue
  b=gen.board(C,f,y,z);F=np.array(list(b),int);n=np.array(list(b.values()),int);W=F[:,4:].sum(1)-F[:,:4].sum(1)
  if str(idx)in bank and bank[str(idx)][0]=="open":
   rep=[]
   for k,sg in itertools.product(range(4),(-1,1)):
    J=[(k+sg*i)%4+4*(i//4) for i in range(8)];rep.append(tuple(sorted((tuple(int(f[l])for l in J),int(c))for f,c in b.items()if c)))
   canon[idx]=min(rep)
  assert sum(n)==99 and n@(W==1)==2 and n@(W%2)==12 and n@(W==-2)==18 and min(W)==-2;G=(F.T*n)@F;tail=' '.join(map(str,[*G.flat,*(v for k,f in zip(n,F)for v in(k,*f))]));batch.append((idx,F,n,G,str(len(n))+' 8 '+tail,str(len(n))+' '+tail));tot+=1
  if len(batch)==64:more()
  if tot%4096==0:print(tot,dict(cc),flush=True)
 if batch:more()
 assert seen==set(map(int,bank)) and tot==sum(cc.values())==47471 and min(gaps)>0
 assert dict(cc)==dict(FIELD=28938,PAIR=18441,EMPTY=8,p=42,p3=6,open=36) and sum(len(p)for i,p in openrows)==123
 groups=collections.defaultdict(list)
 for j,v in openrows:groups[canon[j]].append((j,set(v)))
 assert len(groups)==35 and sorted(sorted(j for j,v in t)for t in groups.values()if len(t)>1)==[[1327,1336]]
 assert sum(len(set.intersection(*(v for j,v in t)))for t in groups.values())==121
 assert len(gaps)==105 and min(gaps)==15
 print('D4 35 original orbits, 121 profile orbits; only coincident labels 1327,1336')
 print('END',tot,dict(cc),'profiles',sum(len(p)for i,p in openrows),'integer prices',len(gaps),'min',min(gaps));print('OPEN',json.dumps(openrows,separators=(',',':')))
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as td:run(P(td),*map(P,sys.argv[1:4]))
