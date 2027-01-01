"""Certify a ticket at each end is impossible using only exact rows, propagation, and finite chart enumeration."""
from pathlib import Path
import argparse,os,sys,tempfile,subprocess,shutil,json,hashlib,base64,gzip
from itertools import product
from collections import Counter
here=Path(__file__).resolve().parent
def loadchart(h):
 ff=sorted((here/'banks').glob('%02d-*.b85'%h));assert ff
 return json.loads(gzip.decompress(base64.b85decode(''.join(p.read_text().strip()for p in ff))))
def check(h):
 import paircore as c
 B=c.catalogue(h);M=c.simplemap(h,B);S,J=loadchart(h);seen=set();bad=set()
 for z,i,n,price in S:
  orbits={(z^a,f[z][i])for a,f in M}
  assert len(orbits)==n and orbits.isdisjoint(seen);seen|=orbits
  if price is not None:
   _,Q,r,e=c.single(h,z,B[z][i]);c.cz(Q,r,e,price);bad|=orbits
 assert len(seen)==sum(map(len,B));seen=set();nam=[];tot=Counter()
 for i,j in product(range(len(B[0])),range(len(B[1]))):
  if (i,j)in seen:continue
  o={(f[1][j],f[0][i])if ex else(f[0][i],f[1][j]) for ex,f in M};assert not seen&o;seen|=o
  valid=(0,i)not in bad and (1,j)not in bad
  assert all(((0,u)not in bad and(1,v)not in bad)==valid for u,v in o)
  if valid:nam.append((i,j,len(o)))
 assert len(seen)==len(B[0])*len(B[1])and len(nam)==len(J)
 for r,(i,j,n) in enumerate(nam):
  R,I,L,N,C=J[r];assert(R,I,L,N)==(r,i,j,n)
  t,u=B[0][i],B[1][j]
  jg=c.joined(h,t,u);assert [list(v[0])for v in jg]==[k for k,price in C]
  if not C:tot['no signed Gram']+=1;continue
  mask=~(c.info(h,0,t)[0]|c.info(h,1,u)[0])[~(c.pack(h,0,t)[6]|c.pack(h,1,u)[6])]
  for (k,price),(_,Q,rhs,e)in zip(C,jg):
   k=tuple(k);tag=price[0];tot[tag]+=1
   if tag=='joint':c.cz(Q[:,mask],rhs,e,price[1])
   elif tag in ('square','ports'):c.pstage(h,i,j,k,t,u,tag,price[1])
   else:
    assert tag=='rup';cuts,oldhash=price[1:]
    role,rr=c.inp(h,i,j,k,True,None,cuts)
    assert role=='RUP'and rr[2].startswith('RUP verified ')
    assert rr[1]==oldhash, ('regenerated CNF mismatch',h,i,j,k,rr[1],oldhash)
 print('PASS chart',h,len(B[0]),len(B[1]),'physical product',len(seen),'surviving orbits',len(J),dict(tot),flush=True)
 return len(seen),len(J),tot
def main(w,anc,hh):
 w.mkdir(exist_ok=True,parents=True)
 if any(w.iterdir()):raise ValueError('the working directory must be empty; all material is rebuilt')
 os.chdir(w);sys.path.insert(0,str(anc));sys.path.insert(0,str(here))
 if os.getenv('PYSAT_PATH'):sys.path.insert(0,os.environ['PYSAT_PATH'])
 for f in ('strong34','maps168'):shutil.copyfile(anc/f,f)
 for src,name in [(anc/'singleticket.cpp','singleticket'),(anc/'rupcheck.cpp','rupcheck'),(here/'quicklayouts.cpp','wide'),(here/'profile-fast.cpp','profilefast')]:
  subprocess.run(['g++','-std=c++17','-O2',str(src),'-o',name],check=True)
 Path('t0.dat').write_bytes(gzip.decompress(base64.b85decode((anc/'t0.dat.gz.b85').read_text().strip())))
 import upstream,frontaudit
 assert [list(map(int,l.split()))for l in open('strong34')]==[[i,*upstream.board(1,p)]for i,p in enumerate(upstream.canon(1))]
 M=frontaudit.main(str(w));assert len({q[0]for q in M})==len(M)==128
 with open('t0.dat','rb')as f,open('single.dat','wb')as o:subprocess.run(['./singleticket'],stdin=f,stdout=o,check=True)
 assert hashlib.sha256(Path('single.dat').read_bytes()).hexdigest()=='3f1de9525c652025ef19a31f20d166362f326ea0bd6343bdbc068cf3ba1b3f26'
 with open('wide.raw','wb')as o,open('wide-log','wb')as e:subprocess.run(['./wide','t0.dat','single.dat','strong34','maps168','0','34'],stdout=o,stderr=e,check=True)
 assert hashlib.sha256(Path('wide.raw').read_bytes()).hexdigest()=='d718af1d706767fb7dfec0dd71888627ca66b3381520ac4d0ec5a1295a60cd41'
 ct=Counter();n=s=0
 for h in hh:
  a,b,v=check(h);n+=a;s+=b;ct.update(v)
 print('PASS',len(hh),'charts',n,'labelled pairs',s,'surviving orbits',dict(ct),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--workdir');p.add_argument('--single',default=here.parent/'2027-01-01-strong-fano-far-single-signatures');p.add_argument('--charts',nargs='+',type=int,default=list(range(34)));a=p.parse_args();anc=Path(a.single).resolve();hh=a.charts;assert len(set(hh))==len(hh)and all(0<=h<34 for h in hh)
 if a.workdir:main(Path(a.workdir).resolve(),anc,hh)
 else:
  with tempfile.TemporaryDirectory()as d:main(Path(d),anc,hh)
