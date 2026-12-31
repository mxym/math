"""Geometry of the marked 12-odd 6-positive core, exact integer replay."""
from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,zlib,base64,importlib.util
from collections import Counter
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from mark import run
from rates import full
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def mod(k,p):
 s=importlib.util.spec_from_file_location(k,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
 pole,opp,atlas=map(lambda k:Path(k).resolve(),sys.argv[1:4]);pm=pole/'verify.py'
 assert sha(pm)=='910512fa14b9f32776a981107f44d6f85bcc3c57a390629de31e84441cee154b'
 cfg=json.loads((opp/'cover.json').read_text());data=zlib.decompress(base64.b64decode(''.join((opp/('cover-%02d.b64'%j)).read_text().strip()for j in range(cfg['pieces'])),validate=True))
 assert hashlib.sha256(data).hexdigest()=='8b8851c245ba3801cb94891fd35391470090f2978b7f046e5e89eb09551296d2'
 c=json.loads(data);ids=set(c['all'])-{int(i)for i in c['kept']};assert len(ids)==18
 atlasfile=atlas/'atlas.py';outside=atlas/'outside.cc'
 assert sha(atlasfile)=='4d3174b6f95da39309f73974148cef4419b2be99d643b0b5d28dc42431427293' and sha(outside)=='bc15545122d728eceb498115fe5e29acec73c540b13e83fc63d7be7acade5364'
 with tempfile.TemporaryDirectory()as tmp:
  q=Path(tmp);rows=Path(sys.argv[4]).resolve()if len(sys.argv)>4 else q/'rows'
  if len(sys.argv)==4:subprocess.run([sys.executable,'-IB',str(pm),str(rows)],check=True)
  up=mod('original',pm);by=run(pole,rows);count=Counter()
  for i,pr in enumerate(up.gen(6)):
   if i not in ids:continue
   a=up.board(*pr);K=Counter()
   for s,n in a.items():
    t=s[0]+s[2]-s[1]-s[3]+s[4]+s[6]-s[5]-s[7];w=sum(s[4:])-sum(s[:4]);m=sum((j<0)<<k for k,j in enumerate(s[:4]))
    if abs(t)==2 and all(k!=3 for k in s[:4]):K[t//2,m,w]+=n
   assert K=={(-1,0,-2):1,(-1,1,0):1,(-1,4,0):1,(1,0,-2):1,(1,2,0):1,(1,8,0):1};count[tuple(sorted(by[i]))]+=1
  assert count=={(0,1,2):11,():7};print('18 marked parents: every one has two opposite far holes; six-positive core projections',dict(count),flush=True)
  A=list(mod('graphs',atlasfile).enum());assert len(A)==392
  def cc(src,exe):subprocess.run(['g++','-std=c++17','-O3',str(src),'-o',str(exe)],check=True)
  cc(outside,q/'outside');out=subprocess.run([str(q/'outside')],input=''.join(' '.join(map(str,(i,*x[-1])))+'\n'for i,x in enumerate(A)if x[0]==16),text=True,capture_output=True,check=True)
  cells=set();want=set();allow={i for i,x in enumerate(A)if x[0]<16};tot=0
  for i,(e,j,b,s,z)in enumerate(A):
   if e==16:
    for n in range(j,4):
     if (not j or n==1)and 8-3*n-b>=0:want.add((i,n))
  for v in out.stdout.splitlines():
   i,n,nodes,hits,a,budget=map(int,v.split());assert (i,n)not in cells and a in(0,1)and budget==0;cells.add((i,n));tot+=nodes
   if a:allow.add(i)
  assert want==cells and len(allow)==231 and tot==73194
  cc(D/'edge.cc',q/'edge');z=subprocess.run([str(q/'edge')],input=''.join(' '.join(map(str,(i,*x[:4],*x[-1])))+'\n'for i,x in enumerate(A)if i in allow),text=True,capture_output=True,check=True)
  marks=set();cnt=Counter()
  for line in z.stdout.splitlines():
   i,*r=map(int,line.split());assert i in allow and len(r)==12 and tuple(r)not in marks;marks.add(tuple(r));cnt[i]+=1
  stats=dict(map(lambda l:map(int,l.split()),z.stderr.splitlines()));assert set(stats)==allow and all(stats[i]==cnt[i]for i in allow)
  expected={42:540,80:120,81:240,152:880,161:1080,174:880,194:100,279:830,280:1660,284:280,285:140,290:40,291:900}
  assert cnt==expected and len(marks)==7690;print('Twin six: 231 input topologies -> 13 possible unmarked / 7690 fixed-center labeled graphs',flush=True)
 full()
if __name__=='__main__':main()
