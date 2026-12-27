
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys,json
from itertools import combinations,product
def mother():
 # Caller supplies the public price156, radial170, and 2046-to-129 source-pack directories, in the upstream argument order.
 up,ra,k=map(Path,sys.argv[1:4])
 sp=spec_from_file_location('previous',k/'verify.py');q=module_from_spec(sp);sp.loader.exec_module(q);rec=json.loads((k/'prices.json').read_text());first,second=[q.expand(rec[i])for i in ('first','second')];boards=q.make35()
 bs={i:b for i,b in enumerate(boards)if i not in first and(i not in second or second[i][0]=='physical35')}
 assert len(boards)==2046 and len(bs)==129
 return bs
from itertools import product,combinations
from collections import Counter
def partitions4():
 def rec(a):
  if len(a)==4:yield tuple(a);return
  for k in range(max(a,default=-1)+2):
   if a.count(k)>=2:continue
   yield from rec(a+[k])
 yield from rec([])
def words(m,sz,tau):
 pp=list(partitions4());out=set()
 for a,b in product(pp,repeat=2):
  ed=list(zip(a,b))
  if len(set(ed))!=4:continue
  # The low F3 edge-intersection graph is a matching, because it encodes equality of the remote H representative of each matched C3.
  co=[sum(i!=j and (a[i]==a[j] or b[i]==b[j])for j in range(m))for i in range(m)]
  if max(co)>1:continue
  if m==2 and (a[2]==a[3] or b[2]==b[3]):continue
  ia,ib=Counter(a),Counter(b)
  degree=[(ia[x],ib[y])for x,y in ed]
  if sz==0:
   # Only in m2: both low F3 and tau-4 of the two C4 have an H triangle partner on z. Such a partner is a degree-one endpoint, and edges with partners cannot share partners.
   if m!=2:continue
   rich=[min(d)==1 for d in degree]
   if not all(rich[:m]) or sum(rich[m:])<tau-4:continue
   # On F3 the H partner in N(z) is positive; on a completed C4 it is not. All m=2 F3 H-private endpoints are positive.
   # A C4's degree-one endpoint is automatically distinct from every F3 endpoint if it occurs only once; no further filter.
  out.add((len(ia),len(ib),sum(co)//2))
 return out

def run(bs):
 cir=[p for p in product(range(7),repeat=2)if sum(u*u for u in p)%7==6];mx=[]
 for m,sz,tau in [(2,0,5),(2,0,6),(2,1,5),(2,1,6),(3,1,5),(4,1,4)]:
  W=words(m,sz,tau);out=[]
  for ix,data in bs.items():
   z=next((a,b)for a,b,n in data if (a*a+b*b)%7==1);nm={(a,b):n for a,b,n in data};ab=[(a,b)for a,b in combinations(cir,2)if all((a[i]+b[i]+z[i])%7==0 for i in range(2))]
   assert len(ab)==1;a,b=ab[0]
   if any(x<=nm.get(a,0)and y<=nm.get(b,0)for x,y,_ in W):out.append(ix)
  mins=sorted((x,y)for x,y in {(a,b)for a,b,_ in W}if not any(i<=x and j<=y and(i,j)!=(x,y)for i,j,_ in W));mx.append(len(out))
  print('m,sz,tau',m,sz,tau,'minimal ordered rare stocks',mins,'remaining color populations of 129',len(out),flush=True)
 return mx
if __name__=='__main__':assert run(mother())==[101,101,111,111,108,101];print('PASS all six conditional inventory checks')
