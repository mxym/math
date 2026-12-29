"""python3 -IBu verify.py [atlas.zip base.py stock.py upper.py station.tar.gz flags.py]; exact, no solver."""
import subprocess,tempfile,sys,runpy,hashlib,os
from pathlib import Path
from collections import Counter
pp=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ss(cmd,wd,inp=None,out=None):
 h=subprocess.run([str(z)for z in cmd],cwd=wd,stdin=inp,stdout=out or subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 return '' if out else h.stdout.decode()
def inputs(tmp):
 cc=os.environ.get('CXX','c++')
 for stem in ('n13gen','n13canon','n13inherit','cubic14','rooted14rank'):ss([cc,'-O3','-std=c++17',pp/(stem+'.cpp'),'-o',tmp/stem],tmp)
 ss([tmp/'n13gen','base'],tmp);assert (tmp/'n13bases.bin').stat().st_size==274668*8;T=[];agg=[0]*4
 for lo in range(0,274668,10000):
  hi=min(lo+10000,274668);s=ss([tmp/'n13gen',lo,hi],tmp).split();assert s[:3]==['end',str(lo),str(hi)];agg=[q+int(p)for q,p in zip(agg,s[3:])];raw=tmp/('n13out-%d-%d.tsv'%(lo,hi));t=tmp/('n13rep-%d.tsv'%lo);T.append(t)
  with t.open('wb')as f:ss([tmp/'n13canon',raw],tmp,out=f)
  raw.unlink()
  if len(T)%7==0:print('Gram shards',len(T),'/28',flush=True)
 assert agg==[208715,8851729,6927440,849691];f0=tmp/'full.tsv'
 with f0.open('wb')as f:ss([tmp/'n13canon',*sorted(T)],tmp,out=f)
 assert digest(f0)=='5eac529003914ebfad5ca5207f88262e6432fc9093e9c644843d9b8fad4166ef' and len(f0.read_text().splitlines())==22409
 sf=tmp/'remaining.tsv'
 with sf.open('wb')as f:
  o=subprocess.run([str(tmp/'n13inherit'),str(f0)],cwd=tmp,stdout=f,stderr=subprocess.PIPE,check=True)
 assert list(map(int,o.stderr.split()))==[1081,0,20328,0,267,733]and digest(sf)=='6585aa7e8e86e5571bd160eac6249156ece127510c3801431dcc17b39cb281d7'
 print('PASS 6,927,440 to 22,409; 1081 real + 20328 integer + 733 inherited + 267',flush=True)
 return sf.read_text().splitlines()
def nativepin(tmp):
 p=tmp/'cubic14.tsv'
 with p.open('wb')as f:ss([tmp/'cubic14'],tmp,out=f)
 assert digest(p)=='268cfc46c1d0251a05c4d3da3bd76b2c1217db280e4fa7115dc0695c53d1c476'and len(p.read_text().splitlines())==540
 b=tmp/'pin14bad.tsv'
 with b.open('wb')as out,p.open('rb')as inp:
  z=subprocess.run([str(tmp/'rooted14rank')],cwd=tmp,stdin=inp,stdout=out,stderr=subprocess.PIPE,check=True)
 h=[tuple(map(int,line[1:].split()))for line in z.stderr.decode().splitlines()if line.startswith('r')]
 assert h==[(8,12),(9,6),(10,1251),(11,41563),(12,1922196),(13,10711766)]
 assert digest(b)=='f2e88a34948e4bea8465abbf08f9933d50ab51879b2e7ad787de99f6e9f249db'
 old=os.getcwd()
 try:
  os.chdir(tmp);assert runpy.run_path(str(pp/'n13pin14.py'))['scan']()==12
 finally:os.chdir(old)
 print('PASS 540 cubic graphs, 12,676,794 mate choices; last 12 full-row obstructions; all fourteen-tip row ranks >=9',flush=True)
R=runpy.run_path(str(pp/'marks.py'));pair=R['pair'];trip=R['trip'];marks=R['marks'];profile=R['profile'];cube=R['cube'];cube_model=R['cube_model'];json=R['json'];combinations=R['combinations']
def nc(H,B):
 # Check there is no fourth post-basis column compatible with the three mutually compatible additions over Q.
 Q,D=R['inverse']([r[:10]for r in H[:10]])
 for m in range(1024):
  w=[-5 if m>>i&1 else 4 for i in range(10)];u=[R['dot'](r,w)for r in Q]
  assert R['dot'](u,w)!=22*D or any(R['dot'](u,h[:10])not in(-5*D,4*D) for h in H[10:])
def check(X,U,w,orbit=None):
 rows=X+U;n=len(rows[0][1]);s=[0]*n;rhs=0;seen=set()
 for j,a in w:
  assert type(a)is int and a and 0<=j<len(rows)and j not in seen and(j<len(X)or a>0);seen.add(j)
  d,v=rows[j];rhs+=a*d
  for k,b in enumerate(v):s[k]+=a*b
 if orbit is not None:
  o=Counter()
  for i,b in zip(orbit,s):o[i]+=b
  s=list(o.values())
 assert rhs<0 and min(s)>=0
 return len(seen),-rhs
def prices(rows):
 data=json.loads((pp/'primary.json').read_text());assert list(data)==rows;late=[];W=[];Q=[]
 for s,w in data.items():
  H,J,B,q,rr=marks(s)
  if w is None:nc(H,B);late.append(s);continue
  X,U=profile(J,B,q);W.append(check(X,U,w))
 assert len(late)==2 and len(W)==265
 H,J,B,q,(d,e,ws,vw)=marks(late[0]);by=R['defaultdict'](list)
 for tr in trip:by[tuple(sum(H[a][j]for a in tr)for j in range(13))].append(tr)
 groups=[z for z in by.values()if len(z)>1];assert len(groups)==1 and len(groups[0])==4;Z=groups[0];other=(set(range(13))-{a for c in Z for a in c}).pop()
 assert len({a for c in Z for a in c})==12 and all(J[a][b]==1 for c in Z for a,b in combinations(c,2))and all(J[a][b]==8 for c,c1 in combinations(Z,2)for a in c for b in c1) and all(J[other][a]==1 for c in Z for a in c)
 assert [b for b,z in zip(B,e)if z==28*d]==[8191]
 # Common coordinate in every choice of three ternary labels: check elementary finite sumset inequality.
 pairs7=list(combinations(range(7),2));assert min(len({(x+y+z)%7 for x in a for y in b for z in c})for a in pairs7 for b in pairs7 for c in pairs7)==4
 print('PASS 265 primary integer prices',sum(c for c,g in W),'terms,min gap',min(g for c,g in W),'; four partitions at one pin excluded',flush=True)
 H,J,B,q,(d,e,ws,vw)=marks(late[1]);dom,pin,G,pmask=cube(H,B,e,d);s=json.loads((pp/'cube.json').read_text());assert len(dom)==216 and set(map(int,s))==set(range(216))
 for j,S in enumerate(dom):
  w=s[str(j)]
  if isinstance(w,list):
   X,U=profile(J,[B[i]for i in S],[q[i]for i in S],pin);Q.append(check(X,U,w))
  else:
   X,U,orb=cube_model(late[1],j,True,w['cuts']);Q.append(check(X,U,w['weights'],orb));print('PASS final cube',j,'marks',len(S),'physical triangles',len(orb)-len(S),'cuts',len(w['cuts']),flush=True)
 print('PASS all 216 matched cases;',sum(c for c,g in Q),'terms,min gap',min(g for c,g in Q),flush=True)
if __name__=='__main__':
 args=sys.argv[1:];assert len(args)in (0,6)
 with tempfile.TemporaryDirectory()as wd:
  tmp=Path(wd);rows=inputs(tmp);nativepin(tmp);prices(rows)
 if args:sys.argv=[str(pp/'physical.py'),*args];runpy.run_path(str(pp/'physical.py'))
