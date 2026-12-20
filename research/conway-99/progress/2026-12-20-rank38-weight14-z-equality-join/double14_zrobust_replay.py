import itertools as it
from collections import Counter,defaultdict
from pathlib import Path
from double14 import S,H
from double14_zcycle import *
from double14_zeq import get
def setup(ix):
 q=list(map(int,Path('double14-zero-list.tsv').read_text().splitlines()[ix].split()));ix,den=q[:2];val=q[2:19];Z=q[19:];assert den==2
 G=S+[x<<14 for x in Z];n=len(G);aw=[7,4,4,4,4,3,3]*2;btype=list(range(-14,0))+val
 K=[[(btype[i],btype[j],int(i==j),int(G[i]>>j&1)) for j in range(n)]for i in range(n)]
 def coref(T):
  uniq={x:j for j,x in enumerate(sorted({z for row in T for z in row}))};return [[uniq[t]for t in r]for r in T]
 K=coref(K)
 while True:
  T=coref([[(K[i][j],tuple(sorted((K[i][k],K[k][j])for k in range(n)))) for j in range(n)]for i in range(n)])
  if T==K:break
  K=T
 rid={};rhs=[]
 def row(key,b):
  if key not in rid:rid[key]=len(rhs);rhs.append(0)
  rhs[rid[key]]+=b;return rid[key]
 R1=[row(('v',K[i][i]),14-G[i].bit_count())for i in range(n)];R2=[[0]*n for _ in range(n)]
 for i in range(n):
  for j in range(i+1,n):
   cap=2-(G[i]>>j&1)-(G[i]&G[j]).bit_count();R2[i][j]=row(('p',min(K[i][j],K[j][i])),cap)
 DZ=[row(('D_z',K[i][i]),Z[i-14].bit_count()) for i in range(14,31)]
 SR=[row(('DS_p',K[i][i]),14)for i in range(14)]
 rD=row('d',7);rS=row('s',61);rda=row('matching endpoints',6);rsb=row('used singles',30)
 masks=defaultdict(list)
 for m in range(1<<17):
  k=m.bit_count()
  if 2<=k<=5 and all((Z[i]&m).bit_count()+(m>>i&1)<=2 for i in range(17)):
   s=[j for j in range(17)if m>>j&1]
   if not any((Z[a]&Z[b]).bit_count()+(Z[a]>>b&1)>=2 for a,b in it.combinations(s,2)):
    masks[k,sum(val[j]for j in s)].append(tuple(14+i for i in s))
 defs=[((p,7+n),False,bb)for p in range(7)for n in range(7)for bb in (0,1)]+[(h+tuple(x+7 for x in j),True,aa)for h in H for j in H for aa in (0,1)]
 cols=Counter();tags={};raw=0
 for P,dd,flag in defs:
  if any((G[i]&G[j]).bit_count()+(G[i]>>j&1)>=2 for i,j in it.combinations(P,2)):continue
  k=(4+flag)if dd else (2+sum(i in (0,7)for i in P)+flag)
  wt=sum(aw[i]for i in P)-2
  p=list(P);m=sum(1<<i for i in P)
  old=[R1[i]for i in P]+[R2[min(i,j)][max(i,j)]for i,j in it.combinations(P,2)]+[rD if dd else rS]
  if flag:old.append(rda if dd else rsb)
  if dd:
   for i in range(14):
    old.extend([SR[i]]*((1+flag)*((m>>i)&1)+(G[i]&m).bit_count()))
  elif flag:old.extend(SR[i]for i in P)
  for z in masks[k,wt]:
   w=old+[R1[j]for j in z]+[R2[i][j]for i in P for j in z]+[R2[a][b]for a,b in it.combinations(z,2)]
   if dd:w.extend(DZ[j-14]for j in z)
   sig=tuple(sorted(w));tag=(H.index(P[:2]), H.index(tuple(x-7 for x in P[2:])),flag)if dd else None;assert sig not in tags or tags[sig]==tag;tags[sig]=tag;cols[sig]+=1;raw+=1
 keys=sorted(cols);return raw,keys,rhs,[tags[k]for k in keys]

def replay(k):
 import hashlib,json
 src=Path('double14-accepted.tsv').read_bytes()
 assert hashlib.sha256(src).hexdigest()=='8d9e1e75abc10e133b68b94ebfca6471913f7fa19f0d18e4d081d3ca67736eca'
 T=[list(map(int,l.split()))for l in src.splitlines()]
 C={i:sorted((d,t[d],t[7+d].bit_count())for d in range(7))for i,t in enumerate(T)if sum(a.bit_count()for a in t[7:14])==6}
 assert len(C)==216
 raw,K,b,tags=setup(k);todo=set(C)
 cert=json.loads(Path(f'double14-robust-{k}.json').read_text())
 for row in cert:
  w=[0]*len(b)
  for q,v in row['w']:w[q]=v
  rhs=sum(a*y for a,y in zip(w,b));lo={}
  for col,tag in zip(K,tags):
   c=sum(w[i]for i in col)
   if tag not in lo or lo[tag]>c:lo[tag]=c
  assert lo[None]>=0
  finite=[]
  for i in row['closed']:
   assert i in todo;todo.remove(i)
   if all(tag in lo for tag in C[i]):
    d=sum(lo[t]for t in C[i])-rhs;assert d>0;finite.append(d)
  if finite:assert min(finite)==row['minMargin']
 assert sorted(todo)==[1350,1354,1377,1379,1384,1398,1440,1473,1475,1541,1592,1734,1930,2014,2018,2270,2272,2298,2341]
 print('Z',k,'words',raw,'column types',len(K),'certificates',len(cert),'eliminated',len(C)-len(todo),'remaining',len(todo),flush=True)

if __name__=='__main__':
 import sys
 if not Path('double14-zero-list.tsv').exists():
  from math import lcm
  L=[]
  for k,(_,_,G,x) in enumerate(get()):
   d=lcm(*(a.denominator for a in x));L.append(' '.join(map(str,[k,d]+[int(d*a)for a in x]+G)))
  Path('double14-zero-list.tsv').write_text(chr(10).join(L)+chr(10))
 import hashlib
 assert hashlib.sha256(Path('double14-zero-list.tsv').read_bytes()).hexdigest()=='08731b77441aa242660bd96918ee6c6c51e099bba1a3583b7a776f5f29fc0ab8'
 for k in (map(int,sys.argv[1:])if sys.argv[1:]else (0,1,2,3,6,7,8,9)):replay(k)
