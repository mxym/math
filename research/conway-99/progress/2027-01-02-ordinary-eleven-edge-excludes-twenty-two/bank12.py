"""Restore the 11-axis triple bank from source. Unpublished star extension."""
from pathlib import Path
from subprocess import run,Popen,PIPE
from hashlib import sha256
import time
base=Path('../src/t12')
digest=lambda p:sha256(p.read_bytes()).hexdigest()
def build(name,file):
 run(['c++','-O3','-std=c++17',str(file),'-o',name],check=True)
def make():
 t=time.time()
 src=(base/'rooted.cpp').read_text()
 assert src.count('norm[4]==36);')==1
 Path('gen.cpp').write_text(src.replace('norm[4]==36);','norm[4]==33);'))
 s=(base/'canon.cpp').read_text()
 for a,b in [('using A=array<int,12>','using A=array<int,11>'),('l<12;l++','l<11;l++'),('i<12;i++','i<11;i++'),('4095,4095<<12','4095,2047<<12')]:
    assert a in s
    s=s.replace(a,b)
 Path('can.cpp').write_text(s)
 for p,q in [('gen','gen.cpp'),('can','can.cpp'),('scr',base/'screen.cpp'),('gg',base/'gram.cpp')]:build(p,q)
 names=[]
 for n1 in range(6):
  for n2 in range(13-n1):
   n3=15-3*n1-2*n2
   n4=2*n1+n2-3
   if min(n3,n4)<0:continue
   assert n1+n2+n3+n4==12 and n1+2*n2+3*n3+4*n4==33
   name=f'{n1}_{n2}_{n3}_{n4}'
   target=Path(name+'.can');names.append(target)
   if target.exists(): continue
   print('start',name,time.time()-t,flush=True)
   with Popen(['./gen',str(n1),str(n2),str(n3),str(n4)],stdout=PIPE,stderr=PIPE)as a:
    b=run(['./scr','11'],stdin=a.stdout,stdout=PIPE,stderr=PIPE,check=True)
    a.stdout.close()
    err=a.stderr.read()
    assert a.wait()==0
   print('screen',name,err,b.stderr,flush=True)
   counts=[0,0,0];p=[]
   for l in b.stdout.splitlines():
      z,*r=map(int,l.split());counts[z]+=1
      assert z in (1,2) and len(r)==11 and all(x.bit_count()==3 for x in r)
      p.append(' '.join(map(str,r)))
   cc=run(['./can'],input=''.join(x+'\n'for x in p).encode(),stdout=PIPE,check=True)
   print('can',name,counts,len(cc.stdout.splitlines()),flush=True)
   target.write_bytes(cc.stdout)
 w=sorted({l for f in names for l in f.read_bytes().splitlines()})
 assert len(w)==3873
 Path('bank').write_bytes(b'\n'.join(w)+b'\n')
 assert digest(Path('bank'))=='ba1a5e5b3e4a65425b48a95e1f39ec7ade719cbe027d3ac6c81d46f9009aeac5'
 with open('bank','rb')as d,open('grams','wb')as g:run(['./gg','11','1'],stdin=d,stdout=g,check=True)
 assert digest(Path('grams'))=='b2659799b9cce9608f5eda9fbb9d5fb148b8d5150fe2fa94eafb67c69cf7a894'
 with open('all.data','wb') as f:
  for a,g in map(bytes.split,Path('grams').read_bytes().splitlines()):
   f.write(w[int(a)]+b' '+g+b'\n')
 assert digest(Path('all.data'))=='87230cfc2c3c1637ded9e2e5836af0e984c861dce3e0e1c7f04334f978df2ac5'
 print('PASS: 3873 boards 31188 Gram records',time.time()-t,flush=True)
if __name__=='__main__':make()
