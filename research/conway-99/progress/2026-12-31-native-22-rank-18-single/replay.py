import sys
from itertools import combinations_with_replacement as multisets,product
from collections import Counter,defaultdict
from pathlib import Path
import hashlib,json,subprocess,tempfile
from itertools import combinations
from math import gcd
assert __debug__
here=Path(__file__).resolve().parent
base=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'2026-12-31-matched-octads-joint-population'
for f,h in [('verify.py','cd71e02d8147b3740d635a944cb5477b380a53356f9e82fd970af282e20a7369'),
            ('unique.json','4a3ddb01868d4f8da4b257963cabf06b5b63442144b01ac01eb7308b8f8f8c48'),
            ('outside.json','d74a98c945790a5cd1ba4c1242b57788b1ddc399620e029fa1918bed2c425e78')]:
 assert hashlib.sha256((base/f).read_bytes()).hexdigest()==h
sys.path.insert(0,str(base.resolve()))
import verify as v
sig=sorted(v.orbit(3670))
pairs=[(0,1),(2,5),(3,6),(4,7),(8,11),(9,12),(10,13)]
N=[sum((h==1)<<i for i,h in enumerate(r))for r in v.U]
def parity(x):return x.bit_count()&1
def xor(t):
 z=0
 for i in t:z^=sig[i]
 return z
def tags(d):return sum(parity(d&n)<<i for i,n in enumerate(N))
masks=[sum(1<<i for i in v0) for v0 in product(*pairs)]
classes=Counter(tags(d)for d in masks)
def eligible():
 D=defaultdict(list)
 for u in multisets(range(12),2):D[xor(u)].append(u)
 E=defaultdict(list)
 for u in multisets(range(12),3):E[xor(u)].append(u)
 for mask in classes:
  for t,rows in list(E.items()):
   for a in D[mask^t]:
    for b in E[t^16383]:
     for c in rows:yield a+b+c

def canon():
 valid=set(eligible())
 assert len(valid)==20784
 T=[[sig.index(v.move(s,p))for s in sig]for p in v.group]
 while valid:
  a=min(valid);yield a
  b=set()
  for m in T:
   i=tuple(sorted(m[u] for u in a[:2]))
   j=tuple(sorted(m[u] for u in a[2:5]))
   k=tuple(sorted(m[u] for u in a[5:]))
   b.add(i+j+k);b.add(i+k+j)
  assert b<=valid
  valid-=b
def lift(s):return v.lift([4-9*(s>>i&1)for i in range(14)])
E=[[4-9*(s>>i&1)for i in range(14)]for s in sig]
M=[[int((44-11*v.dot(e,lift(t)))/3)for t in sig]for e in E]
for i in range(12):
 for j in range(12):
  assert M[i][j]==(44-11*v.dot(E[i],lift(sig[j])))/3
