from pathlib import Path
from collections import Counter
from itertools import combinations
import sys,subprocess,json,hashlib
import links
def run():
 pa=Path(__file__).absolute().parent;f,l=map(Path,sys.argv[1:])
 with f.open() as q:q.readline();_,*words=map(int,q.readline().split())
 bank=json.loads((pa/'prices.json').read_text());C=Counter();gaps=[];rr=[]
 data=l.read_bytes();assert hashlib.sha256(data).hexdigest()=='8a0b456ef176220b981d39ef1dd6d5c68c72f54805cd398dd9cface4359bd1e0';L=data.decode().splitlines()
 import tempfile
 with tempfile.TemporaryDirectory() as tmp:
  exe=Path(tmp)/'dual39';subprocess.run(['c++','-std=c++17','-O3',str(pa/'grid.cpp'),'-o',str(exe)],check=True)
  child=subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
  for i in (18,26,44,50):
   price=dict(bank.get(str(i),{}));M=Counter();pos=0
   def start(ex,r,v):
    base=[h for h,*_ in ex if not(h>>r&1 or h>>v&1)]
    child.stdin.write('m '+str(len(base))+' '+' '.join(map(str,base))+'\n')
   def board(G,Fsd,p,F,ig,ib):
    nonlocal pos
    r,v=[c[0] for c in F];signs=[sum((v==x)<<k for k,v in enumerate(val)) for ss,val in Fsd[2:] for x in (1,-1)]
    child.stdin.write('b '+' '.join(map(str,[r,v]+signs+G))+'\n');child.stdin.flush();q=list(map(int,child.stdout.readline().split()));c,_,o=q[:3];ws=q[3:];assert len(ws)==o and len(ws)==len(set(ws));M[c]+=1
    if c:return
    key=str(ig)+'/'+str(ib);fr=price.pop(key);assert fr[0]=='cert';y=dict(fr[2]);left=[0]*len(ws);b=0;row=0
    def add(m,fl,t):
     nonlocal b,row
     yy=y.pop(row,0);row+=1
     if not yy:return
     b+=t*yy
     for j,h in enumerate(ws):
      if (h&m)==m and (not fl or h&fl):left[j]+=yy
    for t,g in enumerate(G):
     add(1<<t,0,14-g.bit_count())
     for j in range(t):add(1<<t|1<<j,0,2-(g>>j&1)-(g&G[j]).bit_count())
    for (ss,val),fl in zip(Fsd[:2],(3,1<<p[3][0]|1<<p[3][1])):
     P=sum((v==1)<<k for k,v in enumerate(val));N=sum((v==-1)<<k for k,v in enumerate(val))
     for t,g in enumerate(G):add(1<<t,fl,4+4*val[t]+(g&P).bit_count()-(g&N).bit_count())
    add(0,0,60);assert not y
    delta=sum(min(0,c) for c in left)-b;assert delta==fr[1] and delta>0;gaps.append(delta)
   counts=links.process(L[i],words,start,board);expect={18:1973,26:2024,44:3089,50:304}
   assert counts['signed']==expect[i] and not price and sum(M.values())==expect[i];C.update(M);rr.append(list(sorted(M.items())))
   print('PASS edgeless core',i,'complete physical cores',counts['filled'],'39-station completions',counts['signed'],'grid reasons',dict(M),flush=True)
  child.stdin.close();child.wait();assert child.returncode==0
 assert len(gaps)==23 and C[0]==23
 print('PASS four complete cores,',sum(C.values()),'full 39-site physical mother boards and',len(gaps),'exact external prices; min gap',min(gaps))
if __name__=='__main__':run()

