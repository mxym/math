"""Zhang, Yongxian. Exhaust nonuniform rank-38 common-edge diagrams."""
from pathlib import Path
import argparse, sys, os, subprocess, tempfile, itertools, json
def run():
 if not __debug__:raise RuntimeError("assertions required")
 top=Path(__file__).resolve().parent
 p=argparse.ArgumentParser();p.add_argument('--prior',type=Path,default=top.parent/'2027-01-02-ordinary-no-uniform-four-edge')
 p.add_argument('--case',type=int,default=0)
 args=p.parse_args()
 sys.path[:0]=[str(top),str(args.prior.resolve())]
 from diagrams import diagrams
 from port import port
 cases=[(12,2,9,[3,3]),(12,3,9,[2,3]),(12,3,9,[3,3,3]),(13,0,10,[3]),(13,1,10,[2]),(13,1,10,[3,3]),(13,2,10,[1]),(13,2,10,[2,3]),(13,2,10,[3,3,3]),(14,0,11,[2]),(14,0,11,[3,3]),(15,0,12,[2,3])]
 with tempfile.TemporaryDirectory() as tf:
  temp=Path(tf)
  for name,src in [('small',top/'small.cpp'),('gram',args.prior/'gram.cpp')]:
   subprocess.run(['c++','-std=c++17','-O3',str(src),'-o',str(temp/name)],check=True)
  os.environ['ORD_SMALL']=str(temp/'small')
  for j,(t,y,n,ex) in enumerate(cases,1):
   if args.case and j!=args.case:continue
   assert 4*n-sum(4-i for i in ex)==3*t-y
   with (temp/'rows').open('w')as f: st=diagrams(ex,y,n,f)
   with (temp/'rows').open()as f:
    res=subprocess.run([str(temp/'gram'),str(t)],stdin=f,text=True,capture_output=True,check=True)
   assert st['hosts']>0 and st['designs']>0 and not res.stdout
   final=res.stderr.splitlines()[-1].split()
   assert final[:5]==['total',str(st['designs']),'0','0','calls']
   print(j,t,y,n,ex,dict(st),' '.join(final),flush=True)
 if args.case:return
 # Check the complete uncompressed (not just minimum by t,y) upstream necessary population.
 import inspect
 src=inspect.getsource(port)
 old="if de<rows.get(key,(1000,))[0]:rows[key]=(de,c)"
 assert src.count(old)==1
 env=port.__globals__.copy();exec(src.replace(old,"rows.setdefault(key,[]).append((de,c))"),env)
 allrows=env['port']()
 explicit=set((t,y,n,tuple(ex))for t,y,n,ex in cases)
 flat=[]
 for (t,y),cols in allrows.items():
  for delta,c in cols:
   n=sum(c);ex=tuple(j for j in (1,2,3,5)for _ in range(c[j]))
   if y==1 and n==11:continue
   if (t,y,n,ex) in explicit:continue
   if (t,y,n,ex) in ((13,0,11,(1,2)),(14,0,12,(1,1)),(15,0,12,(1,))):continue
   assert delta>=9 or (t,y,delta)==(1,1,6)
   assert 13*delta>=72+3*(t+y)
   assert t<=11 or y<=max(0,14-t)
   flat.append((t,y,delta))
 assert flat
 print("PASS: except for a single peripheral, edge deficit >=9; 13*b4+9*L<=372*D.",flush=True)
if __name__=='__main__':run()

