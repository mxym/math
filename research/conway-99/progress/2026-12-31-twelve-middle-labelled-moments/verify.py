"""Shared source replay for the three-, four-, and five-positive layers of the twelve-word."""
from pathlib import Path
import sys,tempfile,hashlib,gzip,base64,json,collections,itertools
import importlib.util,numpy as np
h=Path(__file__).resolve().parent
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def fetch(t):
 n,raw,ziph,stats=json.loads((h/f't{t}.json').read_text());s=base64.b64decode(b''.join((h/f't{t}-{i:02d}.b64').read_bytes().strip()for i in range(n)),validate=True)
 assert hashlib.sha256(s).hexdigest()==ziph;b=gzip.decompress(s);assert hashlib.sha256(b).hexdigest()==raw;return json.loads(b)
def audit(t,ps,d,bank):
 src,model,proof,g,tmp=d;cnt=collections.Counter();seen=set();openr={};canon={};scores=[];tot=0;batch=[]
 def shell(n,rows):
  if not rows:return []
  a=proof.proc([tmp/n],input='\n'.join(rows)+'\n',capture_output=True,text=True).stdout.splitlines();assert len(a)==len(rows);return a
 def batchit():
  rem=[]
  for (j,F,n,G,line,line3),v in zip(batch,shell('extstage',[r[-2]for r in batch])):
   if v in ('FIELD','PAIR'):cnt[v]+=1;continue
   assert len(v)==len(n)*(len(n)+1)//2 and set(v)<=set('0123')
   if str(j)in bank and bank[str(j)][0]=='p':
    y=bank[str(j)][1];proof.check(model.build(t,F,n,G,v,ps),y);cnt['p']+=1;seen.add(j)
    if y!='mask':scores.append(y[0])
   else:rem.append((j,F,n,G,v,line3))
  for (j,F,n,G,v,line3),ans in zip(rem,shell('third',[r[-1]for r in rem])):
   row=ans.split()
   if row[0]in('EMPTY','NONE'):cnt[row[0]]+=1;continue
   assert row[0]=='LIVE'and len(row)==3;m=proof.both(v,row[2]);kind,data=bank[str(j)];seen.add(j);cnt[kind]+=1
   if kind=='p3':
    proof.check(model.build(t,F,n,G,m,ps),data)
    if data!='mask':scores.append(data[0])
    continue
   assert kind in('open','separate');cols,bounds,b=model.build(t,F,n,G,m,ps);ng=len(ps);vcols=cols[-ng:];assert list(bounds[-ng:])==[(0,1)]*ng;left=set(range(ng));dcols=list(zip(cols[:-ng],bounds[:-ng]))
   for sparse,claimed in data:
    y=dict(sparse);assert len(y)==len(sparse)and all(0<=i<len(b)and type(v)is int and v for i,v in sparse)
    def dot(c):return sum(y.get(i,0)*int(v)for i,v in c.items())
    gross=sum(int(b[i])*v for i,v in sparse);cost=0
    for c,(l,u) in dcols:
     d=dot(c);cost+=max(d*int(l),d*int(u))
    for k,gap in claimed:
     assert k in left and gap>0 and gap==gross-cost-max(dot(vcols[k]),0);left.remove(k);scores.append(gap)
   assert bool(left)==(kind=='open')
   if left:openr[j]=left
  batch.clear()
 for j,(C,f,y,z)in enumerate(src.gen(t)):
  if z:continue
  b=src.board(C,f,y,z);F=np.asarray(list(b),int);n=np.asarray(list(b.values()),int);G=(F.T*n)@F;w=F[:,4:].sum(1)-F[:,:4].sum(1);assert sum(n)==99 and n@(w==1)==t and n@(w%2)==12 and n@(w==-2)==16+t and min(w)==-2
  if str(j)in bank and bank[str(j)][0]=='open':
   ors=[]
   for s,r in itertools.product((1,-1),range(4)):
    ix=[(r+s*i)%4+4*(i//4)for i in range(8)];ors.append(tuple(sorted((tuple(f[k]for k in ix),c)for f,c in b.items())))
   canon[j]=min(ors)
  tail=' '.join(map(str,[*G.flat,*(v for k,f in zip(n,F)for v in(k,*f))]));batch.append((j,F,n,G,f'{len(n)} 8 '+tail,f'{len(n)} '+tail));tot+=1
  if len(batch)==64:batchit()
  if tot%4096==0:print('progress',t,tot,sorted(cnt.items()),flush=True)
 if batch:batchit()
 assert tot==sum(cnt.values())=={3:36823,4:23089,5:11188}[t]and seen==set(map(int,bank))and min(scores)>0
 D=collections.defaultdict(list)
 for j,S in openr.items():D[canon[j]].append((j,S))
 print('END',t,tot,sorted(cnt.items()),'unreduced profiles',sum(map(len,openr.values())),'D4',len(D),sum(len(set.intersection(*(S for j,S in L)))for L in D.values()),'checked strict inequalities',len(scores),'min',min(scores),flush=True)
 print('OPEN',sorted(openr),'nontrivial D4',[sorted(j for j,S in L)for L in D.values()if len(L)>1],flush=True)
if __name__=='__main__':
 s,one,two,old=map(lambda x:Path(x).resolve(),sys.argv[1:5]);dims=list(map(int,sys.argv[5:]))or[3,4,5];assert all(i in(3,4,5)for i in dims);sys.path.insert(0,str(s));g=load('transfer',s/'transfer.py');sys.modules['transfer']=g;model=load('mid_model',s/'model.py');proof=load('proof_core',s/'verify.py');src=load('c1_chart',one/'verify.py');g.atlas=load('word_atlas',two/'atlas.py')
 with tempfile.TemporaryDirectory() as td:
  tmp=Path(td);proof.buildexe(tmp,old,'extstage','65de63368c63bbde9f8e38936f9222c1dc93384e402f9ae232dbed22a24d0a84');proof.buildexe(tmp,old,'third','f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7')
  for t in dims:audit(t,list(g.prof(t)),(src,model,proof,g,tmp),fetch(t))
