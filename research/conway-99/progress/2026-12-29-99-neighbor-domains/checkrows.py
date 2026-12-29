"""Independent integer replay: choose a whole equality and enumerate its prescribed subset. No scipy/C++."""
import sys,itertools,math,collections,time
from pathlib import Path
U=(1<<99)-1
def bits(m):
 while m:t=m&-m;yield t.bit_length()-1;m-=t
def readboard(path):
 with open(path) as f:
  for s in f:
   if not s.startswith("board "):continue
   def get():
    v=list(map(int,next(f).split()));return [(h<<64)|l for h,l in zip(v[::2],v[1::2])]
   rows=[get() for _ in range(99)];ff=[get()for _ in range(4)]
   yield s.strip(),[z[0] for z in rows],[z[1] for z in rows],[(z[2*j],z[2*j+1],2-j)for j in range(2)for z in ff]
def exact(y,L,H,F):
 def val(p,n,s):return (p&s).bit_count()-(n&s).bit_count()
 u=H[y]^L[y];v=L[y];tar=[(U,0,14)]+[(L[h],0,14 if h==y else 2-((v>>h)&1)) for h in range(99) if L[h]==H[h]]+[(p,n,-2*q-4*((p>>y&1)-(n>>y&1)))for p,n,q in F]
 rules=[(a&u,b&u,t-val(a,b,v)) for a,b,t in tar]
 ans=set()
 def go(z,un):
  best=10**100;choose=None
  for a,b,t in rules:
   ar=a&un;br=b&un; k=(ar|br).bit_count();s=t-val(a,b,z)+br.bit_count()
   if s<0 or s>k:return
   if k==0:continue
   if s==0 or s==k:return go(z|(ar if s else br),un^(ar|br))
   w=math.comb(k,s)
   if w<best:best=w;choose=(ar,br,s)
  if not un:
   a=v|z
   if all((L[h]&a).bit_count()<=2-(a>>h&1)<=(H[h]&a).bit_count() for h in range(99) if h!=y):ans.add(a)
   return
  assert choose;ar,br,s=choose;c=ar|br
  if best>80:
   j=c&-c;go(z|j,un^j);go(z,un^j);return
  for selected in itertools.combinations(bits(c),s):
   take=sum(1<<j for j in selected)^br
   go(z|take,un^c)
 go(0,u);return ans
def verify(board,steps):
 h,L,H,F=board;D={};dead=False
 for y,k,n,d in steps:
  assert not dead and k==(L[y]^H[y]).bit_count()and n==14-L[y].bit_count()
  cand=exact(y,L,H,F)
  def consistent(w):
   if y in D and w not in D[y]:return False
   for j,S in D.items():
    if j==y:continue
    a=w>>j&1
    if not any((u>>y&1)==a and (u&w).bit_count()==2-a for u in S):return False
   return True
  assert not any(consistent(w) for w in cand-d),(h,y,k,len(cand),len(d))
  D[y]=d
  if not d:dead=True;continue
  lo=U;hi=0
  for w in d:lo&=w;hi|=w
  for i in bits(lo&~L[y]):
   if not(H[y]>>i&1):dead=True
   L[i]|=1<<y;L[y]|=1<<i
  for i in bits(H[y]&~hi):
   if L[y]>>i&1:dead=True
   H[i]&=~(1<<y);H[y]&=~(1<<i)
 assert dead,h
def steps(path):
 cur=[]
 for ln in Path(path).read_text().splitlines():
  z=ln.split()
  if not z:continue
  if z[0]=='BOARD':
   if cur:yield cur
   cur=[]
  if z[0]=='D':
   y,k,t,n,*a=map(int,z[1:]);d={(x<<64)|j for x,j in zip(a[::2],a[1::2])};assert len(d)==n
   cur.append((y,k,t,d))
 if cur:yield cur
if __name__=='__main__':
 t=time.time();m=0;n=0
 for bb,ss in zip(readboard(sys.argv[1]),steps(sys.argv[2]),strict=True):
  verify(bb,ss);m+=len(ss);n+=1
 print('PASS',n,'literal signed boards;',m,'complete row implications; time',round(time.time()-t,2))
