from pathlib import Path as P
import sys,hashlib,collections,tempfile,json,importlib.util
import itertools as it,numpy as np
here=P(__file__).resolve().parent
sys.path.insert(0,str(here))
import geometry as geom,outer
def mod(n,f):
 sp=importlib.util.spec_from_file_location(n,f);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v);return v
def run(chart,tools,mid,gen,atlas,dat):
 s=mod('square_chart',chart/'verify.py');proof=mod('build_safe',tools/'verify.py');previous=mod('previous',mid/'verify.py');g=mod('pgen',tools/'transfer.py');g.atlas=mod('kernelgraph',atlas/'atlas.py');pr=list(g.prof(3));bank=previous.fetch(3);live={}
 for j,(tag,prices)in bank.items():
  if tag!='open':continue
  used=set(k for sparse,group in prices for k,gap in group);ps=[p for k,p in enumerate(pr)if k not in used and p[3]==2]
  if ps:live[int(j)]=ps
 assert sum(map(len,live.values()))==21 and sorted(live)==[8993,9931,10633,10963,11306,34871]
 with tempfile.TemporaryDirectory()as t:
  geom.binary=tmp=P(t);proof.buildexe(tmp,gen,'extstage','65de63368c63bbde9f8e38936f9222c1dc93384e402f9ae232dbed22a24d0a84');proof.buildexe(tmp,gen,'third','f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7')
  cnt=collections.Counter();stats=collections.defaultdict(list);gaps=[];used=set()
  for j,arg in enumerate(s.gen(3)):
   if j>max(live):break
   if j not in live:continue
   b=s.board(*arg);B=geom.Ginput(j,b);F,n,G,W,I,E=B;c=(F[:,:4]<0).astype(int);assert not (W[:4]==1).any()
   ed=[(x,y)for x,y in it.combinations(range(4,19),2)if E[I[x],I[y]]&2 and c[I[x]]@c[I[y]]==0]
   cs=sorted({tuple(sorted(tuple(sorted((I[x],I[y])))for x,y in (a,b)))for a,b in it.combinations(ed,2)if not(set(a)&set(b))})
   assert len(cs)==dict(zip(sorted(live),[7,7,7,8,8,7]))[j]
   for w,es in enumerate(cs):
    U,r=geom.frame(*B,es)
    if r is None:cnt['role']+=1;continue
    raw=[es,U.tolist(),r]
    for eps in (1,2):
     id=f'{j}-{w}-{eps}';rec=dat[id];used.add(id);a=outer.model(b,raw,eps)
     if a is None:assert rec=='empty';cnt['empty']+=1;continue
     A,v,h=a
     if isinstance(rec,list):
      gap,pa=rec;d=dict(pa);assert len(d)==len(pa)and all(type(y)is int and y and type(i)is int and 0<=i<len(v)for i,y in pa)
      y=np.array([d.get(k,0)for k in range(len(v))],dtype=np.int64);mx=int(max(abs(y)));assert mx*max(int(np.abs(A).sum()),int(np.abs(v).sum()))*max(1,int(h.max()))<2**62
      assert gap>0 and int(v@y)-int(np.maximum(0,(A.T@y)*h).sum())==gap;gaps.append(gap);cnt['prices']+=1;continue
     assert rec=='open';cnt['open']+=1;stats[j].append((w,eps))
   print('parent',j,'I types',len(cs),'open so far',dict(stats),'counts',dict(cnt),flush=True)
  assert used==set(dat) and dict(stats)=={9931:[(4,1),(4,2),(5,1),(5,2)],34871:[(1,1),(1,2)]};assert dict(cnt)=={'role':17,'prices':48,'open':6} and min(gaps)>0;print('END',dict(stats),dict(cnt),len(gaps),min(gaps),flush=True)
if __name__=='__main__':
 c,tools,m,g,a=map(lambda x:P(x).resolve(),sys.argv[1:6]);run(c,tools,m,g,a,json.loads((here/'prices-base.json').read_text()))
