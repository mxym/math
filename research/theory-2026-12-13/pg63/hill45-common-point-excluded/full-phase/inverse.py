from phase import *
from itertools import permutations,product
def cases(L):
 z=list(vsetup(L))
 c=[]
 for ln in Path(str(L)+'.out').read_text().splitlines():
  t,*a=ln.split()
  if t=='KEEP':c.append(tuple(map(int,a)))
  else:
   j=int(a[0]);assert len(c)==int(a[3])
   if c:yield j,z[j],c
   c=[]
def prepare(pts,E):
 tests=[x for x in Y if 1<=sum(x)<=2 and max(x)==1]
 A=[[dot(p,y)**2%3 for p in pts]for y in tests]
 V=[[dot(p,y)for p in pts]for y in Y]
 extra=[i for i,e in enumerate(E)if e==3]
 Z=[[a[i]for i in extra]for a in A]
 assert rk(Z)==len(extra)
 return A,V,extra,Z
def inds(status):
 i,p,pts,rho,E=status
 pivot=[]
 for n,e in enumerate(E):
  if e in (1,4) and rk([pts[j]for j in pivot]+[pts[n]])>len(pivot):pivot.append(n)
 flex=[n for n,e in enumerate(E)if e in (1,3,4)and n not in pivot]
 return pivot,flex
def decode(item,M,prep,x,z,stats):
 i,p,pts,rho,E=item
 pivot,flex=M;A,V,extra,Z=prep
 d=[0]*77
 assert not x&z and x|z < 1<<len(flex)
 for k,j in enumerate(flex):d[j]=((x>>k)&1)+2*((z>>k)&1)
 assert all(sum(v*w for v,w in zip(d,r))%3==0 for r in zip(*(odd[q]for q in pts)))
 opts=[]
 for k,(e,r,t)in enumerate(zip(E,rho,d)):
  tpl={(0,0):(0,0,0),(1,1):(2,-1,-1),(1,2):(-2,1,1),(3,0):(-3,0,3),(4,1):(-4,2,2),(9,0):(-6,3,3)}[e,r]
  poss=sorted(u for u in set(permutations(tpl))if (u[1]-u[2])%9==3*t)
  assert len(poss)==(3 if e in(3,9)else 1)
  opts.append(poss)
 b0=[0 if E[j]==3 else q[0][0]for j,q in enumerate(opts)]
 rhs=[-sum(v*w for v,w in zip(row,b0))for row in A]
 assert all(q%3==0 for q in rhs)
 sol,rest=basis([r+[(q//3)%3]for r,q in zip(Z,rhs)])
 assert not rest
 for k,u in zip(extra,sol):
  opts[k]=[o for o in opts[k]if o[0]%9==3*u]
  assert len(opts[k])==1
 assert all(sum(t*u for t,u in zip(row,sol))%3==(r//3)%3 for row,r in zip(Z,rhs))
 nine=[k for k,e in enumerate(E)if e==9]
 assert len(nine)<=2
 assert all(len(q)==(3 if j in nine else 1)for j,q in enumerate(opts))
 if nine:assert set(product(*(range(len(opts[k]))for k in nine)))==set(product(range(3),repeat=len(nine)))
 for S in product(*opts):
  stats['whole']+=1
  assert all(sum(s[0]*v for s,v in zip(S,row))%9==0 for row in A)
  n9=''.join(str(S[k].index(-6))for k in nine)
  ck=tuple(sum((s[1]-s[2])*(0,1,-1)[v]for s,v in zip(S,row))%27 for row in zip(*pts))
  if not any(ck):stats['odd9']+=1
  arr=[8+sum(s[t]for s,t in zip(S,f))for f in V]
  assert len(arr)==243 and sum(arr)==72*27
  bad=next(((h,t)for h,t in enumerate(arr)if t not in (0,27)),None)
  if bad is None:
   cells=[y for y,t in zip(Y,arr)if t]
   assert len(cells)==72 and not any(ck)
   assert all(tuple(sum(dot(u,w)==t for u in cells)for t in (0,1,2))==tuple(24+3*v for v in s)for w,s in zip(pts,S))
   stats['yes']+=1
  yield (sol,n9,ck,bad,sha256(repr(arr).encode()).hexdigest(),arr if not bad else [])
def runinv():
 for L in orbits():
  stats=Counter();seen=0;rec=[];ranks=Counter()
  for j,it,C in cases(L):
   prep=prepare(it[2],it[4]);M=inds(it)
   ranks[len(prep[2]),rk(prep[3]),it[4].count(9)]+=len(C)
   for x,z in C:
    seen+=1
    q=list(decode(it,M,prep,x,z,stats))
    n=it[4].count(9)
    assert {r[1]for r in q}=={''.join(v)for v in product('012',repeat=n)}
    rec.append([j,x,z,q])
  data=(json.dumps(rec,separators=(',',':'))+'\n').encode()
  Path(str(L)+'.inv').write_bytes(data)
  print('RANKS',L,sorted(ranks.items()))
  print('RESULT',L,seen,stats,len(data),sha256(data).hexdigest())
 print('PASS')
if __name__=='__main__':runinv()
