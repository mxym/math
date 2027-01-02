"""Regenerate every marked two-edge graph and exact high-cross leaf price."""
from itertools import permutations,product
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,json,hashlib,base64,lzma
P=Path(__file__).resolve().parent
r=(43,86,89,101,149,172,178,202)
D=[sum(((q>>i)&1)<<(8+j)for j,q in enumerate(r))for i in range(8)]+list(r)
def bt(m):return [i for i in range(m.bit_length())if m>>i&1]
bc=int.bit_count
def mask(a):return sum(1<<i for i in a)
au=[];sw=[];rr=[a>>8 for a in D[:8]]
for p in permutations(range(8)):
 b=[mask(p[i]for i in bt(v))for v in r]
 if all(v in r for v in b):au.append(p+tuple(8+r.index(v)for v in b))
 if all(v in rr for v in b):sw.append(tuple(8+i for i in p)+tuple(rr.index(v)for v in b))
assert len(au)==len(sw)==8
for a in au+sw:
 assert len(set(a))==16 and all(bool(D[i]>>j&1)==bool(D[a[i]]>>a[j]&1)for i in range(16)for j in range(16))
pin=sorted({min(tuple(a[x]for x in (i,j,k,l))for a in au)for i,j in permutations(range(8),2)for k,l in permutations(range(8,16),2)if D[i]>>l&1 and D[j]>>k&1 and not(D[i]>>k&1 or D[j]>>l&1)})
K={i for i,p in enumerate(pin)if bc(D[p[0]]&D[p[1]])==bc(D[p[2]]&D[p[3]])==2}
assert len(pin)==38 and K=={10,11,13,14,18,19,22,24,26,27}
def canon(x):return min(tuple(a[i]for i in x)for a in (au if x[0]<8 else sw))
def keys(f,g):
 gv=(g[0],g[2],g[1],g[3])
 for exchange in range(2):
  for a,b in product(range(2),repeat=2):
   q=[((i^a)<<1)|(j^b)for i,j in product(range(2),repeat=2)]
   ff0,gg0=(gv,f)if exchange else(f,gv)
   if exchange:q=[((i&1)<<1)|(i>>1)for i in q]
   ff=tuple(ff0[i]for i in q);gg=tuple(gg0[i]for i in q)
   gg=(gg[0],gg[2],gg[1],gg[3])
   yield pin.index(canon(ff))*38+pin.index(canon(gg))
G={38*i+j:tuple(sorted(set(keys(pin[i],pin[j]))))for i,j in product(range(38),repeat=2)}
assert len(G)==1444 and all(k in v for k,v in G.items())and all(G[j]==v for v in G.values()for j in v)
L=sorted({v[0]for v in G.values()});assert len(L)==210
def row(x):return ' '.join(map(str,x))
header=[D,[len(pin)],*pin]
raw=('\n'.join(map(row,header+[[k]for k in L]))+'\n').encode()
with TemporaryDirectory()as td:
 p=Path(td);front=p/'front';census=p/'census'
 subprocess.run(['g++','-std=gnu++17','-O3',str(P/'front.cpp'),'-o',str(front)],check=True)
 data=subprocess.check_output([front],input=raw)
 assert hashlib.sha256(data).hexdigest()=='9e7c84dc63f787615e7c1239a508d5bd4637215c5cfcb24a0fe8c2e15a8aef4d'
 boards=[];pending=[];seen=[];tot=[0]*7
 for line in data.decode().splitlines():
  tag,*v=line.split();v=list(map(int,v))
  if tag=='BOARD':
   assert len(v)==28;pending.append(v);continue
  assert tag=='END' and len(v)==8
  key,*c=v;assert c[2]==0 and len(pending)==c[-1]
  seen.append(key);boards.extend([key,*u]for u in pending);pending.clear()
  tot=[a+b for a,b in zip(tot,c)]
 assert seen==L and not pending and tot==[379703,175714,0,5285,3648,993,473]
 assert len(boards)==473
 braw=('\n'.join(map(row,boards))+'\n').encode()
 assert hashlib.sha256(braw).hexdigest()=='4e0dd84461156c7798a627c320839094ebc7408b5602c7bda7627ff70c437470'
 print('FRONT',len(G),len(seen),tot,flush=True)
 raw=('\n'.join(map(row,header+boards))+'\n').encode()
 subprocess.run(['g++','-std=gnu++17','-O3',str(P/'census.cpp'),'-o',str(census)],check=True)
 data=subprocess.check_output([census],input=raw)
