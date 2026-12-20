"""Complete deterministic coverage check; run from a writable copy of this directory."""
from pathlib import Path
import sys,subprocess,subprocess as sp,os,re
from collections import defaultdict
inv=sys.argv[1];os.environ['OPENBLAS_NUM_THREADS']='1'
def go(a,**kw): return sp.run(list(map(str,a)),check=True,**kw)
go([sys.executable,'prepare.py',inv]);go([sys.executable,'grams.py',inv])
for a in ('moments','orbits','price','links'):go([os.getenv('CXX','c++'),'-O3','-std=c++17',a+'.cpp','-o',a])
known={}
for l in Path('link-witnesses.tsv').read_text().splitlines():
 if not l or l.startswith('#'):continue
 j,n,u,v,q=map(int,l.split());assert(j,n,u,v)not in known and 0<=q<18;known[j,n,u,v]=q
expected={}
for l in Path('census.tsv').read_text().splitlines():
 if not l or l.startswith('#'):continue
 j,raw,can,price,links=map(int,l.split());expected[j]=(raw,can,price,links)
assert set(expected)==set(range(14))-{11}
used=set();actual={}
for j in sorted(expected):
 tag='pair-%02d'%j;inp=Path('input-%02d-ns.txt'%j);b=inp.with_suffix('.bin')
 with inp.open('rb')as f: z=go(['./moments',b],stdin=f,stdout=sp.PIPE,text=True)
 raw=int(re.search(r'full allowed charts (\d+) / 114912',z.stdout).group(1))
 orb=Path(tag+'.orbits')
 with orb.open('w')as f:go(['./orbits',b,tag+'.grp'],stdout=f)
 reps=[tuple(map(int,l.split()[1:]))for l in orb.read_text().splitlines()]
 assert len(set(reps))==len(reps)
 z=go(['./price',tag+'.txt',orb,4096],stdout=sp.PIPE,text=True)
 rows=[tuple(map(int,l.split()))for l in z.stdout.splitlines()]
 assert len(rows)==len(reps) and all(s[0]==i and s[1:4]==reps[i]for i,s in enumerate(rows))
 h=0
 for r in rows:
  if r[-1]>0:continue
  n,u,v=r[1:4];k=(j,n,u,v);q=known[k];one=Path('single-chart.txt');one.write_text('rep %d %d %d\n'%(n,u,v))
  z=go(['./links',tag+'.txt',tag+'.gram',one,1000000000000,1,q],stdout=sp.PIPE,text=True)
  i,a,b0,c,flag,w,ns=map(int,z.stdout.split())
  assert i==0 and (a,b0,c)==(n,u,v)and flag==0 and w==q and 0<ns<1000000000000
  used.add(k);h+=1
 actual[j]=(raw,len(reps),len(reps)-h,h);assert actual[j]==expected[j],(j,actual[j],expected[j])
 print('completed',j,actual[j],flush=True)
assert used==set(known)
print('all',len(actual),'ordinary nonsquare-determinant partner types excluded; sums',tuple(sum(v[k]for v in actual.values())for k in range(4)))
