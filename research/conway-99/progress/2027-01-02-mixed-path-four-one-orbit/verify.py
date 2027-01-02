from pathlib import Path
import sys,tempfile,subprocess,os
from collections import Counter
from itertools import combinations
p=Path(__file__).resolve().parent;sys.path.insert(0,str(p))
from layer import catalog
from atlas import inputs,autos,paths,bit,bc
def run():
 F,D,A,B=inputs()
 a,_=paths(D,True);assert sorted(len({tuple(t[i]for i in q)for t in autos(D)})for q in B)==[8,8] and len(a)==16
 for triple in combinations(range(7),3):
  u=bit(triple)
  while 1:
   v=u|bit(i for i,c in enumerate(F)if bc(c&u)>=2)
   if u==v:break
   u=v
  assert u==2**14-1
 graphs=[];c=Counter()
 for b,e,i,g,ff,dd,h,act in catalog():
  if b!=1:continue
  c[e]+=len(act);graphs.append((b,e,i,g,ff,dd,[(j,h[j][0])for j in act]))
 assert c=={1:18470} and len(graphs)==1429
 def input_for(records=None):
  s=[];ids=set()
  for b,e,i,g,ff,dd,items in graphs:
   it=items if records is None else [(j,h)for j,h in items if (b,e,i,j)in records]
   if not it:continue
   s.append(' '.join(map(str,(b,e,i,len(it),*ff,*dd,*g))))
   for j,h in it:
    key=(b,e,i,j);assert key not in ids;ids.add(key)
    s.append(' '.join(map(str,(j,*h))))
  assert records is None or ids==records
  # Independent round trip of every header and every nine-token record.
  parsed=set();it=iter(s)
  for line in it:
   head=tuple(map(int,line.split()));assert len(head)==34 and head[3]>0
   for _ in range(head[3]):
    row=tuple(map(int,next(it).split()));assert len(row)==9
    key=head[:3]+(row[0],);assert key not in parsed;parsed.add(key)
  assert parsed==ids
  return '\n'.join(s)+'\n',ids
 with tempfile.TemporaryDirectory() as td:
  exe=Path(td)/'verify'
  subprocess.run(['g++','-O3','-std=c++17',str(p/'ext.cpp'),'-l:liblapack.so.3','-l:libblas.so.3','-o',str(exe)],check=True)
  def step(limits,records=None):
   s,ids=input_for(records);n=len(ids);z=subprocess.run([str(exe),*map(str,limits)],input=s,text=True,capture_output=True,check=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
   rows=[tuple(map(int,l.split()))for l in z.stdout.splitlines()];assert all(len(v)==6 for v in rows)
   live={v[:4]for v in rows};assert len(live)==len(rows) and live<=ids
   end=z.stderr.strip().splitlines()[-1].split()
   assert end[:5]==['TOTAL',str(n),'live',str(len(live)),'nodes']
   print(' '.join(end),flush=True);return live
  q=step((100,16));q=step((2000,25),q)
  assert not q
 print('PASS. 16=8+8 paths; 35 triples span; 1429 boards, 18470 high packets; second orbit empty.')
if __name__=='__main__':run()
