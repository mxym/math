"""Finite independent audit of every named site used in the negative-double payment."""
from pathlib import Path
import hashlib,sys,base64,gzip,json,itertools,collections
def check(fork):
 def need(n,h):
  a=(fork/n).read_bytes();assert hashlib.sha256(a).hexdigest()==h;return a
 need('boards.py','c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62')
 ps=json.loads(gzip.decompress(base64.b64decode(need('proof00.txt','91763a7e80c9692d88d4d1f9026bbc6025cb4c8c3cc7fec72eb4d0478bd372c3'))))
 sys.path.insert(0,str(fork));import boards
 gs=list(boards.rec([],list(range(64))));assert len(gs)==len(ps)==778
 counts=collections.Counter();total=0;rim=63
 for (L,g),pf in zip(gs,ps):
  if pf[0]!='left':continue
  es=[boards.blocks[h]for h in (3,4,7,8) if L[h].bit_count()==1]
  counts[len(es)]+=1
  for i in set(v for edge in es for v in edge):
   total+=1;assert i!=0
   x=(i+3)%6; y1=(x-1)%6; y2=(x+1)%6
   T=(i,6+2*i,7+2*i);mask=sum(1<<v for v in T)
   def group(j):return j if j<6 else (j-6)//2
   z=[3*int(v in T)-(g[v]&mask).bit_count()-(-1)**(i+group(v)) for v in range(18)]
   assert z[x]==1 and z[y1]==z[y2]==-1 and -2 not in z
   assert all((g[a]>>b)&1 for a,b in itertools.combinations(T,2))
   for v in T[1:]:
    assert (g[x]>>v)&1==0 and (g[x]&g[v]).bit_count()==1
    assert (g[x]&g[v])&(3<<(6+2*x))
   for y in (y1,y2):
    assert (g[x]>>y)&1 and g[x]&g[y]==0
   assert all(g[a]&rim==1<<group(a) for a in range(6,18))
 assert sum(counts.values())==313 and counts[0]==5 and counts[1]==64 and total==1086
 print('PASS 778 signed parents, 313 retained, all',total,'partial receipt roles:',dict(sorted(counts.items())),flush=True)
if __name__=='__main__':check(Path(sys.argv[1]).resolve())
