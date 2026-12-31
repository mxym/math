"""Replay the named physical parents via the previously published full 26-site enumeration."""
from pathlib import Path
import sys,tempfile,hashlib,base64,zlib,json,os,subprocess,collections
import numpy as np
P=Path;HOME=P(__file__).resolve().parent
def proof(ids,t,old,three,pole,chart,opp,core,sevens,row):
 sys.path.insert(0,str(old));sys.path.insert(0,str(three));import general,sources,rows,columns
 sources.IDS=tuple(ids);sources.make(t,pole,chart,opp,core,sevens,row);import cores
 for i in ids:general.write(t,i,rows.prepare(i,cores),rows.deck)
 for n,src in [('enum',old/'enumerate.cc'),('signs',three/'signs.cc'),('outside',three/'outside.cc')]:
  subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',str(three),str(src),'-lgmpxx','-lgmp','-o',str(t/n)],check=True)
 os.chdir(t)
 for i in ids:
  manifest=json.loads((HOME/f'prices-{i}.json').read_text());s=base64.b64decode(''.join((HOME/f'prices-{i}-{k:02}.b64').read_text().strip()for k in range(manifest['parts'])),validate=True)
  assert len(s)==manifest['bytes']and hashlib.sha256(s).hexdigest()==manifest['sha256'];prices=json.loads(zlib.decompress(s));assert [r[0]for r in manifest['ledger']]==[4,5,6]
  src=f'e2class-{i}.in'
  for e,ng,nq,tar,mg in manifest['ledger']:
   geom=subprocess.run(['./enum',f'general-o-{i}.in',f'uk-{i}.in',src,str(e)],capture_output=True,check=True);assert len(geom.stdout.splitlines())==ng and b'budget 0 'in geom.stderr.splitlines()[-1]
   heads=subprocess.run(['./signs',src],input=geom.stdout,capture_output=True,check=True).stdout.splitlines();assert len(heads)==nq;ct=collections.Counter();lo=None
   for a in range(0,nq,64):
    block=heads[a:a+64];tariff=subprocess.run(['./outside',src,str(e)],input=b'\n'.join(block)+b'\n',capture_output=True,check=True);rr=iter(tariff.stdout.splitlines())
    for j,head in enumerate(block,a):
     tag,index,size=next(rr).split();assert int(index)==j-a+1
     if tag==b'CUT':ct['direct']+=1;continue
     assert tag==b'LIVE';nn=int(size);ps=np.array([list(map(int,next(rr).split()))for k in range(nn)]);g=np.fromstring(head.decode(),sep=' ',dtype=int);A,b,h=columns.matrix(i,g,ps,e);weights=prices[str(e)][str(j)];yy=np.zeros(len(b),np.int64)
     assert len(b)<2000 and len(h)<50000
     for v,x in weights:assert 0<=v<len(b)and abs(x)<10**7;yy[v]=x
     gap=sum(int(a)*int(w)for a,w in zip(b,yy))-sum(max(0,int(w))*int(a)for w,a in zip(yy@A,h));assert gap>0,(i,e,j,gap)
     lo=gap if lo is None else min(lo,gap);ct['column']+=nn;ct['terms']+=len(weights);ct['price']+=1
    assert next(rr,None)is None
   assert ct==tar and lo==mg;print('physical parent',i,e,ng,nq,dict(ct),'minimum',lo,flush=True)
  print('EXCLUDED',i,'at internal edge counts 4, 5 and 6',flush=True)
if __name__=='__main__':
 assert len(sys.argv)in (8,9);v=[P(s).resolve()for s in sys.argv[1:]];sel=os.environ.get('CONWAY12_SELECT','all');assert sel in ('all','2959','2978');ids=[int(sel)]if sel!='all' else[2959,2978]
 if len(v)==7:v.append(None)
 with tempfile.TemporaryDirectory()as t:proof(ids,P(t),*v)
