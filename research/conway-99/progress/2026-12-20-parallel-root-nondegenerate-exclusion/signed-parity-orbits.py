from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache
C=[(1,12,13),(2,7,5),(4,14,10),(8,3,11),(15,6,9)]
codes=[0,426,836,1689,2133,3106,4122,6817,8896,11276,12340,13379,17155,17456,21888,24681,27030,32901,34136,38406,39264,41217,43536,49346,49708,5763,7224,9305,10901,14433,15382,17065,17818,21546,22946,25027,26684,33729,34332,38210,39460,41541,43348,49512,50054]
# one missing rank2 code appended by the published list below
codes=sorted(set(codes+[22536]))
def rank(rr):
 B={}
 for x in rr:
  while x:
   b=x.bit_length()
   if b in B:x^=B[b]
   else:B[b]=x;break
 return len(B)
def arow(m,x):
 y=0
 for i in range(4):
  if x>>i&1:y^=m>>(4*i)&15
 return y
def pb(m,x,y):return (arow(m,x)&y).bit_count()%2
def mat(f):return sum(f(i,j)<<(4*i+j) for i in range(4) for j in range(4))
def trans(m):return mat(lambda i,j:pb(m,1<<j,1<<i))
rs={m:rank([arow(m,1<<i) for i in range(4)]) for m in codes}
ts={m:trans(m) for m in codes}
def triple_ranks(t):
 a,b,c=t
 rr=[[arow(a,1<<i)<<4|arow(b,1<<i)<<8 for i in range(4)],
     [arow(ts[a],1<<i)|arow(c,1<<i)<<8 for i in range(4)],
     [arow(ts[b],1<<i)|arow(ts[c],1<<i)<<4 for i in range(4)]]
 return all(rank(g)==4 for g in rr) and rank(sum(rr,[]))==8
G=[[i for i in range(5)],[(i+1)%5 for i in range(5)],[(-i)%5 for i in range(5)]]
gcode={}
for m in codes:
 for ga,gb in product(range(3),repeat=2):
  gcode[m,ga,gb]=mat(lambda i,j:pb(m,C[G[ga][i]][0],C[G[gb][j]][0]))
  assert gcode[m,ga,gb] in rs
def images(t):
 a,b,c=t
 yield (ts[a],c,b)
 yield (b,a,ts[c])
 for g in [1,2]:
  yield(gcode[a,g,0],gcode[b,g,0],c)
  yield(gcode[a,0,g],b,gcode[c,g,0])
  yield(a,gcode[b,0,g],gcode[c,0,g])
def orbits():
 seen=set();out=[]
 for t in product(codes,repeat=3):
  if t in seen or not triple_ranks(t):continue
  seen.add(t);stk=[t];k=0
  while stk:
   x=stk.pop();k+=1
   for y in images(x):
    if y not in seen:seen.add(y);stk.append(y)
  out.append((t,k))
 return out
@lru_cache(None)
def unsigned(m):
 if not m:return None
 N={(i,j):[[pb(m,x,y) for y in C[j]] for x in C[i]] for i,j in product(range(5),repeat=2)}
 unk={k for k,v in N.items() if not any(sum(v,[]))}
 while unk:
  old=len(unk)
  for side in [0,1]:
   for b in range(5):
    hit=[k for k in unk if k[side]==b]
    if len(hit)!=1:continue
    v=hit[0]
    N[v]=[[(2 if h==z else 4)-sum(N[k][h][z] for k in N if k[side]==b and k!=v) for z in range(3)] for h in range(3)]
    assert all(sorted(x)==[0,0,2] for x in N[v]) and all(sorted(x)==[0,0,2] for x in zip(*N[v]))
    unk.remove(v)
  assert len(unk)<old
 return N
def run():
 orbs=orbits()
 print(len(orbs),sum(k for t,k in orbs),Counter(tuple(sorted(rs[m] for m in t)) for t,k in orbs),flush=True)
 for t,k in orbs:print(t,k,flush=True)
for m in codes:unsigned(m)
def cn_system(t,show=False,quotas=True,both=True):
 E={}
 pairing={}
 for (g,h),m in zip([(0,1),(0,2),(1,2)],t):
  N=unsigned(m)
  for i,j in product(range(5),repeat=2):
   a,b=5*g+i,5*h+j
   pairing[a,b]=pairing[b,a]=m
   if N is not None:
    v=N[i,j]; E[a,b]=v;E[b,a]=list(map(list,zip(*v)))
 slots={};B={};eqn=0
 def bit(key):
  if key not in slots:slots[key]=2<<len(slots)
  return slots[key]
 def add(r):
  nonlocal eqn
  eqn+=1
  while r>1:
   k=r.bit_length()
   if k in B:r^=B[k]
   else:B[k]=r;return True
  return not r
 def seq(c,a,l):
  return sorted(h for h in range(3) for rep in range(E[c,a][l][h]))
 def mk(c,a,l):
  return bit((c,a,l))
 if quotas:
  for c,l in product(range(15),range(3)):
   for g in range(3):
    if c//5==g:continue
    U=list(range(5*g,5*g+5))
    if any((c,a) not in E for a in U):continue
    for h in range(3):
     r=int(h==l)
     for a in U:
      d,e=seq(c,a,l)
      r^=int(d==h)
      if d!=e and h in (d,e):r^=mk(c,a,l)
     if not add(r):return False,eqn,len(B),len(slots)
 for a,b in combinations(range(15),2):
  diff=a//5!=b//5
  if not both and not diff:continue
  mids=[c for c in range(15) if c//5!=a//5 and c//5!=b//5]
  if any((c,a) not in E or (c,b) not in E for c in mids):continue
  # for a same-group pair the color-projected target is 8J-4I (even)
  v=[[int(diff and (a,b) in E and E[a,b][h][j]%2) for j in range(3)] for h in range(3)]
  for c,l in product(mids,range(3)):
   da,ea=seq(c,a,l); db,eb=seq(c,b,l)
   v[da][db]^=1;v[ea][eb]^=1
   if da!=ea and db!=eb:
    temp=mk(c,a,l)^mk(c,b,l)
    for h,j in product((da,ea),(db,eb)):v[h][j]^=temp
  for h,j in product(range(3),repeat=2):
   if not add(v[h][j]):return False,eqn,len(B),len(slots)
 return True,eqn,len(B),len(slots)
def physical_run():
 orbs=orbits();left=Counter()
 for t,k in orbs:
  parts=cn_system(t);print(t,k,parts,flush=True)
  if parts[0]:left[tuple(sorted(rs[m] for m in t))]+=k
 print('left',left)

if __name__=='__main__': physical_run()
