"""Zhang, Yongxian. Complete central/noncentral common-edge exclusion."""
from pathlib import Path
import sys,os,subprocess,tempfile,argparse,inspect
from itertools import combinations
def run():
 if not __debug__:raise RuntimeError("assertions required")
 here=Path(__file__).resolve().parent
 p=argparse.ArgumentParser();p.add_argument('--prior',type=Path,default=here.parent/'2027-01-02-ordinary-no-uniform-four-edge')
 p.add_argument('--nine',type=Path,default=here.parent/'2027-01-02-ordinary-coedge-deficit-nine')
 p.add_argument('--direct',action='store_true',help='use slower upstream per-diagram four-anchor program')
 p.add_argument('--case',type=int,default=0,help='replay one finite-geometry domain only')
 a=p.parse_args();sys.path[:0]=[str(a.prior.resolve())]
 from port import port
 # central t, exceptional degrees, core graphs, attachment assignments, colored orbits, triangle designs
 cs=[(15,(3,3,3),527,72357,12038,53974),
     (14,(2,2,2),83,9485,782,1964),(14,(1,2,3),83,15677,1228,5152),
     (14,(1,3,3,3),80,114221,5505,18136),(14,(2,2,3,3),80,415045,29673,55431),
     (14,(2,3,3,3,3),98,643502,140238,187594),(14,(3,3,3,3,3,3),62,69520,125689,116315)]
 # t,y,s,raw G, admissible ordered H choices, designs. For three top-role low cases, G is tiny.
 es=[(12,1,10,3507,318,1866),(12,2,10,24543,19053,26559),(9,6,6,1,120,120),(10,5,7,1,200,240),(11,4,8,5,202,460)]
 with tempfile.TemporaryDirectory()as td:
  d=Path(td)
  for name,src in [('small',a.nine/'small.cpp'),('central',here/'central.cpp'),('graphs',here/'edgegraphs.cpp'),('parts',here/'parts.cpp'),('gram',(a.prior/'gram.cpp') if a.direct else here/'maskgram.cpp')]:
   subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',str(d/name)],check=True)
  def line(exe,*args):return [str(d/exe),*map(str,args)]
  def solve(num,t,cmd1,cmd2,expected):
   # Sequential temporary files keep every exit code/missing intermediate visible.
   if a.case and a.case!=num:return
   with (d/'graphs.out').open('w')as g: subprocess.run(cmd1,check=True,stdout=g)
   with (d/'graphs.out').open()as g,(d/'boards').open('w')as f:
    res=subprocess.run(cmd2,check=True,stdin=g,stdout=f,stderr=subprocess.PIPE,text=True)
   vals=list(map(int,res.stderr.strip().split()[1::2]))
   assert len(vals)==len(expected) and all(v>0 for v in vals)
   assert all(w is None or v==w for v,w in zip(vals,expected))
   with (d/'boards').open()as f:res=subprocess.run(line('gram',t),stdin=f,check=True,capture_output=True,text=True)
   assert res.stdout=='' and res.stderr.splitlines()[-1].split()[:5]==['total',str(vals[-1]),'0','0','calls']
   print(num,t,vals,res.stderr.splitlines()[-1],flush=True)
  for cid,(t,ex,*expt) in enumerate(cs,1):
   r=12-len(ex);solve(cid,t,line('small',r,3,max(0,3-len(ex))),line('central',12,*ex),expt)
  for cid,(t,y,s,*expt) in enumerate(es,1+len(cs)):
   E=s*(s-1)//2-3*t+2*y;solve(cid,t,line('graphs',s,s-1,max(0,s-9),E),line('parts',s,y),expt)
 if a.case:return
 # Start with every scalar upstream row, not only its local minimizer.
 src=inspect.getsource(port)
 key="if de<rows.get(key,(1000,))[0]:rows[key]=(de,c)"
 assert src.count(key)==1
 env=port.__globals__.copy();exec(src.replace(key,"rows.setdefault(key,[]).append((de,c))"),env)
 esmall={(t,y,s) for t,y,s,*_ in es};exact={(t,tuple(e)) for t,e,*_ in cs}
 for(t,y),rows in env['port']().items():
  for delta,c in rows:
   s=sum(c);ex=tuple(i for i in (1,2,3,5)for _ in range(c[i]))
   if t>=12 and y>=max(1,15-t):continue # upstream nine proof's y≤2,1,0 sequence
   if y==1 and s==11 or (t>1 and delta<9):continue
   if t==13 and y==1:
    assert s==10 and ex in ((3,3),(2,));continue # exact upstream rows 5,6
   if (t,ex) in exact and y==0 and s==12:continue
   if (t,y,s) in esmall:
    assert c[5]==0 and c[4]>0;continue
   assert t<=13 and (t<12 or y==0) and (t+y<=14 or (t,y)==(8,7)), (t,y,s,ex,delta)
 C8=[53,77,83,106,154,166,169,212]
 ed={(i,j)for i,row in enumerate(C8)for j in range(8)if row>>j&1}
 sq=[set((i,j)for i in x for j in y)for x in combinations(range(8),2)for y in combinations(range(8),2)if all((i,j) in ed for i in x for j in y)]
 central={e for e in ed if sum(e in S for S in sq)==3}
 assert all(sum(x[v]==i for x in central)==2 for v in (0,1)for i in range(8))
 assert all(any({x,y}<=S for S in sq)for x,y in combinations(central,2)if x[0]==y[0]or x[1]==y[1])
 assert max(len(s&central)for s in sq)==3
 print("PASS: no edge load >13, all >=12 are central; high edges have maximum degree 2 and girth >=5.",flush=True)
if __name__=='__main__':run()
