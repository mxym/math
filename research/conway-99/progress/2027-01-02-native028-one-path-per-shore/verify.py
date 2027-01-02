# Complete physical core checks; no input chart or optimization solver.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from steps import *
from residual import half
import subprocess,tempfile,os,itertools
from pathlib import Path
def four(d):
 e=5;P=layout(e,2);di=defaultdict(list);nc=ns=nt=0
 for s,a in d.items():di[s[:6]].append(s)
 for l1 in d:
  for l2 in d:
   if l1>l2:continue
   ab=di[tr(l1[:3])+tr(l2[:3])];cd=di[tr(l1[3:6])+tr(l2[3:6])]
   for m,n in product(ab,cd):
    ns+=1
    for key in range(16):
     bits=[l1[k]|(l2[k]<<3) for k in range(8)]
     for u,src in enumerate([m,n]):
      for j,h in product(range(3),range(2)):bits[3*u+j]|=((src[6+h]>>j)&1)<<(6+h)
     for j in range(2):bits[6+j]|=((key>>(2*j))&3)<<6
     if not check(graph(8,8,P,P,bits)):continue
     B=[[(bits[b]&((1<<i)|(1<<j))).bit_count()+(bits[c]&((1<<i)|(1<<j))).bit_count() for b,c in P] for i,j in P]
     if max(map(max,B))>2:continue
     holes=[w.count(0) for w in B]+[w.count(0) for w in zip(*B)]
     if min(holes)<1 or max(holes)>2:continue
     nc+=1
     if steps(bits,e,2,2) and steps(trfull(bits,8),e,2,2):nt+=1
 assert (ns,nc,nt)==(3885,6120,0);print('Four paths: strip joins, old cores, extensions',ns,nc,nt,flush=True)
def three(d,other):
 e=5;P=layout(e,2);N=layout(e,1);di=defaultdict(list)
 for s,a in other.items():di[s[:6]].append((s,a))
 reps=[s for s in d if s[3:]==sum(sorted(tuple(sorted(s[i:i+2])) for i in (3,5,7)),())]
 assert len(reps)==90
 out=[]
 for l1 in reps:
  for l2 in d:
   for m,b in di[tr(l1[:3])+tr(l2[:3])]:
    bits=[l1[k]|(l2[k]<<3) for k in range(9)]
    for j,h in product(range(3),range(2)):bits[j]|=((m[6+h]>>j)&1)<<(6+h)
    if check(graph(8,9,P,N,bits)):
     out.append(' '.join(map(str,bits+[d[l1]+d[l2]+b])))
 assert len(out)==2892
 with tempfile.TemporaryDirectory() as t:
  exe=Path(t)/'complete'
  subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O3',str(Path(__file__).resolve().with_name('complete.cpp')),'-o',str(exe)],check=True)
  z=subprocess.run([str(exe)],input='\n'.join(out)+'\n',text=True,capture_output=True,check=True)
 rr=z.stderr.splitlines()
 assert rr[0]=='seeds 2892'
 hh=[tuple(map(int,row.split()))for row in rr[1:]]
 counts=[sum(n for stage,a,d,n in hh if stage==k)for k in (0,1)]
 assert counts==[646112,464],counts
 assert len(z.stdout.splitlines())==464
 alive=0
 for row in z.stdout.splitlines():
  v=list(map(int,row.split()));assert len(v)==11 and v[-1]==3
  alive+=bool(half(v[:9],8,2,1))
 assert alive==0;print('Three paths: partial cores, full cores, two-step, entire residual side',len(out),*counts,alive,flush=True)
if __name__=='__main__':
 a,b=strips(5,1),strips(5,2)
 assert (len(a),len(b))==(1248,384)
 print('Strip sizes',len(a),len(b),flush=True)
 four(b);three(a,b);print('PASS')

