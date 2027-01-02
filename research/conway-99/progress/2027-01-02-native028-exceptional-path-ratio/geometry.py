from pathlib import Path
import os,sys,subprocess,tempfile
root=Path(__file__).resolve().parent;sys.path.insert(0,str(root))
from portstrips import *
from steps import steps,trfull
from residual import half
def ok(bits,e,ls,rs):
 n=2*e-len(ls);m=len(bits);U=layout(e,len(ls));V=layout(e,len(rs));G=graph(n,m,U,V,bits)
 if not check(G) or not steps(bits,e,len(ls),len(rs)) or not steps(trfull(bits,n),e,len(rs),len(ls)):return False
 for a,b in U:
  h=sum(not((bits[c]|bits[d])&((1<<a)|(1<<b)))for c,d in V)
  if h not in (1,2):return False
  if ((a,b) not in list(U[:len(ls)*2])) and h==1 and any((t>>a&1) and (t>>b&1) for t in bits):return False
 return True
def scan(e,ls,rs,rows):
 n=2*e-len(ls);m=2*e-len(rs); ct=[0]*4;surv=[]
 for bits in rows:
  bs=trfull(bits,n)
  if not ok(bits,e,ls,rs)or not ok(bs,e,rs,ls):continue
  ct[0]+=1
  if not half(bits,e,ls,len(rs)):continue
  ct[1]+=1
  if not half(bs,e,rs,len(ls)):continue
  ct[2]+=1;surv.append(tuple(bits))
 print(e,ls,rs,len(rows),ct,flush=True)
 return ct

def run():
 with tempfile.TemporaryDirectory() as wd:
  exe=Path(wd)/'check'
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(root/'complete.cpp'),'-o',exe],check=True)
  for e,ls,rs,expected in [(4,(0,0),(1,),(16,16,16)),(5,(0,0),(1,),(5916,480,0)),(5,(0,0),(0,1),(3240,51840,536))]:
   arr=partials(e,ls,rs);assert len(arr)==expected[0]
   if e==4: rows=arr
   elif len(rs)==1:
    src=''.join(' '.join(map(str,s))+' 0\n'for s in arr)
    p=subprocess.run([str(exe)],input=src,text=True,capture_output=True,check=True)
    assert p.stderr.splitlines()==['seeds 5916','0 0 2 32480','0 0 3 413488','1 0 3 480']
    rows=[list(map(int,s.split()))[:-2]for s in p.stdout.splitlines()]
   else:
    rows=[]
    for s in arr:
     for b in range(16):
      a=list(s);a[6]|=(b&3)<<6;a[7]|=(b>>2)<<6;rows.append(a)
   assert len(rows)==expected[1]
   ct=scan(e,ls,rs,rows);assert ct==[expected[2],0,0,0]
 print('PASS all three high ordinary/exotic path ratios')
if __name__=='__main__':run()
