"""Check corrected 8-field masks, exact prices, and final 12-field source interfaces."""
from pathlib import Path as P
import inspect,json,sys,tempfile,hashlib,concurrent.futures,subprocess,collections,importlib.util
def compiled(d,k,td,old=False):
 p=d/(k+'.cc');raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()=={'all4':'4f7b1d58cd5ca08a3d85ab9b630fbd870041b3ada5bfcfd288ae0e7cc0ae30b3','extstage':'65de63368c63bbde9f8e38936f9222c1dc93384e402f9ae232dbed22a24d0a84'}[k];assert raw.count(b'q==2&&(n<=24')==1
 new=raw if old else raw.replace(b'q==2&&(n<=24',b'q==2&&(n==24');f=td/(k+str(old)+'.cc');f.write_bytes(new);out=f.with_suffix('');subprocess.run(['g++','-O3','-std=c++17',str(f),'-o',str(out)],check=True);return out
def M(name,p):
 sp=importlib.util.spec_from_file_location(name,p);g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g);return g
def run(exe,x):return subprocess.check_output([exe],input=x,text=True).strip()
def main(d,term,th,td):
 sys.path.insert(0,str(d));g=M('old4',d/'replay.py');H=g.D;raw=list(g.parents());assert len(raw)==3605
 m='assert next(it,None)is None and gap==y[0]>0';s=inspect.getsource(g.price);assert s.count(m)==1;exec(s.replace(m,'assert next(it,None)is None;return gap'),g.__dict__)
 safe=compiled(d,'all4',td);old=compiled(d,'all4',td,True);cheap=set(H['cheap_ids']);gs={};remain=[];heads={}
 for j,r in enumerate(raw):
  F,N,G=g.board(r)
  if j in cheap:
   key=tuple(sum(G,[]))
   if key not in gs:
    ok=False
    for v in H['direct']:
     q=sum(a*b for a,b in zip(v,g.qs));n=sum(a*b*G[i][k] for i,a in enumerate(v)for k,b in enumerate(v))
     if g.forbidden(q,n) and not(abs(q)==2 and n==22):ok=True;break
    gs[key]=ok
   assert gs[key];continue
  remain.append((j,F,N,G))
 assert len(remain)==1458 and len(cheap)==2147
 def visit(row):
  j,F,N,G=row;line=' '.join(map(str,[len(N),*sum(G,[]),*(v for n,f in zip(N,F)for v in(n,*f))]))+'\n';z=run(safe,line).split()
  if z[0] in ('EMPTY','NONE'):return j,z[0],None
  assert z[0]=='LIVE'and len(z[-1])==len(N)*(len(N)+1)//2
  if j in H['open']:
   x=run(old,line).split();assert x[0]=='LIVE'and z[-1]==x[-1],j;return j,'retained',z[-1]
  gap=g.price(H['prices'][str(j)],F,N,z[-1]);assert gap>0,(j,gap);return j,'price',None
 counts=collections.Counter()
 with concurrent.futures.ThreadPoolExecutor(th)as pool:
  for j,k,m in pool.map(visit,remain):
   counts[k]+=1
   if m is not None:heads[j]=m
 assert sorted(heads)==sorted(H['open'])and len(heads)==45;print('PASS reduced census',counts,flush=True)
 # For the two inequivalent terminal populations test their explicit terminal labels;
 # 3267, the published rotation of 3253, is included separately.
 import numpy as np
 sys.path.insert(0,str(term));g2=M('odddomain',term/'domain.py')
 def rawcall(n,data):assert n=='all4';return run(safe,data)
 g2.call=rawcall;ex=compiled(term,'extstage',td);eo=compiled(term,'extstage',td,True)
 for j in (2665,3253,3267):
  tabs=g2.raw(j)[1];assert len(tabs)==8
  for f,n,Ebase in tabs:
   L=len(n);G=(f*n[:,None]).T@f;text=g2.line([L,12,*G.ravel(),*np.c_[n,f].ravel()])
   def normalize(s):
    if s in('PAIR','FIELD'):return b''
    assert len(s)==L*(L+1)//2 and s.isdigit();E=np.zeros((L,L),int);E[np.tril_indices(L)]=list(map(int,s));E+=np.tril(E,-1).T;E&=Ebase
    if any(not E[i,k] for i in range(L)for k in range(i+1)if i!=k or n[i]>1):return b''
    return E.tobytes()
   assert normalize(run(ex,text))==normalize(run(eo,text)),j
  print('PASS twelve-field terminal input',j,len(tabs),flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as td:main(P(sys.argv[1]).resolve(),P(sys.argv[2]).resolve(),int(sys.argv[3])if len(sys.argv)>3 else 1,P(td))
