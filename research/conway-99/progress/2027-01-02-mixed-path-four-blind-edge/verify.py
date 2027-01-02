from pathlib import Path
import sys,tempfile,subprocess,os
from collections import Counter
from itertools import combinations
p=Path(__file__).resolve().parent;sys.path.insert(0,str(p))
U=(Path(sys.argv[1]).resolve()if len(sys.argv)>1 else p.parent/'2027-01-02-mixed-path-four-one-orbit');sys.path.insert(0,str(U))
from hashlib import sha256
H={'atlas.py':'e5fb281c50620e9704663d2414c2a6ae31b3d3eb75b05e6fca46df974d9bddbb','layer.py':'7ee0101f5b600999e66ac2d4e4f48a1acf491941dd2d407191810748dae297eb','ext.cpp':'e8234e8253f271fcc33adaaad5a8cb51fcd7f27d0f496924ef6e8fe279e84c26'}
assert all(sha256((U/f).read_bytes()).hexdigest()==v for f,v in H.items())
from layer import catalog
from atlas import inputs,autos,paths,bit,bc,bits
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
  if b!=0:continue
  c[e]+=len(act)
  if e==0:
   # Fano blinds inside D, ordinary blinds inside F, and same-shore edges in H=f-d.
   f=ff[0]|ff[1];d=dd[0]|dd[1];w=[j for j in bits(d&~f)if g[j]&f==0];z=[j for j in bits(f&~d)if g[j]&d==0]
   assert len(w)==len(z)==2 and sum(bool(ff[0]>>j&1)for j in z)==sum(bool(dd[0]>>j&1)for j in w)==1
   assert not(g[w[0]]>>w[1]&1)and g[z[0]]>>z[1]&1
   for i in [0,1]:
    sh=(ff[i]&~d)|(dd[1-i]&~f);assert all(not(g[v]&sh)for v in bits(sh))
  else:graphs.append((b,e,i,g,ff,dd,[(j,h[j][0])for j in act]))
 assert c=={0:2657,1:13254} and len(graphs)==788
 # Eight disjoint blind pairs on the sixteen sites.
 miss=[]
 for t in autos(D):
  b=tuple(t[i]for i in B[0]);q=bit(b[2:]);z=bit(b[:2]);pp=[i for i in range(8)if i not in b and not(D[i]&q)];nn=[j for j in range(8,16)if j not in b and not(D[j]&z)]
  assert len(pp)==len(nn)==1;miss+=pp+nn
 assert sorted(miss)==list(range(16))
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
  subprocess.run(['g++','-O3','-std=c++17',str(U/'ext.cpp'),'-l:liblapack.so.3','-l:libblas.so.3','-o',str(exe)],check=True)
  def step(limits,records=None):
   s,ids=input_for(records);n=len(ids);z=subprocess.run([str(exe),*map(str,limits)],input=s,text=True,capture_output=True,check=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
   rows=[tuple(map(int,l.split()))for l in z.stdout.splitlines()];assert all(len(v)==6 for v in rows)
   live={v[:4]for v in rows};assert len(live)==len(rows) and live<=ids
   end=z.stderr.strip().splitlines()[-1].split()
   assert end[:5]==['TOTAL',str(n),'live',str(len(live)),'nodes']
   print(' '.join(end),flush=True);return live
  q=step((100,16));q=step((2000,25),q)
  subprocess.run(['g++','-O3','-std=c++17',str(p/'verify.cpp'),'-l:liblapack.so.3','-l:libblas.so.3','-o',str(exe)],check=True)
  q=step((4000,24),q)
  assert not q
 print('PASS. Nonblind alternative empty; surviving necessary paths carry one actual ordinary-blind edge and a disjoint pair on the ordinary support.')
if __name__=='__main__':run()
