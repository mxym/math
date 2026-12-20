"""Run beside the eight sources of the published fixed-cover #124 packet.
Build with a C++17 compiler; stdlib only. Optional argv: lo hi with 0<=lo<hi<=240.
Every branch is tested against the FULL graph rank-38 constraint."""
import collections as cc, hashlib, json, os, subprocess as sp, sys, tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
def cmd(*args,cwd=None):return sp.run(args,cwd=cwd,text=True,stdout=sp.PIPE,check=True).stdout
def go(lo,hi):
 from double14 import classify
 with tempfile.TemporaryDirectory() as tmp:
  wd=Path(tmp);c=classify()
  (wd/'double14-reps.txt').write_text(''.join(' '.join(map(str,(*p,k)))+'\n'for p,k in sorted(c.items())))
  for n in ('double14_emit','double14_join_exact','double14_extensions','double14_gram_search'):
   cmd('c++','-std=c++17','-O3',str(here/(n+'.cpp')),'-o',str(wd/n))
  cmd(str(wd/'double14_emit'),cwd=wd)
  assert hashlib.sha256((wd/'double14-accepted.tsv').read_bytes()).hexdigest()=='8d9e1e75abc10e133b68b94ebfca6471913f7fa19f0d18e4d081d3ca67736eca'
  # double14_tailor.py invokes its companion module in this same public package.
  cmd(sys.executable,str(here/'double14_tailor.py'),cwd=wd)
  tails=[list(map(int,s.split()))for s in (wd/'double14-tail31s.tsv').read_text().splitlines()]
  assert len(tails)==9144 and sum(t[3]for t in tails)==146016
  assert [j for j,t in enumerate(tails)if t[0]==0]==list(range(240))
  receipts=[]
  for j in range(lo,hi):
   s=cmd(str(wd/'double14_join_exact'),'124',str(j),str(j+1),cwd=wd);n=int(s.splitlines()[0].split()[2])
   X=(wd/f'double14-full38-124-{j}.tsv').read_text().splitlines();assert len(X)==n
   h=cc.Counter();hdepth=cc.Counter();nodes=0
   for st in range(0,n,100):
    lines=X[st:st+100];(wd/'g').write_text(''.join(str(k+st)+' '+l.split(' ',1)[1]+'\n'for k,l in enumerate(lines)))
    cmd(str(wd/'double14_extensions'),'g','slots',cwd=wd)
    result=[l.split()for l in cmd(str(wd/'double14_gram_search'),'g','slots','9','200000',cwd=wd).splitlines()]
    assert [int(r[0])for r in result]==list(range(st,st+len(lines)))
    for r in result:
     assert r[9:11]==['status','0'],r
     h[int(r[1][1:])]+=1;nodes+=int(r[6]);hdepth[int(r[8])]+=1
   row=[j,*tails[j],n,h[34],h[35],h[36],nodes,hdepth[3],hdepth[4]]
   receipts.append(row);print(*row,flush=True)
  gold=[list(map(int,l.split()))for l in (here/'pm0-all-240.tsv').read_text().splitlines()if l and not l.startswith('#')]
  assert receipts==gold[lo:hi]
  if (lo,hi)==(0,240):
   assert sum(r[4]for r in receipts)==3744 and sum(r[5]for r in receipts)==3432 and sum(r[9]for r in receipts)==1865318
if __name__=='__main__':
 l,h=map(int,sys.argv[1:]or (0,240));assert 0<=l<h<=240;go(l,h)
