from pathlib import Path as P
from collections import Counter
from itertools import product
import subprocess,tempfile,sys
base=P(sys.argv[1]).resolve() if len(sys.argv)>1 else P('../2026-12-29-018-angle10-four-hit-stars').resolve()
P0=P(__file__).resolve().parent
l=(base/'deckinput_full.txt').read_text().splitlines();assert len(l)==246 and int(l[2])==243
D=[list(map(int,line.split())) for line in l[3:]]
bad=set()
for i,d in enumerate(D):
 H=d[:8];q=[{k for k in range(8)if k!=j and (H[j]&H[k]).bit_count()==2}for j in range(8)]
 s=set(range(8))
 while s:
  ends={j for j in s if len(q[j]&s)<=1}
  if not ends:break
  s-=ends
 if s:bad.add(i)
assert bad=={9,194,241,242}
h=[set()for _ in D];rep=[];total=0
with open(base/'possible.txt')as f:
 for line in f:
  z=list(map(int,line.split()));assert len(z)==24;i,k=z[:2];h[i].add(k);total+=1
  if i==6:rep.append('2 '+line)
assert total==59346
assert max(len(s)for i,s in enumerate(h)if i not in bad)==3
assert [i for i,s in enumerate(h)if len(s)>2 and i not in bad]==[6]
with tempfile.TemporaryDirectory()as dd:
 p=P(dd)
 for fn,b in [('blockS.cpp','blocks'),('trace.cpp','trace')]:subprocess.run(['g++','-O3','-std=gnu++17',str(P0/fn),'-o',str(p/b)],check=True)
 with (base/'deckinput_full.txt').open()as f:
  ex=subprocess.run([str(p/'blocks'),'6','7'],stdin=f,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True)
 assert len(ex.stderr.splitlines())==9 and all(len(li.split())==14 for li in ex.stdout.splitlines())
 raw=''.join('1 '+li+'\n'for li in ex.stdout.splitlines())+''.join(rep)
 # trace uses fixed center separately so no global cross-H1 labels can invalidate its output.
 out=subprocess.run([str(p/'trace')],cwd=base,input=raw,stdout=subprocess.PIPE,text=True,check=True)
 opts=[set()for _ in range(8)]
 for li in out.stdout.splitlines():
  i,t,k,flags=map(int,li.split());assert i==6;opts[t].add(flags)
 ids=[0,1,3,4,5,6,7,8];hist=Counter()
 for v in product(range(3),repeat=8):
  req=sum(((x>0)+((x==2)<<9))<<key for key,x in zip(ids,v))
  if all(any(f&req==req for f in o)for o in opts):hist[sum(v)]+=1
 assert max(hist)==10
 print('PASS four conflict-cycles; only deck 6 may have three repeatable half-colors. Single supports:',len(ex.stdout.splitlines()),'; repeated supports:',len(rep),'; maximum single physical f total:',max(hist))
 print('Histogram from 3^8 relaxed half-counts:',dict(sorted(hist.items())))
 print('All ranks e11<=10, no026 a10<=11D.')
