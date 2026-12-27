"""Restore exact strict integer multiplier tapes; numerical solvers are not required."""
from pathlib import Path
import sys, json, gzip, hashlib, lzma, base64

def decode(b):
 a=memoryview(lzma.decompress(b));i=0;bank=[]
 def byte():
  nonlocal i
  x=a[i];i+=1;return x
 def var():
  v=0;h=0
  while True:
   x=byte();v|=(x&127)<<h
   if x<128:return v
   h+=7
 def signed():
  n=var();return n//2 if n%2==0 else -(n//2+1)
 def read():
  nonlocal i
  t=byte()
  if t==0:return None
  if t==1:return signed()
  if t==2:
   n=var();out=bytes(a[i:i+n]).decode();i+=n;return out
  if t==3:return [read()for k in range(var())]
  if t==4:
   x={}
   for k in range(var()):
    key=read();assert key not in x;x[key]=read()
   return x
  if t==5:
   n=var();last=-1;out=[]
   for k in range(n):
    last+=1+var();out.append([last,signed()])
   bank.append(out);return out
  assert t==6
  return bank[var()]
 root=read();assert i==len(a);return root

def unpack(h,n,stem,out):
 here=Path(__file__).resolve().parent
 files=sorted(here.glob(stem+'-*.part'))
 assert files and files==[here/(stem+'-%03d.part'%i)for i in range(len(files))]
 raw=base64.b64decode(b''.join(f.read_bytes().strip()for f in files),validate=True)
 assert hashlib.sha256(raw).hexdigest()==h
 trees=decode(raw);assert len(trees)==n
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 for i,z in enumerate(trees):
  b=json.dumps(z,separators=(',',':')).encode()
  (out/('%03d.gz'%i)).write_bytes(gzip.compress(b,mtime=0))
 print('PASS unpacked',n,'files from',len(files),'parts;',len(raw),'archive bytes',h)

if __name__=='__main__':
 assert len(sys.argv)==2,'usage: python3 -IB b4same_unpack.py out'
 unpack('b71dd556833b5efdf21bfa1b51fabf0dca6d7b932d6f7442c98804bb756e2487',114,'b4same-trees',sys.argv[1])
