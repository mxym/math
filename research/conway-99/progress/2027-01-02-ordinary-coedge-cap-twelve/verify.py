"""Zhang, Yongxian. All thirteen central ordinary blocks, rank 38 with no light pair."""
from pathlib import Path
from hashlib import sha256
import argparse,inspect,json,os,subprocess,sys,tempfile
H=Path(__file__).resolve().parent
def sha(p):return sha256(p.read_bytes()).hexdigest()
def main():
 if not __debug__:raise RuntimeError("assertions must be enabled")
 p=argparse.ArgumentParser()
 for k,d in [('up','2027-01-02-ordinary-coedge-cap-thirteen'),('prior','2027-01-02-ordinary-no-uniform-four-edge'),('nine','2027-01-02-ordinary-coedge-deficit-nine')]:p.add_argument('--'+k,type=Path,default=H.parent/d)
 p.add_argument('--case',type=int,default=0);p.add_argument('--direct',action='store_true');a=p.parse_args()
 rows=json.loads((H/'domains.json').read_text())
 assert len(rows)==16 and 0<=a.case<=32
 sys.path.insert(0,str(a.prior.resolve()));from port import port
 s=inspect.getsource(port);pat="if de<rows.get(key,(1000,))[0]:rows[key]=(de,c)"
 assert s.count(pat)==1;ns=port.__globals__.copy()
 exec(s.replace(pat,"rows.setdefault(key,[]).append((de,c))"),ns)
 z=ns['port']()[13,0]
 proj=lambda c:tuple(i for i in range(1,6)for _ in range(c[i]))
 stock={proj(c)for d,c in z};assert len(stock)==18
 # The nine-unit theorem rules out the s=10 singleton deficient triple and the s=11 1,2 case.
 drop={(3,)+(4,)*9,(1,2)+(4,)*9};assert drop<=stock
 assert {tuple(sorted(q['exception']+[q['normal']]*(q['s']-len(q['exception'])))) for q in rows}==stock-drop
 C=(a.up/'central.cpp').read_text();pat='b=n-9;'
 assert C.count(pat)==1
 assert sha(a.up/'central.cpp')=='2d2eec0e61fc37bb674f1db4e3648e030c0372effd00fe8500e15084a7da9fe1'
 assert sha(a.up/'maskgram.cpp')=='63541f97d3c22f70e9dbbe00808b82850d66ef1639c4d5b2ce270e7f8f1a2965'
 others=json.loads((H/'low12.json').read_text());assert len(others)==16
 d12={proj(c)for delta,c in ns['port']()[12,0]if not c[5] and delta<24}
 assert {tuple(sorted(q['exception']+[4]*(q['s']-len(q['exception']))))for q in others}==d12
 n13=len(rows)
 rows+=others
 with tempfile.TemporaryDirectory()as x:
  td=Path(x);cc=td/'kernel.cpp';cc.write_text(C.replace(pat,'b=n-1-2*atoi(getenv("CORE_LOAD"));'))
  for name,src in [('small',a.nine/'small.cpp'),('joint',cc),('gram',a.prior/'gram.cpp' if a.direct else a.up/'maskgram.cpp')]:
   subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',str(td/name)],check=True)
  if not a.case:
   subprocess.run(['c++','-O3','-std=c++17',str(H/'pentad.cpp'),'-o',str(td/'penta')],check=True);subprocess.run([str(td/'penta')],check=True)
  N={12:0,13:0}
  for i,q in enumerate(rows,1):
   if a.case and i!=a.case:continue
   t=13 if i<=n13 else 12; n=q['s'];g=q['normal'];ex=q['exception'];A=len(ex);r=n-A;d=n-1-2*g
   assert tuple(sorted(ex))==tuple(ex) and g not in ex and 1<=d<=5 and len(ex)*r<64
   with (td/'b').open('w')as f:subprocess.run([str(td/'small'),str(r),str(d),str(max(0,d-A))],stdout=f,check=True)
   with (td/'b').open()as f,(td/'designs').open('w')as o:
    resp=subprocess.run([str(td/'joint'),str(n),*map(str,ex)],env=dict(os.environ,CORE_LOAD=str(g)),stdin=f,stdout=o,stderr=subprocess.PIPE,text=True,check=True)
   stats=list(map(int,resp.stderr.split()[1::2]));assert stats==q['expected'],(i,stats,q)
   with (td/'designs').open()as f:resp=subprocess.run([str(td/'gram'),str(t)],stdin=f,capture_output=True,text=True,check=True)
   assert resp.stdout=='' and resp.stderr.splitlines()[-1].split()[:5]==['total',str(stats[-1]),'0','0','calls']
   print(i,t,n,g,ex,stats,resp.stderr.splitlines()[-1],flush=True);N[t]+=stats[-1]
 if not a.case:print('PASS: entire thirteen-occupant edge domain excluded;',N,'triangle decompositions; t<=12, at t=12 no fivefold and delta>=24.',flush=True)
if __name__=='__main__':main()
