from pathlib import Path
from collections import Counter
import argparse,json,hashlib
def bits(x):
 while x:
  z=x&-x;yield z.bit_length()-1;x-=z
def parse(line):
 it=iter(map(int,line.split()));j,i,a,b,J,I,N,r,s,c,d,T=[next(it) for _ in range(12)]
 v=[tuple(next(it) for _ in range(16)) for _ in range(2)];g,k,w,W=[[next(it) for _ in range(N)] for _ in range(4)]
 l,m=[[next(it) for _ in range(32)] for _ in range(2)]
 e=[tuple(next(it) for _ in range(4)) for _ in range(T)];assert next(it,None) is None
 assert (j,J,a,b,N)==(1,0,2,3,26)
 return i,I,N,(r,s,c,d),v,g,k,w,W,l,m,e
def rows(inp,deckwords):
 i,I,N,rot,v,g,k,w,W,l,m,ex=inp;K=len(ex);allm=(1<<N)-1
 native=[sum(1<<i for i in P) for P in v];wm=[[sum(1<<P[b] for b in bits(q)) for q in deckwords] for P in v]
 neg=[sum(1<<u for u in range(N) if h[u]<0) for h in (w,W)]
 nv=K;tops=[h[3] for h in ex];D={}
 for u in range(N):
  if k[u]==allm:continue
  s,=[a for a in (0,1) if not native[a]>>u&1]
  def valid(z):
   if z&k[u]!=g[u]&native[s]:return False
   h=z|g[u]
   return all(not(val[u]<0 and any(g[t]&h&ng for t in bits(h&ng))) for ng,val in zip(neg,(w,W)))
  V=[z|g[u] for z in wm[s] if valid(z)];D[u]=[(nv+j,z) for j,z in enumerate(V)];nv+=len(V);tops.extend([1]*len(V))
 def gen():
  for ls in D.values():yield Counter({a:1 for a,_ in ls}),1
  for s,pop in enumerate((l,m)):
   for cls,num in enumerate(pop):
    if num:yield Counter({a:1 for a,h in enumerate(ex) if h[s+1]==cls}),num
  for u in range(N):
   iu=list(bits(allm^k[u]));ls=D.get(u,[])
   for j in iu:
    if j<=u:continue
    C=Counter({a:1 for a,h in ls if h>>j&1})
    C.subtract(a for a,h in D[j] if h>>u&1);yield C,0
   C=Counter({a:1 for a,(h,*_) in enumerate(ex) if h>>u&1})
   C.update(a for a,h in ls for j in iu if h>>j&1);yield C,14-g[u].bit_count()
   for s,P in enumerate((tuple(range(4)),rot)):
    ng=neg[s];val=(w,W)[s];assert all(k[u]>>j&1 for j in P)
    C=Counter({a:1 for a,h in enumerate(ex) if h[0]>>u&1 and h[1+s]<16})
    C.update(a for a,h in ls for j in iu if h>>j&ng>>j&1)
    yield C,4+4*val[u]+sum(g[u]>>j&1 for j in P)-(g[u]&ng).bit_count()
  for u in range(N):
   for j in range(u):
    C=Counter({a:1 for a,(h,*_) in enumerate(ex) if h>>u&h>>j&1})
    if not k[u]>>j&1:C.update(a for a,h in D[u] if h>>j&1)
    for t in range(N):
     u0=k[u]>>t&1;j0=k[j]>>t&1
     if u0 and j0:continue
     if u0:
      if g[u]>>t&1:C.update(a for a,h in D[j] if h>>t&1)
     elif j0:
      if g[j]>>t&1:C.update(a for a,h in D[u] if h>>t&1)
     else:C.update(a for a,h in D[t] if h>>u&h>>j&1)
    yield C,2-(g[u]>>j&1)-(g[u]&g[j]).bit_count()
 return tops,gen()
def main():
 pp=argparse.ArgumentParser();pp.add_argument('input',type=Path);pp.add_argument('ledgers',type=Path);pp.add_argument('prices',type=Path);a=pp.parse_args()
 with a.input.open() as f:f.readline();N,*words=map(int,f.readline().split())
 assert N==len(words)==113 and hashlib.sha256(a.ledgers.read_bytes()).hexdigest()=='b213a945634494cd413d5ee1ea6ffd1c0cc419a81f91c81104857b44d24f6cc2'
 cert=json.loads(a.prices.read_text());alltab=Counter();stay=Counter();rech=[]
 for t,line in enumerate(a.ledgers.read_text().splitlines()):
  board=parse(line);typ=tuple(board[:2]);alltab[typ]+=1
  if str(t) not in cert:stay[typ]+=1;continue
  P=cert[str(t)];Y=dict(P['pr']);tops,R=rows(board,words);price=[0]*len(tops);rhs=0
  for ix,(C,v) in enumerate(R):
   c=Y.pop(ix,0)
   if c:
    rhs+=c*v
    for k,x in C.items():price[k]+=c*x
  assert not Y
  delta=sum(min(0,x)*b for x,b in zip(price,tops))-rhs
  assert delta==P['sl'] and delta>0;rech.append(delta)
 assert alltab==Counter({(10,41):24,(10,95):48,(34,40):16,(34,94):32,(34,126):16})
 assert stay==Counter({(10,41):8,(10,95):20}) and len(rech)==108
 print('PASS all 136 paired ledgers; 108 strict box separators; minimum gap',min(rech),'retained',dict(stay))
if __name__=='__main__':main()
