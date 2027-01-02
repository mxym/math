"""All 24 low-cross boards, generated from the ordinary C8 support."""
from itertools import permutations,product
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,json,hashlib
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
G={38*i+j:tuple(sorted(set(keys(pin[i],pin[j]))))for i,j in product(K,repeat=2)}
assert all(k in v for k,v in G.items())and all(G[j]==v for v in G.values()for j in v)
L=sorted({v[0]for v in G.values()})
assert L==[390,391,393,394,398,399,402,406,429,431,432,436,437,507,508,512,513,516,546,550,551,702,703,741]
def board(f,g):
 n=4;A=[0]*28;F=[]
 for sh,p in enumerate((f,g)):
  loc={v:i if not sh else (0,2,1,3)[i]for i,v in enumerate(p)}
  for v in range(16):
   if v not in loc:loc[v]=n;n+=1
  val=[0]*28
  for i in range(16):
   x=loc[i];val[x]=1-2*(i>=8);A[x]|=mask(loc[j]for j in bt(D[i]))
  F.append(val)
 assert n==28
 for k in range(4):
  x=[i for i in range(4,16)if A[i]&15==1<<k];y=[i for i in range(16,28)if A[i]&15==1<<k]
  assert len(x)==len(y)==1
  A[x[0]]|=1<<y[0];A[y[0]]|=1<<x[0]
 assert all(bool(A[i]>>j&1)==bool(A[j]>>i&1)and bc(A[i]&A[j])<=2-int(bool(A[i]>>j&1))for i in range(28)for j in range(i))
 assert all(sum(v[j]for j in bt(A[i]))==-4*v[i]for v in F for i in range(28))
 return A
boards=[(k,*board(pin[k//38],pin[k%38]))for k in L]
raw=('\n'.join(' '.join(map(str,row))for row in [D,[len(pin)],*pin,*boards])+'\n').encode()
with TemporaryDirectory()as td:
 exe=Path(td)/'census';subprocess.run(['g++','-std=gnu++17','-O2',str(P/'census.cpp'),'-o',str(exe)],check=True)
 data=subprocess.check_output([exe],input=raw)
assert hashlib.sha256(data).hexdigest()=='7020051e225cadc5bed23deb44339f9b7dbd8a0f5b1bc10f775e432ce25f0cdf'
price={}
for i in range(2):
 for k,v,gap in json.loads((P/f'prices-{i}.json').read_text()):
  assert k not in price;price[k]=(v,gap)
assert sorted(price)==L
it=iter(data.decode().splitlines());seen=[];terms=totalcols=0;gaps=[]
for line in it:
 tag,n,r,w,v=line.split();assert tag=='MAT';n,r,w,v=map(int,(n,r,w,v))
 z=list(map(int,next(it).split()));assert len(z)==2*n
 masks=z[::2];ub=z[1::2];assert len(set(masks))==n and all(c>0 for c in ub)
 rhs=[];rows=[]
 for i in range(r+w+v):
  z=list(map(int,next(it).split()));b,c=z[:2];rhs.append(b)
  if i<r:
   assert len(z)==2+c;row=[(j,1)for j in z[2:]]
  else:
   assert len(z)==2+2*c;row=list(zip(z[2::2],z[3::2]))
  assert all(0<=j<n and c>0 for j,c in row) and len({j for j,c in row})==len(row)
  rows.append(row)
 idx,key,yes,a,b,c,d=map(int,next(it).split());assert [idx,key,yes,a,b,c,d]==[len(seen),L[len(seen)],1,1,1,1,0]
 seen.append(key);p,gap=price[key];assert len({i for i,t in p})==len(p) and all(0<=i<len(rows)and t!=0 and (i<r+w or t>0)for i,t in p)
 a=[0]*n;b=0
 for i,t in p:
  b+=t*rhs[i]
  for j,c in rows[i]:a[j]+=t*c
 g=sum(u*min(0,v)for u,v in zip(ub,a))-b
 assert g==gap>0,(key,g,gap)
 terms+=len(p);totalcols+=n;gaps.append(g)
 print(key,n,r+w+v,len(p),g)
assert seen==L
print('PASS',len(G),len(seen),totalcols,terms,min(gaps))
