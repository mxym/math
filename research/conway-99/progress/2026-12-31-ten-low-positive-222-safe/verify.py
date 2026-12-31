"""Retain the Hoffman shell everywhere, checking all low-positive ten-word receipts."""
from pathlib import Path as P
import sys,hashlib,json,collections,tempfile,subprocess,importlib.util,inspect
own=P(__file__).resolve().parent
def run(exe,ss):return subprocess.check_output([exe],input='\n'.join(ss)+'\n',text=True).splitlines()
def comp(d,name,tmp,old=False):
 raw=(d/(name+'.cc')).read_bytes()
 assert hashlib.sha256(raw).hexdigest()=={'third':'f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7','extstage':'65de63368c63bbde9f8e38936f9222c1dc93384e402f9ae232dbed22a24d0a84'}[name]
 assert raw.count(b'q==2&&(n<=24')==1
 f=tmp/(name+str(old)+'.cc');f.write_bytes(raw if old else raw.replace(b'q==2&&(n<=24',b'q==2&&(n==24'))
 exe=f.with_suffix('');subprocess.run(['g++','-O3','-std=c++17',str(f),'-o',str(exe)],check=True);return exe
def main(tmp):
 d=P(sys.argv[1]).resolve();sys.path.insert(0,str(d));spec=importlib.util.spec_from_file_location('upstream',d/'verify.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 fn=g.forbid;g.forbid=lambda q,n:False if abs(q)==2 and n==22 else fn(q,n)
 old='assert dot(dual,B)-pay==y[0]>0';src=inspect.getsource(g.price);assert src.count(old)==1;exec(src.replace(old,'return dot(dual,B)-pay'),g.__dict__)
 repl={(t,j):vv for t,j,vv in json.loads((own/'direct-replacements.json').read_text())};assert len(repl)==6 and sum(len(y)for y in repl.values())==29
 ext=comp(d,'extstage',tmp);new=comp(d,'third',tmp);prior=comp(d,'third',tmp,True)
 for t in (2,3):
  b=g.bank[str(t)];bs={};total=0;dirs=0
  for j,r in enumerate(g.parents(t)):
   total+=1;s,n,G=g.board(r)
   if str(j)in b['direct']:
    ids=b['direct'][str(j)].copy()
    for z,(idx,q,v)in repl.get((t,j),[]):
     assert v<11*abs(q);ids[z]=idx
    W,X,Y=g.moments(t,s,n,G);g.direct(t,W,X,Y,G,ids);dirs+=1
   else:bs[j]=(s,n,G)
  assert total=={2:10662,3:6768}[t] and dirs==len(b['direct'])
  def line(row,ext):
   s,n,G=row;return ' '.join(map(str,[len(n),*([8]if ext else []),*sum(G,[]),*(v for k,f in zip(n,s)for v in(k,*f))]))
  res=run(ext,[line(row,True)for row in bs.values()]);assert len(res)==len(bs);z=collections.Counter();kept=[];gaps=[]
  for (j,(s,n,G)),w in zip(bs.items(),res):
   if w in('FIELD','PAIR'):z[w]+=1;continue
   assert w.isdigit()and len(w)==len(n)*(len(n)+1)//2
   if j in b['open']:z['open']+=1;kept.append(j);continue
   gap=g.price(t,s,n,G,w,b['pay'][str(j)]);assert gap>0;gaps.append(gap);z['price']+=1
  assert kept==b['open'];print('pair',t,total,dirs,z,'minimum price',min(gaps),flush=True)
  rows=[line(bs[j],False)for j in kept];a=run(prior,rows);b2=run(new,rows);assert len(a)==len(b2)==len(rows)
  live=[]
  for j,ao,an in zip(kept,a,b2):
   old=ao.split();fix=an.split();assert old[0]==fix[0]
   if j=={2:4132,3:221}[t]:assert fix[0]=='EMPTY';continue
   assert fix[0]=='LIVE'and old[-1]==fix[-1];live.append(j)
  assert len(live)=={2:8,3:16}[t];print('triple',t,len(rows),len(live),'all masks identical',live,flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as td:main(P(td))
