from pathlib import Path
from itertools import permutations,combinations
from collections import Counter,defaultdict
from tempfile import TemporaryDirectory
from importlib.util import spec_from_file_location,module_from_spec
import subprocess,sys,hashlib,argparse
p=Path(__file__).resolve().parent
a=argparse.ArgumentParser();a.add_argument('--base',type=Path,default=p.parent/'2027-01-02-orthogonal-fano-ordinary-two');a.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit');a.add_argument('--geometry',type=Path,default=p.parent/'2027-01-02-mixed-path-four-unique-ordinary');a=a.parse_args()
def sh(b):return hashlib.sha256(b).hexdigest()
def read(q,h):
 b=q.read_bytes();assert sh(b)==h,(q,sh(b));return b
read(a.base/'verify.py','5b133f593fedf951c651a8a906432e7b19371e9a54afc2c6a43e4d0f40e0ba41')
read(a.geometry/'geometry.cpp','2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8')
sys.argv=[sys.argv[0],'--atlas',str(a.atlas.resolve())]
z=spec_from_file_location('up',a.base/'verify.py');o=module_from_spec(z);z.loader.exec_module(o)
from atlas import autos
def reps(G):
 n=len(G)//2;au=autos(G)
 return sorted({min(tuple(g[i]for i in (a,b,c,e))for g in au) for a,b in permutations(range(n),2)for c,e in permutations(range(n,2*n),2)if G[a]>>e&1 and G[b]>>c&1 and not (G[a]>>c&1 or G[b]>>e&1)})

def row(q):return ' '.join(map(str,q))
fg,dg=o.F,o.D
def calc(T):
 g=dg+[0]*10;mp=[];n=16
 for m in T:
  if m>=0:
   mp.append(n);g[n]=m
   for r in range(16):g[r]|=((m>>r)&1)<<n
   n+=1
  else:mp.append(-m-1)
 for i in range(14):
  for j in range(14):g[mp[i]]|=((fg[i]>>j)&1)<<mp[j]
 f={x:1 if i<7 else -1 for i,x in enumerate(mp)};out=[]
 for x in mp:
  if x>=16:continue
  dsg=1 if x>=8 else -1;fx=f[x]
  v=[i for i in range(26)if ((3 if i==x else -(g[x]>>i&1))+dsg*(1 if i<8 else -1 if i<16 else 0)-fx*f.get(i,0))==1]
  assert len(v)==7
  out.append(sum(g[i]>>j&1 for i,j in combinations(v,2)))
 return tuple(sorted(out))

fp=reps(fg);dp=reps(dg);assert fp==[(0,1,10,7)] and len(dp)==38 and len(o.H)==1820
raw=('\n'.join([row(fg),row(dg),row(fp[0]),'38 1820']+[row((a,c,b,e)) for a,b,c,e in dp]+[row(h)for h in o.H])+'\n').encode()
assert sh(raw)=='88046a4a5774907183269fe1fbe70fb47e9226d37aaeb86ea397e2ac61492a2e'
with TemporaryDirectory()as td:
 t=Path(td)
 def cpp(s,g=True):
  e=t/s;subprocess.run(['g++','-O2','-std=c++17',str(p/(s+'.cpp'))]+([str(a.geometry/'geometry.cpp')]if g else [])+['-o',str(e)],check=True);return e
 src=subprocess.check_output([cpp('single'),'2'],input=raw).decode().splitlines()
 ends=[s.split()for s in src if s.startswith('END ')];assert [int(r[1])for r in ends]==list(range(38))
 assert list(map(int,ends[-1][2:13]))==[0,0,0,62480,17088,3913,0,0,0,0,0]
 assert ends[-1][13:]==['FREQ','0:7280','1:3960','5:5472','21:208','85:168']
 count=Counter();physical=defaultdict(set);tails=[]
 for s in src:
  if s.startswith('END '):continue
  assert s.startswith('BOARD ');key,host,w,*v=map(int,s.split()[1:]);assert len(v)==14
  form=calc(v);count[form]+=1
  if form==(2,2,2,2):tails.append((1,int(w==0),key,host,w,*v,*o.H[host]))
  h,AA=o.trans[host]
  for a0 in AA:
   b=tuple(-1-a0[-1-x] if x<0 else o.rem(a0,x)for x in v)
   if -1-b[0]<-1-b[10]:physical[h].add(b)
 assert count=={(1,1,1,1):2452,(1,1,1,2):517,(1,1,2,2):929,(2,2,2,2):15}
 assert {(r[1],r[2])for r in tails}=={(1,30)}
 data=('\n'.join([row(fg),row(dg)]+[row(x)for x in sorted(tails)])+'\n').encode()
 e=subprocess.check_output([cpp('high',False),'15','0','1'],input=data)
 assert sh(e)=='779f18967c92817ecd4d57b1c2fe41c1c50bb6b6bd00e829dd0042ef67812593'
 hs=[list(map(int,s.split()[1:]))for s in e.splitlines()];assert [r[0]for r in hs]==list(range(15))and sum(r[5]for r in hs)==348 and all(r[6:]==[0,0,0]for r in hs)
 lines=['243'];reg={}
 for h in sorted(o.reps):
  H=o.H[h];cap=[2-(dg[i//8]>>(8+i%8)&1)-sum((m>>(i//8)&1)*(m>>(8+i%8)&1)for m in H)for i in range(64)]
  reg[h]=b=sorted(physical[h]);lines.append(row((h,len(b),*H,*cap)));lines.extend(map(row,b))
 data=('\n'.join(lines)+'\n').encode();assert sh(data)=='05365946a04eb784ac3e08f18a269964298563390f058ebf9a7fe130833eeabb'
 ls=subprocess.check_output([cpp('pairs'),'1'],input=data)
 assert sh(ls)=='c4b703c39ae623002d54f3a353c7ba7f6d9a1b1a857ac6515e1d37a7cf64e891'
 edges=defaultdict(set);hosts=[];nPair=0
 for l in ls.splitlines():
  tag,*vs=l.split();h,*b=map(int,vs);r=reg[h]
  if tag==b'OPEN':
   i,j,m=b;assert j<i and m in(2,4,8,16)and not ({x for x in r[i]if x<0}&{x for x in r[j]if x<0});edges[h].add((j,i))
  else:
   assert tag==b'HOST';hosts.append(h);n,q,g,total=b;nPair+=q
   assert n==len(r) and q==sum(any(v[k]!=w[k]for k in(0,1,10,7)) for v,w in combinations(r,2))and g==len(edges[h])and total==nPair
 assert hosts==sorted(o.reps)and nPair==15322 and sum(map(len,edges.values()))==28
 assert not any((b,c) in es for es in edges.values() for a,b in es for x,c in es if x==a and c>b)
 print('PASS 38 x 1820, 62480 / 17088 / 3913; 1222: 208 -> 0; 2222: 168 -> 15 -> 0 (348 nodes); 2168 templates, 15322 pairs, 28 single-point edges, triangle-free')
