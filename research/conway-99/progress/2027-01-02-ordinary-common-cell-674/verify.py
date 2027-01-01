"""From-zero integral replay. Arguments: 661 star directory, 663 matching directory, tip directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from hashlib import sha256
from math import comb
import sys,os
if not __debug__:raise RuntimeError('enable assertions')
p=Path(__file__).resolve().parent
ds=list(map(Path,sys.argv[1:])) if sys.argv[1:] else [p.parent/n for n in ('2027-01-01-ordinary-star-restrictions-661','2027-01-01-ordinary-matching-price-663','2027-01-01-ordinary-two-way-price-546')]
a,b,t=ds
def src(path,digest):
 v=path.read_bytes();assert sha256(v).hexdigest()==digest,(path,sha256(v).hexdigest());return v.decode()
S=[src(a/'price.cpp','478a9e30ca017c0ddd7c30238d49f40bbd282fbd33c8f19abf3c1bec85773ea3'),src(b/'price.cpp','7a1623472e52f69bfd7a73869b793751928b9fb388e49d00f296a2f9c5f798cc')]
W=[[list(map(int,l.split())) for l in w.splitlines()]for w in (src(a/'weights.txt','f41abd946b609df5c962d528f17d7d3394b82f6236a687925d09a78a91a5e2f0'),src(b/'weights.txt','b1d75e2a8cf468ec9a4da1ccd86fa9b899dc065a89447bf813eb8e136f49b15a'))]
T=src(t/'tip.cpp','d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d')
def compile(tm,name,source):
 f=tm/(name+'.cpp');f.write_text(source);exe=tm/name;run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(f),'-o',str(exe)],check=True);return exe
def mod(v,cells):
 start='ll weighted=INF;';end='cout<<branch<<" "<<weighted<<endl;'
 assert v.count(start)==v.count(end)==1 and v.count('weighted=min(weighted,')==2
 if cells:
  init='map<array<int,6>,ll> seen;auto record=[&](array<int,6> key,ll cost){auto it=seen.find(key);if(it==seen.end())seen.emplace(key,cost);else it->second=min(it->second,cost);};'
  save='record(array<int,6>{m,k,j,s,z,O},';finish='for(const auto &r:seen){for(int u:r.first)cout<<u<<" ";cout<<r.second<<endl;}'
 else:
  init='ll perMultiplicity[24];fill(perMultiplicity,perMultiplicity+24,INF);';save='perMultiplicity[m]=min(perMultiplicity[m],';finish='cout<<branch;for(int m=1;m<24;m++)cout<<" "<<perMultiplicity[m];cout<<endl;'
 out=v.replace(start,init).replace('weighted=min(weighted,',save).replace(end,finish);assert 'weighted' not in out;return out
def records(exe,table,weights):
 raw=run([str(exe)],input=table+''.join(' '.join(map(str,row))+'\n'for row in weights).encode(),check=True,stdout=-1).stdout
 return [tuple(map(int,row.split()))for row in raw.splitlines()]
def ceil(v,q):return -((-v)//q)
BASE=2354099
with TemporaryDirectory()as td:
 tm=Path(td)
 tips=run([str(compile(tm,'tip',T))],check=True,stdout=-1).stdout;assert len(tips.splitlines())==2523
 table=b'2523\n'+tips+b'\n'
 ce=compile(tm,'cell',mod(S[1],True));keys=[]
 for w,expected in [(W[1][0],-151330374),([0]*88,None)]:
  q=records(ce,table,[w]);assert all(len(r)==7 for r in q)
  y={r[:-1]:r[-1] for r in q};assert len(y)==len(q)==63719
  if expected is not None:assert min(y.values())==expected
  keys.append(y)
 assert keys[0].keys()==keys[1].keys()
 low=None
 for key in keys[0]:
  m,k,j,s,z,O=key
  c,d=[y[key]-360000*(23-m) for y in keys]
  v=9847*c+153*d-35598*40000*(2*z-m)
  low=v if low is None else min(low,v)
 assert low==-1518673833696
 v0=BASE+ceil(99*low,40000*10000);assert v0==1978228
 print('no holes, no singles:',len(keys[0]),low,v0,flush=True)
 marg=[records(compile(tm,'occ'+str(i),mod(S[i],False)),table,[W[i][j]for j in ((1,2) if not i else (1,2,4))]) for i in range(2)]
 assert [[r[0]for r in rows] for rows in marg]==[[1,1],[1,1,4]]
 assert [[min(r[1:])for r in rows]for rows in marg]==[[-154065456,-154135000],[-152086000,-152316250,-151141667]]
 assert all(len(r)==24 for rows in marg for r in rows)
 ans=[v0]
 for n,alpha in [(1,93),(2,80)]:
  cs=[];ds=[]
  for i in [0,1]:
   row=marg[i][n-1];w=W[i][n];assert w[0]==1 and not w[4]
   cs.append([0]+[row[m]+w[3]*(m%2==0)-i*360000*(23-m) for m in range(1,24)])
   ds.append((4 if n==1 else 6)*w[6]-n*w[7])
  c=[alpha*x+(1000-alpha)*y for x,y in zip(*cs)]
  lower=n*c[1]+(99-n)*min(c[2:])+alpha*ds[0]+(1000-alpha)*ds[1]
  val=BASE+ceil(lower,40000000);ans.append(val);print('no holes, singles',n,val,flush=True)
 row=marg[1][-1];w=W[1][4];assert w[0]==4
 cs=[0]+[row[m]+w[3]*(m%2==0)-360000*(23-m) for m in range(1,24)]
 constant=14*(w[4]+2700000)+4*w[6]-21*w[7]
 val=BASE+ceil(cs[1]+97*min(cs[2:])+constant,40000);ans.append(val)
 print('one hole, one single:',val,flush=True)
 assert ans==[1978228,1979005,1978341,1978910]
# All inherited K bounds; no endpoint, light-pair absence, or F restriction is used for these.
inherited=[1995272,1978331,1979700,1981261,1978432,1982154,1989412,1984092]
K=min(ans+inherited);assert K==1978228
def price(f,h):
 return K+292*(comb(f,2)+3*f-h)-18600*f
def maxh(f):
 return min(comb(f,2),28 if f==25 else 3*f//2)
assert min(price(f,maxh(f))for f in range(26))==1614552>2399*673
assert min(price(f,maxh(f))for f in range(25))==1622932>2399*676
assert min(price(f,0) for f in range(9))==1844612>30223*61
print('PASS: K>=1978228; T+13N>=674 (>=677 for F<=24); T=0 implies N>=62.')
