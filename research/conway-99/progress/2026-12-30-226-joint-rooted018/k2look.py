from itertools import combinations
from collections import Counter
from rowgen import ix,pairs
from pathlib import Path
import sys
def bits(x):
 while x:
  w=x&-x;yield w.bit_length()-1;x^=w
def im(x,g):return sum(1<<g[i]for i in bits(x))
def bit(i):return 1<<i
def bitset(xs):return sum(1<<j for j in xs)
def pair(i,j):return ix[tuple(sorted((i,j)))]
S0=Path(sys.argv[1] if len(sys.argv)>1 else 'pairdata.in').read_text().splitlines()
assert tuple(map(int,S0[0].split()))==(8,20160)
reps=[];S=[]
for row in S0[1:9]:
 a,b,m=map(int,row.split());reps.append((a+(b<<64),m))
for row in S0[9:]:
 a,b=map(int,row.split());S.append(a+(b<<64))
NN=bitset(range(1,15));U=(1<<99)-1
adj=[NN]+[1|bit(1+(i^1))|bitset(ix[k]for k in pairs if i in k) for i in range(14)]
T={};s0={}; trace=Counter(); ok1=Counter(); supported=Counter(); full=Counter(); marks=Counter()
def short_check(k,P,N):
 # k=signed half-cost; on indicated L support, both shores edgeless for 014/018/020/022.
 if k not in [7,9,10,11]:return True
 if (P&N) or (P.bit_count(),N.bit_count())!=(k,k):return False
 for v in bits((P|N)&((1<<15)-1)):
  if adj[v]&(P if P>>v&1 else N):return False
 if k==7:
  for v in range(15):
   if (P|N)>>v&1:continue
   if (adj[v]&P).bit_count()>1 or (adj[v]&N).bit_count()>1:return False
  # a far site outside sees its two known near labels;
  # two same-sign near vertices imply their exclusive common far must carry the opposite sign
  for C,D in ((P,N),(N,P)):
   for i,j in combinations([a-1 for a in bits(C&NN)],2):
    if (i^1)==j or not (D>>pair(i,j)&1):return False
 return True
for t in range(4,14):
 g=list(range(14));g[2]=t;g[3]=t^1;g[t]=2;g[t^1]=3
 perm=(0,*(v+1 for v in g),*(pair(g[i],g[j]) for i,j in pairs))
 T[t]=[im(c,perm) for c in S]
 d=[0]*99;pos=bit(3)|bit(t+1);C=[0,1,3,t+1]
 for v in C:
  d[v]+=3
  for j in bits(adj[v]):d[j]-=1
 d[1]-=2;d[3]-=1;d[t+1]-=1
 W=[bitset(i for i,v in enumerate(d) if v==a)for a in [-2,-1,0,1]]
 assert sum(W)==U;s0[t]=W

from collections import defaultdict
from itertools import product
save=defaultdict(list);allrep=Counter()
for b,m in reps:
 for t in range(4,14):
  if not b>> (t+1)&1:continue
  q=2
  # baseline correction U=f-d_q+d_t; fixed positive difference q-t cancels on all sites except q,t
  h2=pair(0,q);ht=pair(0,t)
  iq=bit(1+q);it=bit(1+t)
  nbq=adj[q+1];nbt=adj[t+1];exq=nbq&~nbt;ext=nbt&~nbq
  for c in T[t]:
   if not c>>(q+1)&1:continue
   both=b&c;s=27-both.bit_count();trace[s]+=m
   # U positive at t, negative at q, fixed isolated roots imply complete correction and all other values single.
   P=((c&~b)&~(iq|it|ext)) | (exq&~b) | it
   N=((b&~c)&~(iq|it|exq)) | (ext&~c) | iq
   assert not P&N and P.bit_count()==N.bit_count()==s-7
   # Use both Fano-design and all-known near signed equations; leaves include d blind.
   assert not ((P|N)&adj[2]);assert all(((r&P).bit_count()-(r&N).bit_count())==4*(((N>>i)&1)-((P>>i)&1))for i,r in enumerate(adj))
   if s not in (14,16,17,18,21,22,23,24):continue
   if not short_check(s-7,P,N):continue
   full[s]+=m;allrep[s]+=1
   if s<=18:save[s].append([str(b),str(c),t,str(P),str(N),m])
print('ORIGINAL',sorted(trace.items()));print('SHORT',sorted(full.items()),sorted(allrep.items()))
import json
for k in [14,16,17,18]:
 Path('k2-'+str(k)+'.json').write_text(json.dumps(save[k],separators=(',',':')))
