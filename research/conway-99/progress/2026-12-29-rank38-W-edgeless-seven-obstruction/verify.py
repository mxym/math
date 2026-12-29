"""Full integer replay using standard Python, a C++17 compiler, and a temporary directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy, subprocess, os
from itertools import combinations
from collections import Counter
P=Path(__file__).resolve().parent
full=runpy.run_path(str(P/'seven.py'))['run']()
K=((22,-6,-6,-6,-6,-6,-6),(-6,22,6,6,6,-6,-6),(-6,6,22,6,-6,6,-6),(-6,6,6,22,-6,-6,6),(-6,6,-6,-6,22,6,6),(-6,-6,6,-6,6,22,6),(-6,-6,-6,6,6,6,22))
def v(x):
 return (1 if x<64 else -1,)+tuple(1 if x>>i&1 else -1 for i in range(5,-1,-1))
def ok(a,b):
 x,y=v(a),v(b);I=[i for i in range(7)if x[i]!=y[i]]
 return all(x[i]*x[j]*K[i][j]>0 for i,j in combinations(I,2))
allowed=[[ok(i,j)for j in range(128)]for i in range(128)]
D=[]
for w in full:
 assert all(sum(v(x)[i]for x in w)==0 for i in range(7))
 assert all(sum(v(x)[i]*v(x)[j]for x in w)==K[i][j]for i in range(7)for j in range(i+1))
 if min(sum(allowed[x][y]for y in w)-1 for x in w)>=4:D.append(w)
assert len(D)==308
def call(cmd,**k):subprocess.run(cmd,check=True,**k)
with TemporaryDirectory()as tmp:
 t=Path(tmp)
 for fname,out in [('graph.cpp','graph'),('canonical22.cpp','canon'),('Private.cpp','priv'),('Joint.cpp','joint')]:
  call([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(P/fname),'-o',str(t/out)])
 with open(t/'raw','wb')as raw,open(t/'st','wb')as st:
  call([t/'graph','0'],input=''.join(' '.join(map(str,w))+'\n' for w in D).encode(),stdout=st,stderr=raw)
 counts=[list(map(int,s.split()))for s in (t/'st').read_text().splitlines()]
 assert len(counts)==308 and all(row[0]==i for i,row in enumerate(counts))
 sums=list(map(sum,zip(*(q[1:]for q in counts))));assert sums==[65776328,4088,4070892,517164,101352];print('enumerated',sums,flush=True)
 with open(t/'raw','rb')as inp,open(t/'unique','wb')as out,open(t/'summary','wb')as st:call([t/'canon'],stdin=inp,stdout=out,stderr=st)
 assert (t/'summary').read_text().split()==['101352','89400']
 with open(t/'unique','rb')as inp,open(t/'privresult','wb')as out:call([t/'priv'],stdin=inp,stdout=out)
 count=passed=0
 with open(t/'unique')as a,open(t/'privresult')as b,open(t/'assoc','w')as out:
  for q,r in zip(a,b,strict=True):
   i,p,un=map(int,r.split());assert i==count and un==0;count+=1
   if p==14:out.write(q);passed+=1
 assert count==89400 and passed==240;print('canonical boards',count,'surviving separate groups',passed,flush=True)
 with open(t/'assoc','rb')as inp,open(t/'final','wb')as out:call([t/'joint'],stdin=inp,stdout=out)
 rows=[list(map(int,x.split()))for x in (t/'final').read_text().splitlines()]
 assert len(rows)==passed and all(r[:3]==[i,0,14]for i,r in enumerate(rows))
 print('PASS: all',len(rows),'joint searches return certified zero; no timeout accepted; maximum visited',max(r[-1]for r in rows))