assert hashlib.sha256(data).hexdigest()=='757c6721c266f42e9abded89bf4085287a367c52bb4dc7fa760cafc95ba8d2d8'
manifest=json.loads((P/'prices-manifest.json').read_text())
blobs=sorted(P.glob('prices-*.b64'));assert len(blobs)==manifest['shards']
b=lzma.decompress(base64.b64decode(''.join(x.read_text().strip()for x in blobs),validate=True))
assert len(b)==manifest['json_bytes'] and hashlib.sha256(b).hexdigest()==manifest['json_sha256']
prices=json.loads(b);assert len(prices)==473
it=iter(data.decode().splitlines());seen=[];terms=totalcols=totalnodes=totalleaves=maxdep=0;gaps=[]
for line in it:
 tag,n,r,w,v=line.split();assert tag=='MAT';n,r,w,v=map(int,(n,r,w,v));m=r+w+v
 z=list(map(int,next(it).split()));assert len(z)==2*n
 masks=z[::2];ub=z[1::2];assert len(set(masks))==n and all(c>0 for c in ub)
 rhs=[];rows=[]
 for i in range(m):
  z=list(map(int,next(it).split()));b,c=z[:2];rhs.append(b)
  if i<r:
   assert len(z)==2+c;row0=[(j,1)for j in z[2:]]
  else:
   assert len(z)==2+2*c;row0=list(zip(z[2::2],z[3::2]))
  assert all(0<=j<n and c>0 for j,c in row0) and len({j for j,c in row0})==len(row0)
  rows.append(row0)
 idx,key,yes,a,b,c,d=map(int,next(it).split());assert [idx,key,yes,a,b,c,d]==[len(seen),boards[len(seen)][0],1,1,1,1,0]
 k0,k1,n0,m0,tree=prices[idx];assert [k0,k1,n0,m0]==[idx,key,n,m]
 seen.append(key);nodes=leaves=nt=dep=0;gmin=10**20
 def prove(tree,lo,hi,depth):
  global nodes,leaves,nt,dep,gmin
  nodes+=1;dep=max(dep,depth)
  tag,*a=tree
  if tag=='bounds':assert not a and any(l>h for l,h in zip(lo,hi));return
  assert all(l<=h for l,h in zip(lo,hi))
  if tag=='b':
   j,k,x,y=a;assert 0<=j<n and isinstance(k,int)
   h=list(hi);h[j]=min(h[j],k);prove(x,lo,h,depth+1)
   l=list(lo);l[j]=max(l[j],k+1);prove(y,l,hi,depth+1)
   return
  assert tag=='p';gap,z=a;assert len(z)==m and all(isinstance(t,int)for t in z)and all(t>=0 for t in z[r+w:])
  a=[0]*n;b=0
  for i,t in enumerate(z):
   if t:
    nt+=1;b+=t*rhs[i]
    for j,c in rows[i]:a[j]+=t*c
  g=sum(min(l*c,h*c)for l,h,c in zip(lo,hi,a))-b
  assert g==gap>0,(idx,key,g,gap)
  leaves+=1;gmin=min(gmin,g)
 prove(tree,[0]*n,ub,0)
 assert leaves>0
 terms+=nt;totalcols+=n;totalnodes+=nodes;totalleaves+=leaves;maxdep=max(maxdep,dep);gaps.append(gmin)
 print(idx,key,n,m,nodes,leaves,nt,gmin,flush=True)
assert len(seen)==473
print('PASS',len(seen),totalcols,totalnodes,totalleaves,terms,maxdep,min(gaps))