def null(M):
 # diagonal pivots for PSD. coefficient directions from symmetric elimination.
 n=len(M)
 a=[r[:] for r in M]
 rows=[[int(i==j)for j in range(n)]for i in range(n)]
 for j in range(n):
  if not a[j][j]:
   assert not any(a[j][j:])
   continue
  for k in range(j+1,n):
   p=a[k][j];q=a[j][j]
   if not p:continue
   for pos in [a,rows]:pos[k]=[q*h-p*l for h,l in zip(pos[k],pos[j])]
   d=gcd(*a[k],*rows[k])
   a[k]=[v//d for v in a[k]];rows[k]=[v//d for v in rows[k]]
 candidate=[r for r,t in zip(rows,a)if not any(t)]
 assert len(candidate)==4
 while True:
  parity={}
  for i,r in enumerate(candidate):
   p=sum((x%2)<<j for j,x in enumerate(r))
   t=1<<i
   while p:
    f=p&-p
    if f not in parity:parity[f]=(p,t);break
    h,u=parity[f];p^=h;t^=u
   if not p:
    new=[sum(candidate[k][j] for k in range(len(candidate))if t>>k&1)for j in range(n)]
    assert all(x%2==0 for x in new)
    candidate[i]=[x//2 for x in new];break
  if len(parity)==len(candidate):break
 for row in candidate:assert not any(sum(x*y for x,y in zip(M[i],row))for i in range(n))
 return candidate
def ranks(A):
 r=0
 while A:
  if any(h[i]<0 for i,h in enumerate(A)):return -1
  h=A[0]
  if h[0]==0:
   if any(h):return -1
   A=[u[1:] for u in A[1:]];continue
  W=[[h[0]*t-u[0]*a for a,t in zip(h[1:],u[1:])] for u in A[1:]]
  d=gcd(*(x for u in W for x in u)) or 1
  A=[[x//d for x in u]for u in W];r+=1
 return r

def mixed(a):
 # Independent of the choice of the core transversal with this parity.
 d=xor(a[:2]+a[5:])
 opts={sum(parity(h&sig[j])<<i for i,j in enumerate(a)) for h in masks if tags(h)==d}
 assert len(opts)==1 and xor(a[2:])==16383
 return opts.pop()

def grams(a,edges):
 H=[row[:]+[4-9*v.at(sig[j],i) for j in a]for i,row in enumerate(v.H)]
 for i,e in enumerate(edges):
  assert not v.at(e,i) and all(v.at(e,j)==v.at(row,i) for j,row in enumerate(edges))
  H.append(E[a[i]]+[22 if i==j else 4-9*v.at(e,j) for j in range(8)])
 return H

def extensions(rows,pop):
 # The two overlapping core octad relations are automatic. Testing all four
 # integral relations, by table lookup, also handles a noncanonical basis.
 shifts=defaultdict(list)
 for i in range(256):
  shifts[tuple(9*sum(d[j+14] for j in range(8)if i>>j&1) for d in rows)].append(i)
 result=[]
 for b in pop:
  want=tuple(2*sum(d)-9*sum(d[j] for j in range(14)if b>>j&1)for d in rows)
  if want not in shifts:return []
  result.extend(b|(i<<14) for i in shifts[want])
 return result

def check(H,ext,pop,price):
 rows=[(16383,m,n) for m,n in pop.items()]
 for j in range(14,22):
  rows.append((1<<j,1<<j,22))
  for i in range(j):
   mask=1<<j|1<<i
   rows.append((mask,mask,1 if H[i][j]==-5 else 8))
 p=[0]*len(ext);rhs=0
 for i,w in price:
  assert 0<=i<len(rows) and type(w)==int
  a,b,h=rows[i];rhs+=h*w
  p=[y+w*((m&a)==b) for y,m in zip(p,ext)]
 assert min(p)>=0 and rhs<0
 return -rhs

def words():
 # Choose the two octads as messages 1,2. If their sum has weight twelve,
 # any positive excess over twelve is on indices outside their plane.
 # Normalize one excess index to 4; all the excess lies in its coset.
 good=[]
 for x in product(range(5),repeat=4):
  if sum(x)!=4:continue
  w=[0,8,8,12]+[12+z for z in x]+[12]*8
  a=[-sum(s*(-1)**parity(i&j) for i,s in enumerate(w))for j in range(1,16)]
  if all(t>=0 and t%8==0 for t in a):good.append(x)
 assert len(good)==4 and all(max(t)==4 for t in good)

def main():
 words()
 x=v.population();v.residual(v.external(x))
 pop={m:n for m,n in zip(v.K,x) if n}
 cases=list(canon());assert len(cases)==486
 data=[str(len(cases))]+[' '.join(map(str,row)) for row in M]
 data+=[' '.join(map(str,(*a,mixed(a))))for a in cases]
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'filter'
  subprocess.run(['c++','-O3','-std=c++17',str(here/'filter.cpp'),'-o',str(exe)],check=True)
  lines=subprocess.check_output([exe],input='\n'.join(data)+'\n',text=True).splitlines()
 assert len(lines)==10340
 prices=json.loads((here/'prices.json').read_text())
 count=Counter();hits=set()
 for line in lines:
  k,pattern,*edges=map(int,line.split())
  assert len(edges)==8 and (k,pattern)not in hits
  hits.add((k,pattern))
  a=cases[k]
  S=[[52 if i==j else M[a[i]][a[j]]-33*v.at(edges[i],j) for j in range(8)]for i in range(8)]
  r=ranks(S);count[r]+=1
  if r!=6:continue
  H=grams(a,edges);rows=null(H)
  Z=[0]
  for u in rows:
   b=sum((c%2)<<i for i,c in enumerate(u))
   Z.extend([m^b for m in Z])
  assert len(set(Z))==16
  if sorted(m for m in Z if m.bit_count()<12)!=[0,255,16131]:
   count['words']+=1;continue
  ext=extensions(rows,pop)
  if not ext:count['empty']+=1;continue
  gap=check(H,ext,pop,prices.pop(f'{k}-{pattern}'))
  print('priced',k,pattern,len(ext),gap,flush=True)
  count['priced']+=1
 assert not prices and count=={-1:8644,4:16,5:450,6:1230,'words':1180,'empty':44,'priced':6}
 print('PASS:',dict(count))
if __name__=='__main__':main()
