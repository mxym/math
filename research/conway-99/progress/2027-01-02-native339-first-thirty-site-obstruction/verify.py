"""Exact dual verification with selected singleton columns and full-mask branch trees."""
from itertools import combinations,product
from pathlib import Path
from collections import defaultdict,Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import rebuild

def bits(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x-=y

def pv(length,entries):
 y=[0]*length
 for j,c in entries:
  assert type(c)==type(j)==int and 0<=j<length and y[j]==0
  y[j]=c
 return y

size=[39]+[4]*6+[2]*3
def pos(i,j):
 assert i<j
 return 10+j*(j-1)//2+i

class Board:
 def __init__(self,g,r,n=30):
  self.g=g;self.n=n
  self.options=[[F[a]for a in bits(t)]for t in r]
  self.pairs=[[2-(g[j]>>k&1)-(g[j]&g[k]).bit_count() if j!=k else 14-g[j].bit_count() for k in range(n)]for j in range(n)]
  for j in range(n):
   for k in range(j):
    assert (g[j]>>k&1)==(g[k]>>j&1) and self.pairs[j][k]>=0
  self.lo=[list(map(min,zip(*row))) for row in self.options]
  self.hi=[list(map(max,zip(*row))) for row in self.options]
  self.ban=[sum(1<<k for k in range(n)if k!=j and not self.pairs[j][k]) for j in range(n)]
  self.req=[sum(1<<i for i in range(n) if self.lo[i][u]==s)for u,s in enumerate(size)]
  self.may=[sum(1<<i for i in range(n) if self.hi[i][u])for u in range(10)]
 def first(self):
  for u,q in enumerate(more):
   for m in C[q]:
    if m&~self.may[u] or (self.req[u]&262143)&~m:continue
    ban=0
    for a in bits(m):ban|=self.ban[a]
    if not ban&m:yield u,m,ban
 def project(self,y):
  n=self.n;g=self.g;pair=self.pairs
  rhs=size+[pair[i][j]for i in range(18)for j in range(i)]
  if n==18:
   y=pv(181,y)
   rhs += [pair[i][i]for i in range(18)]
  else:
   y=pv(709,y)
   rhs += [0]*300+[1]*30+[pair[i][j]for i in range(18,30)for j in range(18)]
   for k,row in enumerate(self.options):
    for f in row:assert y[463+k]>=sum(v*y[163+10*k+u]for u,v in enumerate(f))
  gap=-sum(t*v for t,v in zip(rhs,y))
  assert gap>0
  for u,m,ban in self.first():
   ids=list(bits(m))
   c=y[u]+sum(y[pos(i,j)]for i,j in combinations(ids,2))
   if n==18:
    assert c+sum(y[163+i]for i in ids)>=0
    continue
   c+=sum(y[163+10*i+u]for i in ids)
   stop=0
   for i,h in enumerate(g):
    x=(h&m).bit_count()+(m>>i&1)
    if x>2:break
    if x==2:stop|=1<<i
   else:
    for k in range(18,30):
     must=(self.req[u]>>k)&1
     if ((self.may[u]&~ban)>>k&1) and not stop&(g[k]|(1<<k)):
      d=y[163+10*k+u]+sum(y[493+18*(k-18)+a]for a in ids)
      if must or d<0:c+=d
     elif must:break
    else:assert c>=0
  return gap

 def complete(self):
  g=self.g
  # Columns for possible masks of a vertex in residual class u.
  weights=[(0,0),(-1,0),(0,-1),(-1,0),(0,-1),(-1,0),(0,-1)]+[(-1,-1)]*3
  known=[(1,0),(0,1)]*3+[(0,-1)]*2+ [(-1,0)]*2
  known=known[:6]+known[6:]*3+[(-1,-1)]*12
  def allowed(u,m):
   left=[2-(m>>k&1)-(g[k]&m).bit_count()for k in range(30)]
   if min(left)<0:return False
   targets=tuple(-6-4*v-sum(known[i][j]for i in bits(m))for j,v in enumerate(weights[u]))
   for r in product(range(2),repeat=3):
    singles=[left[i]-r[i%3]for i in range(6)]
    if min(singles)<0:continue
    counts=[14-m.bit_count()-sum(singles)-sum(r),*singles,*r]
    if counts[0]<0:continue
    if any(-sum(r)-sum(singles[j::2])!=targets[j]for j in (0,1)):continue
    if all(sum(max(0,v+q-s)for v,q,s in zip(counts,self.lo[j],size))<=left[j]<=sum(min(v,q)for v,q in zip(counts,self.hi[j]))for j in range(30)):
     return True
   return False
  self.cols=[];self.ub=[];self.subsets=defaultdict(list)
  def emit(u,m,t):
   if t:
    p=t&-t;i=p.bit_length()-1
    if not self.req[u]&p:emit(u,m,t^p)
    emit(u,m|p,(t^p)&~self.ban[i])
   elif m&self.req[u]==self.req[u] and allowed(u,m):
    z=list(bits(m));cap=min([1 if len(z)>2 else size[u]]+[self.hi[i][u] for i in z]+[self.pairs[i][j] for i,j in combinations(z,2)])
    assert cap
    for tri in combinations(z,3):self.subsets[tri].append(len(self.cols))
    rows=[u]+[pos(i,j)for i,j in combinations(z,2)]+[445+10*i+u for i in z]
    self.cols.append([(j,1)for j in rows]);self.ub.append(cap)
  for u,m,ban in self.first():emit(u,m,self.may[u]&~262143&~ban)
  for j,row in enumerate(self.options):
   for f in row:
    self.cols.append([(745+j,1)]+[(445+10*j+u,-a)for u,a in enumerate(f)if a])
    self.ub.append(1)
  self.rhs=size+[self.pairs[j][i]for j in range(30) for i in range(j)]+[0]*300+[1]*30
  self.lb=[0]*len(self.ub)

 def tree(self,p):
  if 'k'in p:
   j=p['k'];m=p['m']
   assert type(j)==type(m)==int and 0<=j<len(self.ub)
   a,b=self.lb[j],self.ub[j];assert a<=m<b
   self.ub[j]=m;t=self.tree(p['l']);self.ub[j]=b
   self.lb[j]=m+1;s=self.tree(p['h']);self.lb[j]=a
   return 1+t[0]+s[0],t[1]+s[1],min(t[2],s[2])
  if 'collision'in p:
   key=tuple(p['collision']);assert sum(self.lb[j]for j in self.subsets[key])>1
   return 1,0,1
  y=pv(775,p['p'])
  val=[sum(y[i]*v for i,v in col)for col in self.cols]
  cost=sum(q*t for q,t in zip(y,self.rhs))
  for t,k in p['t']:
   assert type(k)==int and k>=0 and len(set(t))==len(t)==3 and tuple(t) in self.subsets
   cost+=k
   for z in self.subsets[tuple(t)]:val[z]+=k
  gap=sum(v*(lo if v>=0 else hi)for v,lo,hi in zip(val,self.lb,self.ub))-cost
  assert gap==p['gap'] and gap>0, (gap,p['gap'])
  return 1,1,gap

def run(idx,certs):
 global F,C,more
 more,F,C,rows=rebuild.build(idx)
 bank,openids=certs[f'c18-{idx}.json']
 _,prices,groups=certs[f'px-{idx}.json']
 assert sorted(map(int,groups))==sorted(openids)
 order={};records=Counter();miss=[];least=10**27
 for j,(g,r) in enumerate(rows):
  top=tuple(g[:18])+tuple(r[:18]);new=top not in order
  k=order.setdefault(top,len(order))
  if bank[str(k)]:
   assert str(j) not in groups
   if new:
    gap=Board(g[:18],r[:18],18).project(bank[str(k)])
    least=min(gap,least)
   records['small']+=1
   continue
  b=Board(g,r)
  if groups[str(j)]>=0:
   gap=b.project(prices[groups[str(j)]])
   least=min(gap,least);records['projected']+=1
   continue
  f=f'strict-{idx}-{j}.json';q=f'branch-{idx}-{j}.json'
  assert (f in certs) != (q in certs)
  b.complete()
  if f in certs:
   a=certs[f]
   assert a['id']==idx and a['case']==j and a['sizes']==[775,len(b.ub)]
   n,l=1,1
   cert={'p':a['prices'],'t':a['triples'],'gap':a['gap']}
   records['full']+=1
  else:
   z,u,n,l,cert=certs[q]
   assert z==idx and u==j
   records['split']+=1
  a,d,gap=b.tree(cert)
  assert a==n and d==l
  least=min(least,gap)
  print('verified',idx,j,n,l,gap,flush=True)
 assert len(order)==len(bank)
 print('front',idx,len(rows),len(order),'closed',records,'retained',miss,'minimum gap',least,flush=True)
 assert sum(records.values())==len(rows)>0 and least>0
 return len(rows)

if __name__=='__main__':
 import hashlib,base64,gzip
 here=Path(__file__).resolve().parent
 rebuild.start(sys.argv[1] if len(sys.argv)>1 else here.parent/'2027-01-02-native339-seven-frames')
 goals={373: (592, '1c1e2e6b90cabc50a9f2b158024684553717c9d9231e9da093f585187fc97f37')}
 total=0
 for i,(n,digest) in goals.items():
  raw=gzip.decompress(base64.b64decode(''.join(x.read_text().strip()for x in sorted(here.glob(f'proof-{i}-*.b64'))),validate=True))
  assert hashlib.sha256(raw).hexdigest()==digest
  assert run(i,json.loads(raw))==n
  total+=n
 print("PASS: excluded",list(goals),"with",total,"induced graphs, no remaining board.")

